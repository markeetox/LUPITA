import io
import random
import struct
import zipfile
import zlib
import pytest

from inflate64 import Deflater

import scripts.inspect_usgs_frt_geotiff_prefix as inspector


class FakeRemote(io.BytesIO):
    def __init__(self, payload):
        super().__init__(payload)
        self.length = len(payload)


def make_tiff_prefix_and_payload():
    endian = "<"
    header = b"II" + struct.pack("<HI", 42, 8)
    entries = [
        struct.pack("<HHI4s", 256, 4, 1, struct.pack("<I", 187665)),
        struct.pack("<HHI4s", 257, 4, 1, struct.pack("<I", 149863)),
        struct.pack("<HHI4s", 258, 3, 1, struct.pack("<H", 32) + b"\x00\x00"),
        struct.pack("<HHI4s", 259, 3, 1, struct.pack("<H", 5) + b"\x00\x00"),
        struct.pack("<HHI4s", 277, 3, 1, struct.pack("<H", 1) + b"\x00\x00"),
        struct.pack("<HHI4s", 339, 3, 1, struct.pack("<H", 3) + b"\x00\x00"),
    ]
    ifd = struct.pack("<H", len(entries)) + b"".join(entries) + struct.pack("<I", 0)
    raster_tail = random.Random(42).randbytes(256 * 1024)
    return header + ifd + raster_tail


def make_deflate64_zip(entries):
    local_parts = []
    central_parts = []
    offset = 0
    for name, payload in entries.items():
        compressor = Deflater()
        compressed = compressor.deflate(payload) + compressor.flush()
        encoded_name = name.encode("utf-8")
        crc = zlib.crc32(payload) & 0xFFFFFFFF
        local_header = struct.pack(
            "<IHHHHHIIIHH",
            0x04034B50, 20, 0, 9, 0, 0, crc,
            len(compressed), len(payload), len(encoded_name), 0,
        )
        local_parts.append(local_header + encoded_name + compressed)
        central_header = struct.pack(
            "<IHHHHHHIIIHHHHHII",
            0x02014B50, 20, 20, 0, 9, 0, 0, crc,
            len(compressed), len(payload), len(encoded_name),
            0, 0, 0, 0, 0, offset,
        )
        central_parts.append(central_header + encoded_name)
        offset += len(local_header) + len(encoded_name) + len(compressed)

    central = b"".join(central_parts)
    end = struct.pack(
        "<IHHHHIIH", 0x06054B50, 0, 0, len(central_parts),
        len(central_parts), len(central), offset, 0,
    )
    return b"".join(local_parts) + central + end


def test_inspects_tiff_ifd_without_decompressing_full_deflate64_members(monkeypatch):
    payload = make_tiff_prefix_and_payload()
    archive_bytes = make_deflate64_zip({
        sorted(inspector.TIFF_MEMBERS)[0]: payload,
        sorted(inspector.TIFF_MEMBERS)[1]: payload,
    })
    monkeypatch.setattr(
        inspector,
        "HttpRangeFile",
        lambda url, budget: FakeRemote(archive_bytes),
    )
    result = inspector.inspect_archive()

    assert result["status"] == "complete"
    assert result["raster_samples_read"] is False
    assert result["full_geotiff_or_overview_downloaded"] is False
    assert len(result["rasters"]) == 2
    for raster in result["rasters"]:
        assert raster["compression_method"] == 9
        assert raster["full_member_decompressed"] is False
        assert raster["whole_member_crc_verified"] is False
        assert raster["compressed_bytes_read"] < raster["archive_member_compressed_size_bytes"]
        fields = {entry["name"]: entry["values"] for entry in raster["tiff_ifd"]["entries"]}
        assert fields["ImageWidth"] == [187665]
        assert fields["ImageLength"] == [149863]
        assert fields["BitsPerSample"] == [32]
        assert fields["Compression"] == [5]
        assert fields["SamplesPerPixel"] == [1]
        assert fields["SampleFormat"] == [3]


def test_refuses_non_deflate64_tiff_member():
    import zipfile

    info = zipfile.ZipInfo("raster.tif")
    info.compress_type = zipfile.ZIP_STORED
    with pytest.raises(inspector.RangeRequestError, match="expected Deflate64"):
        inspector._member_data_offset(FakeRemote(b""), info)


def test_ifd_parser_rejects_unbounded_offset():
    prefix = b"II" + struct.pack("<HI", 42, inspector.MAX_DECOMPRESSED_PREFIX_BYTES + 1)
    with pytest.raises(inspector.RangeRequestError, match="outside bounded prefix"):
        inspector._ifd_required_bytes(prefix)



def test_reports_valid_ifd_beyond_prefix_as_header_only_not_corrupt():
    # The IFD is near the end of this small synthetic member, like a TIFF
    # written with its directory after image data. Do not inflate to reach it.
    ifd_offset = 1500
    payload = b"II" + struct.pack("<HI", 42, ifd_offset) + bytes(2000 - 8)
    archive_bytes = make_deflate64_zip({
        sorted(inspector.TIFF_MEMBERS)[0]: payload,
        sorted(inspector.TIFF_MEMBERS)[1]: payload,
    })
    archive = zipfile.ZipFile(io.BytesIO(archive_bytes))
    info = archive.getinfo(sorted(inspector.TIFF_MEMBERS)[0])
    remote = FakeRemote(archive_bytes)

    result = inspector.inspect_tiff_prefix(
        remote, info, max_prefix_bytes=1024
    )

    assert result["inspection_status"] == "header_only_ifd_beyond_prefix"
    assert result["tiff_header"]["format"] == "classic TIFF"
    assert result["tiff_header"]["first_ifd_offset"] == ifd_offset
    assert result["tiff_header"]["first_ifd_accessible_within_prefix_limit"] is False
    assert result["full_member_decompressed"] is False
    assert result["whole_member_crc_verified"] is False

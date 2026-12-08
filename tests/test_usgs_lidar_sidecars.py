import io
import struct
import zlib
import zipfile

from inflate64 import Deflater

import scripts.extract_usgs_frt_lidar_sidecars as sidecars


class FakeRemote(io.BytesIO):
    def __init__(self, payload):
        super().__init__(payload)
        self.length = len(payload)


def make_deflate64_archive(omit=None, oversized=None):
    """Build a real method-9 ZIP fixture using the Deflate64 encoder."""
    local_parts = []
    central_parts = []
    offset = 0
    names = sorted(sidecars.ALLOWED_MEMBERS)
    for name in names:
        if name == omit:
            continue
        payload = (
            b"x" * (sidecars.MAX_MEMBER_BYTES + 1)
            if name == oversized else b"sidecar metadata"
        )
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

    central_directory = b"".join(central_parts)
    end_record = struct.pack(
        "<IHHHHIIH",
        0x06054B50, 0, 0, len(central_parts), len(central_parts),
        len(central_directory), offset, 0,
    )
    return b"".join(local_parts) + central_directory + end_record


def patch_remote(monkeypatch, payload):
    monkeypatch.setattr(
        sidecars,
        "HttpRangeFile",
        lambda url, budget: FakeRemote(payload),
    )


def test_extracts_only_six_expected_deflate64_lidar_sidecars(monkeypatch):
    patch_remote(monkeypatch, make_deflate64_archive())
    result = sidecars.extract_sidecars()

    assert result["status"] == "complete"
    assert len(result["sidecars"]) == 6
    assert result["large_geotiff_and_overview_members_downloaded"] is False
    assert all(item["crc_verified"] for item in result["sidecars"])
    assert all(item["compression_method"] == 9 for item in result["sidecars"])
    assert {item["name"] for item in result["sidecars"]} == sidecars.ALLOWED_MEMBERS


def test_fails_closed_when_lidar_sidecar_is_missing(monkeypatch):
    patch_remote(
        monkeypatch,
        make_deflate64_archive(omit=sorted(sidecars.ALLOWED_MEMBERS)[0]),
    )
    result = sidecars.extract_sidecars()

    assert result["status"] == "failed"
    assert "sidecars missing" in result["error"]


def test_refuses_oversized_lidar_sidecar(monkeypatch):
    name = sorted(sidecars.ALLOWED_MEMBERS)[0]
    patch_remote(monkeypatch, make_deflate64_archive(oversized=name))
    result = sidecars.extract_sidecars()

    assert result["status"] == "failed"
    assert "refusing oversized sidecar" in result["error"]

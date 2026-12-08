#!/usr/bin/env python3
"""Inspect only the initial TIFF header/IFD bytes inside Deflate64 ZIP members.

This is a bounded, read-only diagnostic. It never downloads a full GeoTIFF,
reads raster strips/tiles, verifies a whole-member CRC, or supplies model data.
"""
from __future__ import annotations

import argparse
import json
import struct
import zipfile
from pathlib import Path
from typing import Any

from inflate64 import Inflater

if __package__:
    from scripts.inventory_usgs_frt_zip_members import (
        HttpRangeFile,
        RequestBudget,
        RangeRequestError,
    )
else:
    from inventory_usgs_frt_zip_members import (
        HttpRangeFile,
        RequestBudget,
        RangeRequestError,
    )

ARCHIVE_URL = (
    "https://coastal.er.usgs.gov/data-release/doi-P9CHC95D/"
    "data/2016_2019_LidarFiles.zip"
)
TIFF_MEMBERS = {
    "2016_GM_NAD83_NSRS2011_clipped_to_2016_2019_intersect.tif",
    "2019_GM_NAD83_NSRS2011_clipped_to_2016_2019_intersect.tif",
}
ZIP_LOCAL_HEADER = struct.Struct("<IHHHHHIIIHH")
ZIP_LOCAL_HEADER_SIGNATURE = 0x04034B50
DEFLATE64_METHOD = 9
CHUNK_SIZE = 16 * 1024
MAX_COMPRESSED_BYTES_PER_TIFF = 1024 * 1024
MAX_DECOMPRESSED_PREFIX_BYTES = 4 * 1024 * 1024
MAX_IFD_ENTRIES = 4096

TIFF_TYPE_SIZES = {
    1: 1,  2: 1,  3: 2,  4: 4,  5: 8,  6: 1,  7: 1,  8: 2,
    9: 4, 10: 8, 11: 4, 12: 8, 13: 4, 16: 8, 17: 8, 18: 8,
}
TIFF_TAG_NAMES = {
    256: "ImageWidth", 257: "ImageLength", 258: "BitsPerSample",
    259: "Compression", 262: "PhotometricInterpretation",
    273: "StripOffsets", 277: "SamplesPerPixel", 278: "RowsPerStrip",
    279: "StripByteCounts", 284: "PlanarConfiguration", 317: "Predictor",
    322: "TileWidth", 323: "TileLength", 324: "TileOffsets",
    325: "TileByteCounts", 339: "SampleFormat", 33550: "ModelPixelScale",
    33922: "ModelTiepoint", 34735: "GeoKeyDirectory",
    34736: "GeoDoubleParams", 34737: "GeoAsciiParams",
    42112: "GDAL_METADATA", 42113: "GDAL_NODATA",
}


def _tiff_layout(prefix: bytes) -> tuple[str, int, int, int, int] | None:
    """Return byte order, IFD offset, count width, entry width, inline width."""
    if len(prefix) < 8:
        return None
    if prefix[:2] == b"II":
        endian = "<"
        byte_order = "little"
    elif prefix[:2] == b"MM":
        endian = ">"
        byte_order = "big"
    else:
        raise RangeRequestError("TIFF byte-order marker is invalid")

    magic = struct.unpack_from(endian + "H", prefix, 2)[0]
    if magic == 42:
        return byte_order, struct.unpack_from(endian + "I", prefix, 4)[0], 2, 12, 4
    if magic == 43:
        if len(prefix) < 16:
            return None
        offset_size, reserved = struct.unpack_from(endian + "HH", prefix, 4)
        if offset_size != 8 or reserved != 0:
            raise RangeRequestError("unsupported or invalid BigTIFF offset layout")
        return byte_order, struct.unpack_from(endian + "Q", prefix, 8)[0], 8, 20, 8
    raise RangeRequestError(f"unsupported TIFF magic value: {magic}")


def _ifd_required_bytes(prefix: bytes) -> int | None:
    layout = _tiff_layout(prefix)
    if layout is None:
        return None
    _byte_order, ifd_offset, count_width, entry_width, _inline_width = layout
    if ifd_offset < 8 or ifd_offset > MAX_DECOMPRESSED_PREFIX_BYTES:
        raise RangeRequestError(f"TIFF first-IFD offset outside bounded prefix: {ifd_offset}")
    count_end = ifd_offset + count_width
    if len(prefix) < count_end:
        return count_end
    endian = "<" if layout[0] == "little" else ">"
    count = (
        struct.unpack_from(endian + "H", prefix, ifd_offset)[0]
        if count_width == 2
        else struct.unpack_from(endian + "Q", prefix, ifd_offset)[0]
    )
    if count > MAX_IFD_ENTRIES:
        raise RangeRequestError(f"TIFF first IFD has unreasonable entry count: {count}")
    return count_end + count * entry_width + count_width


def _decode_values(raw: bytes, field_type: int, count: int, endian: str) -> list[Any] | None:
    if field_type not in TIFF_TYPE_SIZES:
        return None
    size = TIFF_TYPE_SIZES[field_type]
    if len(raw) != size * count:
        return None
    if field_type in (1, 6, 7):
        return list(raw)
    if field_type in (2,):
        return [raw.decode("ascii", errors="replace").rstrip("\x00")]
    formats = {
        3: "H", 4: "I", 8: "h", 9: "i", 11: "f", 12: "d",
        13: "I", 16: "Q", 17: "q", 18: "Q",
    }
    if field_type in formats:
        code = formats[field_type]
        return list(struct.unpack(endian + code * count, raw))
    if field_type in (5, 10):
        code = "II" if field_type == 5 else "ii"
        return [
            list(struct.unpack_from(endian + code, raw, index * 8))
            for index in range(count)
        ]
    return None


def _parse_ifd(prefix: bytes) -> dict[str, Any]:
    layout = _tiff_layout(prefix)
    if layout is None:
        raise RangeRequestError("TIFF header is incomplete")
    byte_order, ifd_offset, count_width, entry_width, inline_width = layout
    endian = "<" if byte_order == "little" else ">"
    required = _ifd_required_bytes(prefix)
    if required is None or len(prefix) < required:
        raise RangeRequestError("TIFF first IFD is incomplete in bounded prefix")

    count = (
        struct.unpack_from(endian + "H", prefix, ifd_offset)[0]
        if count_width == 2
        else struct.unpack_from(endian + "Q", prefix, ifd_offset)[0]
    )
    entries: list[dict[str, Any]] = []
    cursor = ifd_offset + count_width
    for _ in range(count):
        entry = prefix[cursor:cursor + entry_width]
        tag, field_type = struct.unpack_from(endian + "HH", entry, 0)
        if count_width == 2:
            value_count = struct.unpack_from(endian + "I", entry, 4)[0]
            value_field = entry[8:12]
        else:
            value_count = struct.unpack_from(endian + "Q", entry, 4)[0]
            value_field = entry[12:20]

        type_size = TIFF_TYPE_SIZES.get(field_type)
        value_size = type_size * value_count if type_size else None
        value_offset = None
        raw_values = None
        if value_size is not None and value_size <= inline_width:
            raw_values = value_field[:value_size]
        elif value_size is not None:
            value_offset = int.from_bytes(value_field, byte_order)
            if value_offset <= len(prefix) and value_size <= len(prefix) - value_offset:
                raw_values = prefix[value_offset:value_offset + value_size]

        entries.append({
            "tag": tag,
            "name": TIFF_TAG_NAMES.get(tag, f"Tag{tag}"),
            "type": field_type,
            "count": value_count,
            "value_offset": value_offset,
            "values": (
                _decode_values(raw_values, field_type, value_count, endian)
                if raw_values is not None else None
            ),
            "value_bytes_available_in_prefix": raw_values is not None,
        })
        cursor += entry_width

    next_ifd_offset = (
        struct.unpack_from(endian + "I", prefix, cursor)[0]
        if count_width == 2
        else struct.unpack_from(endian + "Q", prefix, cursor)[0]
    )
    return {
        "byte_order": byte_order,
        "format": "BigTIFF" if count_width == 8 else "classic TIFF",
        "first_ifd_offset": ifd_offset,
        "ifd_entry_count": count,
        "next_ifd_offset": next_ifd_offset,
        "entries": entries,
    }


def _member_data_offset(remote: Any, info: zipfile.ZipInfo) -> int:
    if info.compress_type != DEFLATE64_METHOD:
        raise RangeRequestError(
            f"expected Deflate64 method 9 for {info.filename}, got {info.compress_type}"
        )
    if info.flag_bits & 0x1:
        raise RangeRequestError(f"refusing encrypted TIFF member: {info.filename}")

    remote.seek(info.header_offset)
    raw_header = remote.read(ZIP_LOCAL_HEADER.size)
    if len(raw_header) != ZIP_LOCAL_HEADER.size:
        raise RangeRequestError(f"short local ZIP header for {info.filename}")
    (
        signature, _version, local_flags, local_method, _mtime, _mdate,
        local_crc, local_compressed_size, local_uncompressed_size,
        filename_length, extra_length,
    ) = ZIP_LOCAL_HEADER.unpack(raw_header)
    if signature != ZIP_LOCAL_HEADER_SIGNATURE or local_method != DEFLATE64_METHOD:
        raise RangeRequestError(f"invalid local ZIP header for {info.filename}")
    if local_flags != info.flag_bits:
        raise RangeRequestError(f"local/central ZIP flags mismatch for {info.filename}")
    if local_flags & 0x1:
        raise RangeRequestError(f"refusing encrypted TIFF member: {info.filename}")

    raw_name = remote.read(filename_length)
    if len(raw_name) != filename_length:
        raise RangeRequestError(f"short local filename for {info.filename}")
    local_name = raw_name.decode("utf-8" if local_flags & 0x800 else "cp437")
    if local_name != info.filename:
        raise RangeRequestError(f"local/central filename mismatch for {info.filename}")
    if extra_length:
        extra = remote.read(extra_length)
        if len(extra) != extra_length:
            raise RangeRequestError(f"short local extra field for {info.filename}")

    if not (local_flags & 0x08):
        if (
            local_crc != info.CRC
            or local_compressed_size != info.compress_size
            or local_uncompressed_size != info.file_size
        ):
            raise RangeRequestError(f"local/central ZIP size or CRC mismatch for {info.filename}")
    return remote.tell()


def inspect_tiff_prefix(
    remote: Any,
    info: zipfile.ZipInfo,
    max_compressed_bytes: int = MAX_COMPRESSED_BYTES_PER_TIFF,
    max_prefix_bytes: int = MAX_DECOMPRESSED_PREFIX_BYTES,
) -> dict[str, Any]:
    """Inflate only enough of one member to parse its first TIFF IFD."""
    data_offset = _member_data_offset(remote, info)
    if info.compress_size <= 0:
        raise RangeRequestError(f"empty compressed TIFF member: {info.filename}")

    inflater = Inflater()
    prefix = bytearray()
    compressed_read = 0
    required_bytes: int | None = None
    while required_bytes is None or len(prefix) < required_bytes:
        if compressed_read >= min(info.compress_size, max_compressed_bytes):
            raise RangeRequestError(
                f"TIFF IFD not found within {max_compressed_bytes} compressed-byte limit"
            )
        remaining_output = max_prefix_bytes - len(prefix)
        if remaining_output <= 0:
            raise RangeRequestError(
                f"TIFF prefix exceeded {max_prefix_bytes} decompressed-byte limit"
            )
        chunk_size = min(
            CHUNK_SIZE,
            info.compress_size - compressed_read,
            max_compressed_bytes - compressed_read,
        )
        remote.seek(data_offset + compressed_read)
        compressed_chunk = remote.read(chunk_size)
        if len(compressed_chunk) != chunk_size:
            raise RangeRequestError(f"short Deflate64 chunk for {info.filename}")

        # Leave one byte of headroom. If output reaches this limit, the decoder
        # may have retained unconsumed input internally; fail rather than lose it.
        decoded = inflater.inflate(compressed_chunk, max_length=remaining_output + 1)
        compressed_read += len(compressed_chunk)
        if len(decoded) > remaining_output:
            raise RangeRequestError(
                "Deflate64 output cap reached before TIFF IFD was complete; "
                "refusing to continue with inaccessible unconsumed input"
            )
        # A valid TIFF may place its first IFD near the end of the file. Since
        # the enclosing ZIP uses sequential Deflate64, reaching that IFD would
        # require inflating nearly the entire multi-gigabyte member. Detect this
        # from the header immediately and report a bounded header-only result.
        if len(decoded) >= 8:
            layout = _tiff_layout(decoded)
            if layout is not None and layout[1] > max_prefix_bytes:
                byte_order, ifd_offset, count_width, _entry_width, _inline_width = layout
                if ifd_offset >= info.file_size:
                    raise RangeRequestError(
                        f"TIFF first-IFD offset {ifd_offset} exceeds member size {info.file_size}"
                    )
                compressed_read += len(compressed_chunk)
                return {
                    "name": info.filename,
                    "compression_method": info.compress_type,
                    "archive_member_compressed_size_bytes": info.compress_size,
                    "archive_member_uncompressed_size_bytes": info.file_size,
                    "compressed_bytes_read": compressed_read,
                    "decompressed_prefix_bytes": len(decoded),
                    "full_member_decompressed": False,
                    "whole_member_crc_verified": False,
                    "deflate_stream_complete": bool(inflater.eof),
                    "inspection_status": "header_only_ifd_beyond_prefix",
                    "tiff_header": {
                        "byte_order": byte_order,
                        "format": "BigTIFF" if count_width == 8 else "classic TIFF",
                        "first_ifd_offset": ifd_offset,
                        "first_ifd_offset_fraction_of_member": round(
                            ifd_offset / info.file_size, 8
                        ),
                        "first_ifd_accessible_within_prefix_limit": False,
                    },
                }
        if len(decoded) > remaining_output:
            raise RangeRequestError(
                "Deflate64 output cap reached before TIFF IFD was complete; "
                "refusing to continue with inaccessible unconsumed input"
            )
        prefix.extend(decoded)
        required_bytes = _ifd_required_bytes(bytes(prefix))
        if inflater.eof and (required_bytes is None or len(prefix) < required_bytes):
            raise RangeRequestError(f"Deflate64 stream ended before TIFF IFD for {info.filename}")

    return {
        "name": info.filename,
        "compression_method": info.compress_type,
        "archive_member_compressed_size_bytes": info.compress_size,
        "archive_member_uncompressed_size_bytes": info.file_size,
        "compressed_bytes_read": compressed_read,
        "decompressed_prefix_bytes": len(prefix),
        "full_member_decompressed": False,
        "whole_member_crc_verified": False,
        "deflate_stream_complete": bool(inflater.eof),
        "tiff_ifd": _parse_ifd(bytes(prefix)),
    }


def inspect_archive(
    url: str = ARCHIVE_URL,
    max_total_bytes: int = 4 * 1024 * 1024,
) -> dict[str, Any]:
    budget = RequestBudget(max_total_bytes=max_total_bytes)
    result: dict[str, Any] = {
        "status": "failed",
        "archive_url": url,
        "purpose": "bounded initial TIFF header/IFD inspection only",
        "raster_samples_read": False,
        "full_geotiff_or_overview_downloaded": False,
        "whole_member_crc_verified": False,
        "decoder": "inflate64.Inflater with bounded input chunks and output cap",
        "limits": {
            "max_total_http_range_bytes": max_total_bytes,
            "max_compressed_bytes_per_tiff": MAX_COMPRESSED_BYTES_PER_TIFF,
            "max_decompressed_prefix_bytes_per_tiff": MAX_DECOMPRESSED_PREFIX_BYTES,
            "compressed_input_chunk_bytes": CHUNK_SIZE,
        },
    }
    inspected: list[dict[str, Any]] = []
    try:
        remote = HttpRangeFile(url, budget)
        result["archive_size_bytes"] = remote.length
        with zipfile.ZipFile(remote, mode="r") as archive:
            by_name = {info.filename: info for info in archive.infolist()}
            missing = sorted(TIFF_MEMBERS - by_name.keys())
            if missing:
                raise RangeRequestError("expected TIFF members missing: " + ", ".join(missing))
            for name in sorted(TIFF_MEMBERS):
                inspected.append(
                    inspect_tiff_prefix(remote, by_name[name])
                )
        result.update({
            "status": (
                "header_only"
                if any(
                    item.get("inspection_status") == "header_only_ifd_beyond_prefix"
                    for item in inspected
                )
                else "complete"
            ),
            "rasters": inspected,
        })
    except Exception as exc:
        result["error"] = f"{type(exc).__name__}: {exc}"
        result["rasters"] = inspected
    finally:
        result["range_requests"] = budget.requests
        result["range_bytes_downloaded"] = budget.total_bytes
    return result


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", default="artifacts/usgs-frt-tiff-header")
    parser.add_argument("--max-total-mb", type=int, default=4)
    args = parser.parse_args()
    result = inspect_archive(max_total_bytes=args.max_total_mb * 1024 * 1024)
    output = Path(args.output_dir)
    output.mkdir(parents=True, exist_ok=True)
    (output / "tiff-header-inspection.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps({
        key: result.get(key) for key in (
            "status", "range_requests", "range_bytes_downloaded", "error",
        )
    }, indent=2))
    return 0 if result["status"] in {"complete", "header_only"} else 1


if __name__ == "__main__":
    raise SystemExit(main())

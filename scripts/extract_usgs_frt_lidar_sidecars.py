#!/usr/bin/env python3
"""Extract only small georeferencing/metadata sidecars from the USGS lidar ZIP.

The multi-gigabyte GeoTIFF and overview members are never read or extracted.
Deflate64 members are decoded directly from their bounded compressed byte ranges.
"""
from __future__ import annotations

import argparse
import json
import struct
import zipfile
import zlib
from pathlib import Path
from typing import Any

from inflate64 import Inflater

if __package__:
    from scripts.inventory_usgs_frt_zip_members import (
        HttpRangeFile,
        RequestBudget,
        RangeRequestError,
    )
else:  # Direct execution: Python places scripts/ rather than the repo root on sys.path.
    from inventory_usgs_frt_zip_members import (
        HttpRangeFile,
        RequestBudget,
        RangeRequestError,
    )

ARCHIVE_URL = (
    "https://coastal.er.usgs.gov/data-release/doi-P9CHC95D/"
    "data/2016_2019_LidarFiles.zip"
)
ALLOWED_MEMBERS = {
    "2016_GM_NAD83_NSRS2011_clipped_to_2016_2019_intersect.tfw",
    "2016_GM_NAD83_NSRS2011_clipped_to_2016_2019_intersect.tif.aux.xml",
    "2016_GM_NAD83_NSRS2011_clipped_to_2016_2019_intersect.tif.xml",
    "2019_GM_NAD83_NSRS2011_clipped_to_2016_2019_intersect.tfw",
    "2019_GM_NAD83_NSRS2011_clipped_to_2016_2019_intersect.tif.aux.xml",
    "2019_GM_NAD83_NSRS2011_clipped_to_2016_2019_intersect.tif.xml",
}
MAX_MEMBER_BYTES = 64 * 1024
ZIP_LOCAL_HEADER = struct.Struct("<IHHHHHIIIHH")
ZIP_LOCAL_HEADER_SIGNATURE = 0x04034B50
DEFLATE64_METHOD = 9


def _read_deflate64_member(remote: Any, info: zipfile.ZipInfo) -> bytes:
    """Read and verify one small Deflate64 member without zipfile's unsupported decoder."""
    if info.compress_type != DEFLATE64_METHOD:
        raise RangeRequestError(
            f"expected Deflate64 method 9 for {info.filename}, got {info.compress_type}"
        )
    if info.flag_bits & 0x1:
        raise RangeRequestError(f"refusing encrypted ZIP member: {info.filename}")
    if info.file_size > MAX_MEMBER_BYTES or info.compress_size > MAX_MEMBER_BYTES:
        raise RangeRequestError(
            f"refusing oversized sidecar {info.filename}: "
            f"compressed={info.compress_size}, uncompressed={info.file_size}"
        )

    remote.seek(info.header_offset)
    raw_header = remote.read(ZIP_LOCAL_HEADER.size)
    if len(raw_header) != ZIP_LOCAL_HEADER.size:
        raise RangeRequestError(f"short local ZIP header for {info.filename}")
    (
        signature, _version, local_flags, local_method, _mtime, _mdate,
        _crc, _compressed_size, _uncompressed_size, filename_length, extra_length,
    ) = ZIP_LOCAL_HEADER.unpack(raw_header)
    if signature != ZIP_LOCAL_HEADER_SIGNATURE:
        raise RangeRequestError(f"invalid local ZIP header for {info.filename}")
    if local_method != DEFLATE64_METHOD:
        raise RangeRequestError(
            f"local/central compression method mismatch for {info.filename}"
        )
    if local_flags & 0x1:
        raise RangeRequestError(f"refusing encrypted ZIP member: {info.filename}")

    raw_name = remote.read(filename_length)
    if len(raw_name) != filename_length:
        raise RangeRequestError(f"short local filename for {info.filename}")
    decoded_name = raw_name.decode("utf-8" if local_flags & 0x800 else "cp437")
    if decoded_name != info.filename:
        raise RangeRequestError(f"local/central filename mismatch for {info.filename}")
    if extra_length:
        extra = remote.read(extra_length)
        if len(extra) != extra_length:
            raise RangeRequestError(f"short local extra field for {info.filename}")

    compressed = remote.read(info.compress_size)
    if len(compressed) != info.compress_size:
        raise RangeRequestError(f"short compressed payload for {info.filename}")

    payload = Inflater().inflate(compressed)
    if len(payload) != info.file_size:
        raise RangeRequestError(
            f"uncompressed size mismatch for {info.filename}: "
            f"expected {info.file_size}, received {len(payload)}"
        )
    actual_crc = zlib.crc32(payload) & 0xFFFFFFFF
    if actual_crc != info.CRC:
        raise RangeRequestError(
            f"CRC32 mismatch for {info.filename}: "
            f"expected {info.CRC:08x}, received {actual_crc:08x}"
        )
    return payload


def extract_sidecars(
    url: str = ARCHIVE_URL,
    max_total_bytes: int = 1024 * 1024,
) -> dict[str, Any]:
    budget = RequestBudget(max_total_bytes=max_total_bytes)
    result: dict[str, Any] = {
        "status": "failed",
        "archive_url": url,
        "purpose": "six exact GeoTIFF world-file and metadata sidecars only",
        "large_geotiff_and_overview_members_downloaded": False,
        "deflate64_decoder": "inflate64",
    }
    extracted: list[dict[str, Any]] = []
    try:
        remote = HttpRangeFile(url, budget)
        result["archive_size_bytes"] = remote.length
        with zipfile.ZipFile(remote, mode="r") as archive:
            names = {info.filename for info in archive.infolist()}
            missing = sorted(ALLOWED_MEMBERS - names)
            if missing:
                raise RangeRequestError(
                    "expected lidar sidecars missing from archive: " + ", ".join(missing)
                )
            selected = [info for info in archive.infolist() if info.filename in ALLOWED_MEMBERS]
            if len(selected) != len(ALLOWED_MEMBERS):
                raise RangeRequestError(
                    f"expected exactly {len(ALLOWED_MEMBERS)} lidar sidecars, found {len(selected)}"
                )
            for info in selected:
                payload = _read_deflate64_member(remote, info)
                extracted.append({
                    "name": info.filename,
                    "size_bytes": len(payload),
                    "compressed_size_bytes": info.compress_size,
                    "compression_method": info.compress_type,
                    "crc32": f"{info.CRC:08x}",
                    "content": payload.decode("utf-8", errors="replace"),
                    "crc_verified": True,
                })
        result.update({"status": "complete", "sidecars": extracted})
    except Exception as exc:
        result["error"] = f"{type(exc).__name__}: {exc}"
    finally:
        result["range_requests"] = budget.requests
        result["range_bytes_downloaded"] = budget.total_bytes
    return result


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", default="artifacts/usgs-frt-lidar-sidecars")
    parser.add_argument("--max-total-mb", type=int, default=1)
    args = parser.parse_args()
    result = extract_sidecars(max_total_bytes=args.max_total_mb * 1024 * 1024)
    output = Path(args.output_dir)
    output.mkdir(parents=True, exist_ok=True)
    (output / "lidar-sidecar-metadata.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8"
    )
    for item in result.get("sidecars", []):
        (output / item["name"].replace("/", "__")).write_text(
            item["content"], encoding="utf-8"
        )
    print(json.dumps({
        key: result.get(key) for key in (
            "status", "archive_size_bytes", "range_requests",
            "range_bytes_downloaded", "error",
        )
    }, indent=2))
    return 0 if result["status"] == "complete" else 1


if __name__ == "__main__":
    raise SystemExit(main())

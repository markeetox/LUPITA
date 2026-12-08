#!/usr/bin/env python3
"""Extract only small georeferencing/metadata sidecars from the USGS lidar ZIP.

The multi-gigabyte GeoTIFF and overview members are never read or extracted.
The source archive uses ZIP compression method 9 (Deflate64), which the
standard-library zipfile module does not support. zipfile64 provides the
compatible ZipFile API while preserving the bounded HTTP-range reader.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import zipfile64.zipfile as zipfile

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
                if info.file_size > MAX_MEMBER_BYTES:
                    raise RangeRequestError(
                        f"refusing oversized sidecar {info.filename}: {info.file_size} bytes"
                    )
                payload = archive.read(info)
                extracted.append({
                    "name": info.filename,
                    "size_bytes": len(payload),
                    "crc32": f"{info.CRC:08x}",
                    "content": payload.decode("utf-8", errors="replace"),
                    "crc_verified_by_zipfile": True,
                    "compression_method": info.compress_type,
                })
        result.update({"status": "complete", "sidecars": extracted})
    except (OSError, RuntimeError, ValueError, zipfile.BadZipFile) as exc:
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
        json.dumps(result, indent=2) + "\\n", encoding="utf-8"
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

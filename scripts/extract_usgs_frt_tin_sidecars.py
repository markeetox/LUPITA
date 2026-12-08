#!/usr/bin/env python3
"""Extract only small metadata sidecars from the USGS processed-TIN ZIP.

The archive is accessed through bounded HTTP Range requests. Large TIN/elevation
members are never read or extracted; only per-block metadata.xml and prj.adf
sidecars are allowed.
"""
from __future__ import annotations

import argparse
import json
import re
import zipfile
from pathlib import Path
from typing import Any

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
    "data/2016_2019_ProcessedTINs.zip"
)
ALLOWED_MEMBER = re.compile(
    r"^Block0[1-5]_ProcessedTIN/(?:metadata\.xml|prj\.adf)$"
)
MAX_MEMBER_BYTES = 64 * 1024


def extract_sidecars(
    url: str = ARCHIVE_URL,
    max_total_bytes: int = 2 * 1024 * 1024,
) -> dict[str, Any]:
    budget = RequestBudget(max_total_bytes=max_total_bytes)
    result: dict[str, Any] = {
        "status": "failed",
        "archive_url": url,
        "purpose": "small processed-TIN metadata and projection sidecars only",
        "large_elevation_members_downloaded": False,
    }
    extracted: list[dict[str, Any]] = []
    try:
        remote = HttpRangeFile(url, budget)
        result["archive_size_bytes"] = remote.length
        with zipfile.ZipFile(remote, mode="r") as archive:
            selected = [
                info for info in archive.infolist()
                if ALLOWED_MEMBER.fullmatch(info.filename)
            ]
            unexpected = [
                info.filename for info in archive.infolist()
                if info.filename.endswith(("metadata.xml", "prj.adf"))
                and not ALLOWED_MEMBER.fullmatch(info.filename)
            ]
            if unexpected:
                raise RangeRequestError(
                    "unexpected sidecar paths outside the five expected blocks: "
                    + ", ".join(unexpected)
                )
            if len(selected) != 10:
                raise RangeRequestError(
                    f"expected 10 metadata/projection sidecars, found {len(selected)}"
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
    parser.add_argument("--output-dir", default="artifacts/usgs-frt-tin-metadata")
    parser.add_argument("--max-total-mb", type=int, default=2)
    args = parser.parse_args()
    result = extract_sidecars(max_total_bytes=args.max_total_mb * 1024 * 1024)
    output = Path(args.output_dir)
    output.mkdir(parents=True, exist_ok=True)
    (output / "tin-sidecar-metadata.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8"
    )
    for item in result.get("sidecars", []):
        target = output / item["name"].replace("/", "__")
        target.write_text(item["content"], encoding="utf-8")
    print(json.dumps({
        key: result.get(key) for key in (
            "status", "archive_size_bytes", "range_requests",
            "range_bytes_downloaded", "error",
        )
    }, indent=2))
    return 0 if result["status"] == "complete" else 1


if __name__ == "__main__":
    raise SystemExit(main())

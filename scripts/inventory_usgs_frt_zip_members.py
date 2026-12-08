#!/usr/bin/env python3
"""Read ZIP central directories through bounded HTTP Range requests.

No archive members are downloaded or extracted. This is a research-only
inventory tool for large USGS data-release ZIP files.
"""
from __future__ import annotations

import argparse
import io
import json
import os
import time
import urllib.error
import urllib.request
import zipfile
from dataclasses import dataclass
from pathlib import Path
from typing import Any

ARCHIVES = {
    "habitat_clips": "https://coastal.er.usgs.gov/data-release/doi-P9CHC95D/data/HabitatClips.zip",
    "lidar_files": "https://coastal.er.usgs.gov/data-release/doi-P9CHC95D/data/2016_2019_LidarFiles.zip",
    "processed_tins": "https://coastal.er.usgs.gov/data-release/doi-P9CHC95D/data/2016_2019_ProcessedTINs.zip",
}


class RangeRequestError(RuntimeError):
    pass


@dataclass
class RequestBudget:
    max_total_bytes: int
    total_bytes: int = 0
    requests: int = 0


class HttpRangeFile(io.RawIOBase):
    """Seekable read-only file facade backed only by explicit HTTP byte ranges."""

    def __init__(self, url: str, budget: RequestBudget, timeout: int = 45):
        self.url = url
        self.budget = budget
        self.timeout = timeout
        self.position = 0
        self.length = self._head_length()

    def readable(self) -> bool:
        return True

    def seekable(self) -> bool:
        return True

    def tell(self) -> int:
        return self.position

    def seek(self, offset: int, whence: int = os.SEEK_SET) -> int:
        if whence == os.SEEK_SET:
            new_position = offset
        elif whence == os.SEEK_CUR:
            new_position = self.position + offset
        elif whence == os.SEEK_END:
            new_position = self.length + offset
        else:
            raise ValueError("invalid whence")
        if new_position < 0:
            raise ValueError("negative seek position")
        self.position = new_position
        return self.position

    def _head_length(self) -> int:
        request = urllib.request.Request(
            self.url, method="HEAD",
            headers={"User-Agent": "LUPITA-research-archive-inventory/1.0"},
        )
        with urllib.request.urlopen(request, timeout=self.timeout) as response:
            if response.status != 200:
                raise RangeRequestError(f"HEAD returned HTTP {response.status}")
            if "bytes" not in (response.headers.get("Accept-Ranges") or "").lower():
                raise RangeRequestError("server does not advertise byte-range support")
            value = response.headers.get("Content-Length")
            if not value or not value.isdigit():
                raise RangeRequestError("HEAD did not provide a valid Content-Length")
            return int(value)

    def read(self, size: int = -1) -> bytes:
        if size is None or size < 0:
            size = self.length - self.position
        size = min(size, self.length - self.position)
        if size <= 0:
            return b""
        if size > 64 * 1024 * 1024:
            raise RangeRequestError(f"refusing oversized range request ({size} bytes)")
        if self.budget.total_bytes + size > self.budget.max_total_bytes:
            raise RangeRequestError("maximum cumulative range-download budget exceeded")
        start = self.position
        end = start + size - 1
        request = urllib.request.Request(
            self.url,
            headers={
                "Range": f"bytes={start}-{end}",
                "User-Agent": "LUPITA-research-archive-inventory/1.0",
            },
        )
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                if response.status != 206:
                    raise RangeRequestError(f"range GET returned HTTP {response.status}, expected 206")
                content_range = response.headers.get("Content-Range", "")
                expected = f"bytes {start}-{end}/{self.length}"
                if content_range != expected:
                    raise RangeRequestError(
                        f"unexpected Content-Range {content_range!r}; expected {expected!r}"
                    )
                payload = response.read(size + 1)
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            # zipfile's end-of-central-directory probe can swallow OSError and
            # misreport a failed HTTP range as "File is not a zip file".
            # Re-raise as RuntimeError so the actual transport failure survives.
            raise RangeRequestError(
                f"range request bytes {start}-{end} failed: {type(exc).__name__}: {exc}"
            ) from exc
        if len(payload) != size:
            raise RangeRequestError(f"short range response: expected {size}, received {len(payload)}")
        self.position += size
        self.budget.total_bytes += len(payload)
        self.budget.requests += 1
        return payload


def inventory_archive(name: str, url: str, max_total_bytes: int) -> dict[str, Any]:
    started = time.monotonic()
    budget = RequestBudget(max_total_bytes=max_total_bytes)
    result: dict[str, Any] = {
        "archive": name,
        "url": url,
        "status": "failed",
        "purpose": "central-directory inventory only; no member contents downloaded",
    }
    try:
        remote = HttpRangeFile(url, budget)
        result["archive_size_bytes"] = remote.length
        with zipfile.ZipFile(remote, mode="r") as archive:
            members = []
            for info in archive.infolist():
                members.append({
                    "name": info.filename,
                    "file_size_bytes": info.file_size,
                    "compressed_size_bytes": info.compress_size,
                    "compression": info.compress_type,
                    "crc32": f"{info.CRC:08x}",
                    "local_header_offset": info.header_offset,
                    "is_directory": info.is_dir(),
                })
            result.update({
                "status": "complete",
                "zip_member_count": len(members),
                "members": members,
                "zip_comment": archive.comment.decode("utf-8", errors="replace"),
            })
    except (urllib.error.URLError, TimeoutError, OSError, zipfile.BadZipFile,
            zipfile.LargeZipFile, RangeRequestError, ValueError) as exc:
        result["error"] = f"{type(exc).__name__}: {exc}"
    finally:
        result["range_requests"] = budget.requests
        result["range_bytes_downloaded"] = budget.total_bytes
        result["elapsed_seconds"] = round(time.monotonic() - started, 3)
    return result


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", default="artifacts/usgs-frt-zip-inventory")
    parser.add_argument("--max-total-mb-per-archive", type=int, default=128)
    parser.add_argument("--archives", nargs="*", choices=sorted(ARCHIVES), default=list(ARCHIVES))
    args = parser.parse_args()
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    budget = args.max_total_mb_per_archive * 1024 * 1024
    results = [
        inventory_archive(name, ARCHIVES[name], budget)
        for name in args.archives
    ]
    report = {
        "report_version": 1,
        "purpose": "Read-only bounded HTTP Range inventory of ZIP central directories.",
        "limits": {
            "max_total_mb_per_archive": args.max_total_mb_per_archive,
            "max_single_range_mb": 64,
            "member_contents_downloaded": False,
            "members_extracted": False,
        },
        "archives": results,
        "complete_archive_count": sum(item["status"] == "complete" for item in results),
        "failed_archive_count": sum(item["status"] != "complete" for item in results),
    }
    (output_dir / "zip-member-inventory.json").write_text(
        json.dumps(report, indent=2) + "\n", encoding="utf-8"
    )
    with (output_dir / "zip-member-inventory.txt").open("w", encoding="utf-8") as handle:
        for item in results:
            handle.write(f"## {item['archive']} [{item['status']}]\n")
            handle.write(f"Archive size: {item.get('archive_size_bytes', 'unknown')} bytes\n")
            handle.write(f"Members: {item.get('zip_member_count', 'unknown')}\n")
            handle.write(f"Range transfer: {item['range_bytes_downloaded']} bytes in {item['range_requests']} requests\n")
            if item.get("error"):
                handle.write(f"Error: {item['error']}\n")
            for member in item.get("members", []):
                handle.write(
                    f"{member['file_size_bytes']:>14}  {member['compressed_size_bytes']:>14}  "
                    f"{member['name']}\n"
                )
            handle.write("\n")
    print(json.dumps({
        "complete_archive_count": report["complete_archive_count"],
        "failed_archive_count": report["failed_archive_count"],
        "output": str(output_dir),
        "archives": [
            {k: item.get(k) for k in ("archive", "status", "archive_size_bytes",
                                      "zip_member_count", "range_bytes_downloaded", "error")}
            for item in results
        ],
    }, indent=2))
    return 0 if report["complete_archive_count"] == len(results) else 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Probe and inspect NOAA's documented RVC analysis-ready sample ZIP API.

Research-only: downloads bounded year/region ZIPs and inventories their CSV
schema and White Grunt rows. It does not classify absences or modify models.
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import re
import time
import urllib.error
import urllib.request
import zipfile
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

BASE_URL = "https://ncrmp-data-entry.fisheries.noaa.gov/rvc_analysis20/"
YEARS = (2014, 2016, 2021)
REGION = "SEFCRI"
TIMEOUT_SECONDS = 120
MAX_ZIP_BYTES = 250 * 1024 * 1024
TARGET_CODE = "HAEPLUM"


def norm(value: str) -> str:
    return re.sub(r"[^A-Z0-9]", "", (value or "").upper())


def request_bytes(url: str, *, timeout: int = TIMEOUT_SECONDS) -> tuple[bytes, dict]:
    request = urllib.request.Request(
        url, headers={"User-Agent": "LUPITA-research/1.0", "Accept": "application/zip,application/octet-stream,*/*"}
    )
    started = time.monotonic()
    with urllib.request.urlopen(request, timeout=timeout) as response:
        length_header = response.headers.get("Content-Length")
        expected = int(length_header) if length_header and length_header.isdigit() else None
        if expected is not None and expected > MAX_ZIP_BYTES:
            raise ValueError(f"Content-Length {expected} exceeds {MAX_ZIP_BYTES}-byte safety limit")
        chunks, total = [], 0
        while True:
            chunk = response.read(1024 * 1024)
            if not chunk:
                break
            total += len(chunk)
            if total > MAX_ZIP_BYTES:
                raise ValueError(f"Download exceeded {MAX_ZIP_BYTES}-byte safety limit")
            chunks.append(chunk)
        body = b"".join(chunks)
        metadata = {
            "http_status": response.status,
            "requested_url": url,
            "final_url": response.geturl(),
            "content_type": response.headers.get("Content-Type"),
            "content_length_header": length_header,
            "bytes_downloaded": len(body),
            "elapsed_seconds": round(time.monotonic() - started, 3),
        }
        return body, metadata


def inspect_zip(body: bytes, year: int, output_dir: Path) -> dict:
    zip_path = output_dir / f"noaa_rvc_{REGION.lower()}_{year}_samples.zip"
    zip_path.write_bytes(body)
    with zipfile.ZipFile(io.BytesIO(body)) as archive:
        members = [item for item in archive.infolist() if not item.is_dir()]
        csv_members = [item for item in members if item.filename.lower().endswith(".csv")]
        report = {
            "archive_members": [{"name": item.filename, "uncompressed_bytes": item.file_size} for item in members],
            "csv_files": [],
        }
        for member in csv_members:
            with archive.open(member) as raw:
                text = io.TextIOWrapper(raw, encoding="utf-8-sig", newline="")
                reader = csv.DictReader(text)
                headers = reader.fieldnames or []
                normalized = {norm(name): name for name in headers}
                row_count = 0
                region_counts = Counter()
                species_counts = Counter()
                target_num_counts = Counter()
                target_num_values = set()
                examples = {}
                for row in reader:
                    row_count += 1
                    region_field = normalized.get("REGION")
                    species_field = normalized.get("SPECIESCD")
                    num_field = normalized.get("NUM")
                    if region_field:
                        region_counts[(row.get(region_field) or "").strip()] += 1
                    if species_field:
                        species = (row.get(species_field) or "").strip()
                        species_counts[species] += 1
                        if norm(species) == TARGET_CODE:
                            value = (row.get(num_field) or "").strip() if num_field else ""
                            target_num_counts[value] += 1
                            target_num_values.add(value)
                            for key in ("YEAR", "MONTH", "DAY", "PRIMARYSAMPLEUNIT", "STATIONNR", "REGION", "NUM"):
                                actual = normalized.get(key)
                                if actual and key not in examples:
                                    examples[key] = row.get(actual)
                report["csv_files"].append({
                    "member": member.filename,
                    "headers": headers,
                    "row_count": row_count,
                    "region_row_counts": dict(region_counts),
                    "distinct_species_codes": len(species_counts),
                    "white_grunt_code_row_count": sum(target_num_counts.values()),
                    "white_grunt_NUM_value_counts": dict(target_num_counts),
                    "white_grunt_field_examples": examples,
                    "key_fields_present": {
                        field: field in normalized for field in (
                            "PRIMARYSAMPLEUNIT", "STATIONNR", "YEAR", "MONTH", "DAY",
                            "SPECIESCD", "NUM", "REGION"
                        )
                    },
                })
    report["saved_zip"] = str(zip_path)
    return report


def run(output_dir: Path, years=YEARS, downloader=request_bytes) -> dict:
    output_dir.mkdir(parents=True, exist_ok=True)
    results = []
    for year in years:
        # Match the URL construction documented in NOAA's maintained R package.
        url = f"{BASE_URL}/samples/index.zip?year={year}&region={REGION}"
        try:
            body, metadata = downloader(url)
            inspected = inspect_zip(body, year, output_dir)
            results.append({"year": year, "status": "downloaded_and_inspected", **metadata, **inspected})
        except Exception as error:
            results.append({
                "year": year, "status": "failed", "requested_url": url,
                "error_type": type(error).__name__, "error": str(error),
            })
    return {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "purpose": "Research-only retrieval and schema inventory; does not validate SSU absences.",
        "base_url": BASE_URL,
        "region": REGION,
        "max_zip_bytes": MAX_ZIP_BYTES,
        "timeout_seconds_per_request": TIMEOUT_SECONDS,
        "results": results,
        "interpretation": (
            "A downloaded ZIP and matching columns do not establish complete SSU-universe coverage, "
            "date equivalence with the ERDDAP Date_UTC key, or explicit target-species zero semantics. "
            "Inspect those independently before adapting the parent validator."
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path("artifacts/white-grunt-rvc/noaa-api"))
    parser.add_argument("--output", type=Path, default=Path("artifacts/white-grunt-rvc/noaa-api-probe.json"))
    args = parser.parse_args()
    report = run(args.output_dir)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))
    # Retrieval failures are captured as research findings; workflow step is non-blocking.
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

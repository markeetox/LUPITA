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
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

BASE_URL = "https://ncrmp-data-entry.fisheries.noaa.gov/rvc_analysis20"
YEARS = tuple(range(2014, 2025))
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
    """Inspect one year file and summarize explicit target-species SSU rows."""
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
                target_ssu_values = defaultdict(list)
                ssu_universe = set()
                invalid_ssu_key_rows = 0
                invalid_target_num_rows = 0
                target_rows_without_ssu_key = 0
                target_num_positive_rows = 0
                target_num_zero_rows = 0
                sample_year_value_counts = Counter()
                sample_year_zero_rows = 0
                sample_year_missing_rows = 0
                sample_year_mismatch_rows = 0
                sample_year_invalid_rows = 0
                examples = {}
                key_columns = (
                    "PRIMARYSAMPLEUNIT", "STATIONNR", "YEAR",
                    "MONTH", "DAY", "REGION",
                )
                key_fields_present = {field: field in normalized for field in key_columns}
                can_build_ssu_key = all(key_fields_present.values())

                for row in reader:
                    row_count += 1
                    region_field = normalized.get("REGION")
                    species_field = normalized.get("SPECIESCD")
                    num_field = normalized.get("NUM")
                    if region_field:
                        region_counts[(row.get(region_field) or "").strip()] += 1
                    species = (row.get(species_field) or "").strip() if species_field else ""
                    if species_field:
                        species_counts[species] += 1

                    sample_year_field = normalized.get("SAMPLEYEAR")
                    year_field = normalized.get("YEAR")
                    if sample_year_field:
                        sample_year_text = (row.get(sample_year_field) or "").strip()
                        if not sample_year_text:
                            sample_year_missing_rows += 1
                        else:
                            sample_year_value_counts[sample_year_text] += 1
                            try:
                                sample_year_number = float(sample_year_text)
                                survey_year_number = float((row.get(year_field) or "").strip()) if year_field else None
                                if sample_year_number == 0:
                                    sample_year_zero_rows += 1
                                elif survey_year_number is None or sample_year_number != survey_year_number:
                                    sample_year_mismatch_rows += 1
                            except (TypeError, ValueError):
                                sample_year_invalid_rows += 1

                    key = None
                    if can_build_ssu_key:
                        key_values = tuple((row.get(normalized[field]) or "").strip() for field in key_columns)
                        if all(key_values):
                            key = key_values
                            ssu_universe.add(key)
                        else:
                            invalid_ssu_key_rows += 1

                    if norm(species) != TARGET_CODE:
                        continue

                    value_text = (row.get(num_field) or "").strip() if num_field else ""
                    target_num_counts[value_text] += 1
                    if key is None:
                        target_rows_without_ssu_key += 1
                    else:
                        try:
                            value = float(value_text)
                            if not (value >= 0 and value < float("inf")):
                                raise ValueError("NUM must be finite and non-negative")
                            target_ssu_values[key].append(value)
                        except (TypeError, ValueError):
                            target_ssu_values[key].append(None)
                            invalid_target_num_rows += 1

                    if value_text == "0":
                        target_num_zero_rows += 1
                    else:
                        try:
                            if float(value_text) > 0:
                                target_num_positive_rows += 1
                        except (TypeError, ValueError):
                            pass

                    for key_name in ("YEAR", "MONTH", "DAY", "PRIMARYSAMPLEUNIT", "STATIONNR", "REGION", "NUM"):
                        actual = normalized.get(key_name)
                        if actual and key_name not in examples:
                            examples[key_name] = row.get(actual)

                target_positive_ssus = 0
                target_zero_only_ssus = 0
                target_unknown_ssus = 0
                for values in target_ssu_values.values():
                    if any(value is None for value in values):
                        target_unknown_ssus += 1
                    elif any(value > 0 for value in values):
                        target_positive_ssus += 1
                    elif values and all(value == 0 for value in values):
                        target_zero_only_ssus += 1

                target_ssu_count = len(target_ssu_values)
                universe_count = len(ssu_universe)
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
                        field: key_fields_present.get(field, field in normalized)
                        for field in (
                            "PRIMARYSAMPLEUNIT", "STATIONNR", "YEAR", "MONTH", "DAY",
                            "SPECIESCD", "NUM", "REGION"
                        )
                    },
                    "sample_year_quality": {
                        "field_present": "SAMPLEYEAR" in normalized,
                        "value_counts": dict(sample_year_value_counts),
                        "zero_row_count": sample_year_zero_rows,
                        "missing_row_count": sample_year_missing_rows,
                        "mismatch_with_YEAR_row_count": sample_year_mismatch_rows,
                        "invalid_row_count": sample_year_invalid_rows,
                        "keying_rule": "Use YEAR/MONTH/DAY for the survey date; sample_year is an auxiliary field and is not used in SSU keys.",
                    },
                    "ssu_summary": {
                        "parent_ssu_universe_count": universe_count,
                        "target_species_ssu_count": target_ssu_count,
                        "target_species_ssu_coverage_pct": (
                            round(100 * target_ssu_count / universe_count, 3)
                            if universe_count else None
                        ),
                        "target_positive_ssu_count": target_positive_ssus,
                        "target_explicit_zero_only_ssu_count": target_zero_only_ssus,
                        "target_unknown_num_ssu_count": target_unknown_ssus,
                        "target_missing_row_ssu_count": max(0, universe_count - target_ssu_count),
                        "target_rows_without_valid_ssu_key": target_rows_without_ssu_key,
                        "invalid_ssu_key_rows": invalid_ssu_key_rows,
                        "invalid_target_num_rows": invalid_target_num_rows,
                        "target_positive_num_row_count": target_num_positive_rows,
                        "target_zero_num_row_count": target_num_zero_rows,
                        "interpretation": (
                            "Explicit target-species zero-only SSUs are candidate non-detections, "
                            "not validated absences. Confirm the exact source version and QA/QC "
                            "semantics before using them as labels."
                        ),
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

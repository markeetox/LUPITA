#!/usr/bin/env python3
"""Compare White Grunt ERDDAP SSUs with NOAA year-specific SEFCRI analysis-ready files.

Research-only. Downloads public parent CSVs, verifies the sampled SSU universe,
and classifies target-species SSUs as positive, explicit zero, or absent target
row. Missing rows are never converted into zero observations.
"""
from __future__ import annotations

import argparse
import csv
import json
import random
import re
import time
import urllib.error
import urllib.request
from collections import defaultdict
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path

SOURCES = {
    2014: ("https://www.ncei.noaa.gov/archive/accession/0156445/3.3/data/0-data/DataArchivePackage/DataArchivePackage/AnalysisReadyDatasets/sefcri2014_dat2.csv", "sefcri2014_dat2.csv"),
    2016: ("https://www.ncei.noaa.gov/archive/accession/0169400/2.2/data/0-data/NCRMP_Florida_2016_Fish/NCRMP_Florida_2016_Fish/Data_Sets/Analysis_Ready_Data/SEFCRI_2016_AnalysisReady.csv", "SEFCRI_2016_AnalysisReady.csv"),
    2021: ("https://www.ncei.noaa.gov/archive/accession/0253454/1.1/data/0-data/NCRMP_Florida_2021_Fish/Data_Sets/Analysis_Ready_Data/NCRMP_SEFCRI2021_Fish_Data01_AnalysisReady.csv", "NCRMP_SEFCRI2021_Fish_Data01_AnalysisReady.csv"),
}
TARGET_CODE = "HAEPLUM"
REQUIRED = {"PRIMARY_SAMPLE_UNIT", "STATION_NR", "Year", "Month", "DAY", "SPECIES_CD", "NUM", "REGION"}
RETRYABLE_HTTP_CODES = {408, 425, 429, 500, 502, 503, 504}
DOWNLOAD_ATTEMPTS = 3
DOWNLOAD_TIMEOUT_SECONDS = 30


def norm_code(value: str) -> str:
    return re.sub(r"[^A-Z0-9]", "", (value or "").upper())


def num(value: str) -> float:
    return float(value.strip())


def int_field(row: dict, name: str) -> int:
    value = float(row[name])
    if not value.is_integer():
        raise ValueError(f"Expected integer {name}, got {row[name]!r}")
    return int(value)


def identifier_field(row: dict, name: str) -> str:
    """Preserve NOAA sampling-unit identifiers, which may be alphanumeric."""
    value = (row.get(name) or "").strip().upper()
    if not value:
        raise ValueError(f"Missing required identifier {name}")
    return value


def ssu_key(row: dict, year_field: str = "Year") -> tuple:
    region = norm_code(row.get("REGION", ""))
    if region in {"SECFRI", "SEFCRI"}:
        region = "SEFCRI"
    return (
        int_field(row, year_field), int_field(row, "Month"), int_field(row, "DAY"),
        identifier_field(row, "PRIMARY_SAMPLE_UNIT"),
        identifier_field(row, "STATION_NR"), region,
    )


def retry_delay(error: Exception, attempt: int) -> float:
    """Honor Retry-After when present; otherwise use bounded exponential backoff."""
    headers = getattr(error, "headers", None)
    retry_after = headers.get("Retry-After") if headers else None
    if retry_after:
        try:
            return min(120.0, max(0.0, float(retry_after)))
        except ValueError:
            try:
                target = parsedate_to_datetime(retry_after)
                return min(120.0, max(0.0, (target - datetime.now(target.tzinfo)).total_seconds()))
            except (TypeError, ValueError, OverflowError):
                pass
    return min(60.0, 5.0 * (2 ** (attempt - 1))) + random.uniform(0.0, 1.0)


def download(url: str, path: Path, attempts: int = DOWNLOAD_ATTEMPTS) -> None:
    """Download atomically, retrying transient NOAA/proxy and network failures."""
    request = urllib.request.Request(
        url, headers={"User-Agent": "LUPITA-research/1.0", "Accept": "text/csv,*/*"}
    )
    partial_path = path.with_name(path.name + ".part")
    last_error = None

    for attempt in range(1, attempts + 1):
        try:
            with urllib.request.urlopen(request, timeout=DOWNLOAD_TIMEOUT_SECONDS) as response, partial_path.open("wb") as output:
                while chunk := response.read(1024 * 1024):
                    output.write(chunk)
            partial_path.replace(path)
            return
        except urllib.error.HTTPError as error:
            last_error = error
            retryable = error.code in RETRYABLE_HTTP_CODES
            error.close()
        except (urllib.error.URLError, TimeoutError, ConnectionError) as error:
            last_error = error
            retryable = True

        if not retryable or attempt == attempts:
            break
        delay = retry_delay(last_error, attempt)
        print(
            f"Download attempt {attempt}/{attempts} failed for {path.name}: "
            f"{last_error}. Retrying in {delay:.1f}s.",
            flush=True,
        )
        time.sleep(delay)

    partial_path.unlink(missing_ok=True)
    raise RuntimeError(
        f"Unable to download {url} after {attempt} attempt(s): {last_error}"
    ) from last_error


def analyze_parent(year: int, path: Path) -> dict:
    universe = set()
    target_rows = defaultdict(list)
    row_count = 0
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        fields = set(reader.fieldnames or [])
        missing = REQUIRED - fields
        if missing:
            raise ValueError(f"{year} parent CSV missing columns: {sorted(missing)}")
        for row in reader:
            row_count += 1
            if norm_code(row.get("REGION", "")) not in {"SECFRI", "SEFCRI"}:
                continue
            key = ssu_key(row)
            universe.add(key)
            if norm_code(row.get("SPECIES_CD", "")) == TARGET_CODE:
                target_rows[key].append(num(row["NUM"]))

    positive = {key for key, values in target_rows.items() if sum(values) > 0}
    explicit_zero = {key for key, values in target_rows.items() if sum(values) == 0}
    return {
        "year": year, "parent_row_count": row_count, "parent_ssu_universe_count": len(universe),
        "target_species_ssu_count": len(target_rows), "target_positive_ssu_count": len(positive),
        "target_explicit_zero_ssu_count": len(explicit_zero),
        "target_absent_row_ssu_count": len(universe - set(target_rows)),
        "universe": universe, "positive": positive, "explicit_zero": explicit_zero,
        "target_rows": target_rows,
    }


def load_erddap(path: Path) -> dict:
    totals = defaultdict(float)
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            key = (
                int_field(row, "YEAR"), int_field(row, "MONTH"), int_field(row, "DAY"),
                identifier_field(row, "PRIMARY_SAMPLE_UNIT"),
                identifier_field(row, "STATION_NR"), "SEFCRI",
            )
            totals[key] += num(row["NUM"])
    return totals


def compare(parent: dict, erddap: dict) -> dict:
    year = parent["year"]
    current = {key: value for key, value in erddap.items() if key[0] == year}
    candidate_zero = {key for key, value in current.items() if value == 0}
    current_positive = {key for key, value in current.items() if value > 0}
    zero_in_universe = candidate_zero & parent["universe"]
    zero_explicit = zero_in_universe & parent["explicit_zero"]
    zero_missing_target = zero_in_universe - parent["explicit_zero"] - parent["positive"]
    zero_outside = candidate_zero - parent["universe"]
    positive_in_universe = current_positive & parent["universe"]
    positive_parent = positive_in_universe & parent["positive"]
    mismatched_positive = {
        key for key in positive_in_universe & parent["positive"]
        if abs(current[key] - sum(parent["target_rows"][key])) > 1e-6
    }
    return {
        "year": year,
        "erddap_ssu_count": len(current),
        "erddap_positive_ssu_count": len(current_positive),
        "erddap_zero_only_ssu_count": len(candidate_zero),
        "candidate_zero_ssus_in_parent_universe": len(zero_in_universe),
        "candidate_zero_ssus_with_explicit_parent_zero": len(zero_explicit),
        "candidate_zero_ssus_in_universe_but_no_target_zero": len(zero_missing_target),
        "candidate_zero_ssus_not_in_parent_universe": len(zero_outside),
        "erddap_positive_ssus_in_parent_universe": len(positive_in_universe),
        "positive_ssus_also_positive_in_parent": len(positive_parent),
        "positive_ssu_count_mismatches": len(mismatched_positive),
        "zero_validation_status": (
            "explicit_zero_supported_for_matched_ssus"
            if candidate_zero and len(zero_explicit) == len(candidate_zero)
            else "partial_or_unresolved"
        ),
        "caution": "Only matched SSUs with explicit target-species NUM=0 in the parent file are supported non-detections. Missing target rows and SSUs outside the parent universe remain unknown.",
    }


def validate_sources(
    erddap: dict,
    output_dir: Path,
    sources: dict | None = None,
    downloader=None,
) -> tuple[list[dict], list[dict], str]:
    """Validate each year independently so one unavailable NOAA file cannot erase other results."""
    sources = SOURCES if sources is None else sources
    downloader = download if downloader is None else downloader
    results = []
    source_errors = []

    for year, (url, filename) in sources.items():
        path = output_dir / filename
        try:
            downloader(url, path)
            parent = analyze_parent(year, path)
            result = compare(parent, erddap)
            result.update({
                key: value for key, value in parent.items()
                if key not in {"universe", "positive", "explicit_zero", "target_rows"}
            })
            results.append(result)
        except Exception as error:
            source_errors.append({
                "year": year,
                "url": url,
                "filename": filename,
                "error_type": type(error).__name__,
                "error": str(error),
            })
            print(
                f"Parent validation failed for {year} ({filename}): "
                f"{type(error).__name__}: {error}",
                flush=True,
            )

    if results and source_errors:
        status = "partial"
    elif results:
        status = "complete"
    else:
        status = "failed"
    return results, source_errors, status


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--erddap-csv", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, default=Path("artifacts/white-grunt-parent-check"))
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    erddap = load_erddap(args.erddap_csv)
    results, source_errors, status = validate_sources(erddap, args.output_dir)
    report = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "purpose": "Year-specific parent-file validation of White Grunt zero-only SSUs; not a production model input.",
        "target_species_code_normalized": TARGET_CODE,
        "sources": {str(year): {"url": url, "filename": name} for year, (url, name) in SOURCES.items()},
        "overall_status": status,
        "successful_year_count": len(results),
        "failed_year_count": len(source_errors),
        "results": results,
        "source_errors": source_errors,
        "overall_interpretation": "Do not promote any zero-only SSU to a validated non-detection unless the parent analysis-ready file contains the same SSU key and an explicit target-species row whose NUM total is zero. A failed or unavailable year remains unvalidated; successful years do not imply validation for other years.",
    }
    output = args.output_dir / "white_grunt_parent_zero_validation.json"
    output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()

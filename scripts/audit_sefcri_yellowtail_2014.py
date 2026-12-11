#!/usr/bin/env python3
"""Research-only audit of NOAA's 2014 SEFCRI RVC analysis-ready table.

This script preserves the distinction between positive observations, explicit
zero-count records, rows with unknown counts, and sample units with no
Yellowtail record. It does not infer fish absence from missing rows.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
from collections import Counter, defaultdict
from pathlib import Path
from typing import Iterable

import requests

CSV_URL = (
    "https://www.ncei.noaa.gov/archive/accession/0156445/3.3/data/0-data/"
    "DataArchivePackage/DataArchivePackage/AnalysisReadyDatasets/sefcri2014_dat2.csv"
)
SPECIES_DICTIONARY_URL = (
    "https://www.ncei.noaa.gov/archive/accession/0156445/3.3/data/1-data/"
    "Data_Documentation/CodeDictionary_Sept2018_SPECIES.csv"
)
NCEI_ACCESSION = "0156445"
EXPECTED_YEAR = 2014
BOUNDS = {"west": -83.1036, "east": -79.9938, "south": 24.4318, "north": 27.18972}
REQUIRED_COLUMNS = {
    "PRIMARY_SAMPLE_UNIT", "YEAR", "MONTH", "DAY", "STATION_NR",
    "LAT_DEGREES", "LON_DEGREES", "DEPTH", "UNDERWATER_VISIBILITY",
    "HABITAT_CD", "SPECIES_NR", "SPECIES_CD", "LEN", "NUM", "TIME_SEEN",
    "STRAT", "REGION",
}
SAMPLE_KEY_COLUMNS = ("PRIMARY_SAMPLE_UNIT", "YEAR", "MONTH", "DAY", "STATION_NR", "REGION")
SAMPLE_CONTEXT_COLUMNS = (
    "LAT_DEGREES", "LON_DEGREES", "DEPTH", "UNDERWATER_VISIBILITY",
    "HABITAT_CD", "STRAT",
)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def download_file(url: str, destination: Path, session=None) -> dict:
    client = session or requests.Session()
    response = client.get(url, stream=True, timeout=(20, 180))
    response.raise_for_status()
    content_type = response.headers.get("Content-Type", "")
    content_disposition = response.headers.get("Content-Disposition", "")
    digest = hashlib.sha256()
    byte_count = 0
    with destination.open("wb") as handle:
        for chunk in response.iter_content(chunk_size=1024 * 1024):
            if not chunk:
                continue
            handle.write(chunk)
            digest.update(chunk)
            byte_count += len(chunk)
    if byte_count == 0:
        raise RuntimeError(f"Downloaded empty source file: {url}")
    with destination.open("rb") as handle:
        preview = handle.read(2048).decode("utf-8-sig", errors="replace")
    return {
        "url": url,
        "bytes": byte_count,
        "sha256": digest.hexdigest(),
        "content_type": content_type,
        "content_disposition": content_disposition,
        "first_2kb_preview": preview,
    }


def normalized_column_map(fieldnames: Iterable[str]) -> dict[str, str]:
    return {str(name).strip().casefold(): str(name) for name in fieldnames if name is not None}


def load_yellowtail_codes(dictionary_path: Path) -> dict:
    with dictionary_path.open("r", encoding="utf-8-sig", newline="") as handle:
        sample = handle.read(8192)
        handle.seek(0)
        try:
            dialect = csv.Sniffer().sniff(sample, delimiters=",;\t|")
        except csv.Error:
            dialect = csv.excel
        reader = csv.DictReader(handle, dialect=dialect)
        columns = normalized_column_map(reader.fieldnames or [])
        # NOAA's published 2018 dictionary uses SPECIES_CD, while earlier
        # fixtures/exports may label the same key Species_Code.
        code_column = columns.get("species_code") or columns.get("species_cd")
        needed = {"scientific_name", "common_name", "species_nr"}
        missing = needed - set(columns)
        if code_column is None:
            missing.add("species_code/species_cd")
        if missing:
            raise ValueError(
                "Species dictionary schema mismatch: "
                f"delimiter={dialect.delimiter!r}, "
                f"headers={reader.fieldnames!r}, missing={sorted(missing)}"
            )
        matches = []
        for row in reader:
            scientific = (row[columns["scientific_name"]] or "").strip().casefold()
            common = (row[columns["common_name"]] or "").strip().casefold()
            if scientific == "ocyurus chrysurus" or common == "yellowtail snapper":
                matches.append({
                    "species_code": (row[code_column] or "").strip(),
                    "scientific_name": (row[columns["scientific_name"]] or "").strip(),
                    "common_name": (row[columns["common_name"]] or "").strip(),
                    "species_nr": (row[columns["species_nr"]] or "").strip(),
                })
    if not matches:
        raise ValueError("Yellowtail Snapper is not present in the NOAA species dictionary")
    codes = {item["species_code"] for item in matches if item["species_code"]}
    numbers = {item["species_nr"] for item in matches if item["species_nr"]}
    if len(codes) != 1 or len(numbers) != 1:
        raise ValueError(f"Yellowtail Snapper dictionary mapping is ambiguous: {matches}")
    return {
        "species_code": next(iter(codes)),
        "species_nr": next(iter(numbers)),
        "scientific_name": matches[0]["scientific_name"],
        "common_name": matches[0]["common_name"],
        "dictionary_matches": matches,
    }


def _finite_float(value: str, field: str, row_number: int, allow_blank: bool = False):
    raw = (value or "").strip()
    if not raw or raw.casefold() in {".", "na", "n/a", "null", "unknown"}:
        if allow_blank:
            return None
        raise ValueError(f"Blank {field} at CSV row {row_number}")
    try:
        number = float(raw)
    except ValueError as exc:
        raise ValueError(f"Invalid {field} at CSV row {row_number}: {raw!r}") from exc
    if not math.isfinite(number):
        raise ValueError(f"Non-finite {field} at CSV row {row_number}")
    return number


def _sample_key(row: dict) -> tuple[str, ...]:
    values = tuple((row.get(name) or "").strip() for name in SAMPLE_KEY_COLUMNS)
    if any(not value for value in values):
        raise ValueError(f"Sample identity contains a blank required field: {values}")
    return values


def audit_csv(csv_path: Path, dictionary: dict, output_dir: Path) -> dict:
    target_code = dictionary["species_code"].casefold()
    target_number = dictionary["species_nr"]
    sample_context = {}
    sample_target_rows = defaultdict(list)
    target_rows = []
    all_rows = 0
    exact_rows = set()
    duplicate_exact_rows = 0
    region_counts = Counter()
    missing_count_rows = 0
    target_code_hits = 0
    target_number_hits = 0

    with csv_path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames:
            raise ValueError("Source CSV has no header")
        columns = normalized_column_map(reader.fieldnames)
        missing = {name.casefold() for name in REQUIRED_COLUMNS} - set(columns)
        if missing:
            raise ValueError(f"Source CSV missing required columns: {sorted(missing)}")
        for row_number, row in enumerate(reader, start=2):
            all_rows += 1
            # NOAA publishes uppercase YEAR/MONTH headers; normalize all source headers once.
            row = {str(k).strip().upper(): (v if v is not None else "") for k, v in row.items() if k is not None}
            year = int(_finite_float(row["YEAR"], "YEAR", row_number))
            if year != EXPECTED_YEAR:
                raise ValueError(f"Unexpected year {year} at CSV row {row_number}")
            lat = _finite_float(row["LAT_DEGREES"], "LAT_DEGREES", row_number)
            lon = _finite_float(row["LON_DEGREES"], "LON_DEGREES", row_number)
            if not (BOUNDS["south"] <= lat <= BOUNDS["north"] and BOUNDS["west"] <= lon <= BOUNDS["east"]):
                raise ValueError(f"Coordinate outside NCEI accession bounds at CSV row {row_number}: {lon},{lat}")
            key = _sample_key(row)
            context = tuple((row.get(name) or "").strip() for name in SAMPLE_CONTEXT_COLUMNS)
            previous = sample_context.setdefault(key, context)
            if previous != context:
                raise ValueError(f"Inconsistent sample context for sample unit {key}")
            region_counts[row["REGION"].strip()] += 1

            frozen = tuple(sorted(row.items()))
            if frozen in exact_rows:
                duplicate_exact_rows += 1
            else:
                exact_rows.add(frozen)

            code_hit = row["SPECIES_CD"].strip().casefold() == target_code
            number_hit = row["SPECIES_NR"].strip() == target_number
            if code_hit != number_hit:
                raise ValueError(
                    f"Species code/number disagreement at CSV row {row_number}: "
                    f"{row['SPECIES_CD']!r}/{row['SPECIES_NR']!r}"
                )
            if not code_hit:
                continue

            target_code_hits += int(code_hit)
            target_number_hits += int(number_hit)
            count_value = _finite_float(row["NUM"], "NUM", row_number, allow_blank=True)
            if count_value is None:
                missing_count_rows += 1
                count_state = "unknown_count"
            elif count_value < 0:
                raise ValueError(f"Negative NUM at CSV row {row_number}")
            elif count_value == 0:
                count_state = "explicit_zero"
            else:
                count_state = "positive"
            enriched = dict(row)
            enriched["COUNT_STATE"] = count_state
            target_rows.append(enriched)
            sample_target_rows[key].append(count_state)

    if all_rows == 0:
        raise ValueError("Source CSV contains no data rows")
    if target_code_hits != target_number_hits:
        raise ValueError("Species dictionary code and numeric key do not match consistently")

    all_sample_keys = set(sample_context)
    target_sample_keys = set(sample_target_rows)
    sample_status = []
    for key in sorted(all_sample_keys):
        states = sample_target_rows.get(key, [])
        if not states:
            status = "no_yellowtail_record"
        elif "positive" in states:
            status = "positive_observation"
        elif "unknown_count" in states:
            status = "yellowtail_record_count_unknown"
        elif all(state == "explicit_zero" for state in states):
            status = "explicit_zero_record"
        else:
            status = "mixed_zero_record_state"
        context = sample_context[key]
        item = dict(zip(SAMPLE_KEY_COLUMNS, key))
        item.update(dict(zip(SAMPLE_CONTEXT_COLUMNS, context)))
        item["yellowtail_record_count"] = len(states)
        item["yellowtail_sample_status"] = status
        sample_status.append(item)

    output_dir.mkdir(parents=True, exist_ok=True)
    target_path = output_dir / "yellowtail_2014_sefcri_rows.csv"
    if target_rows:
        with target_path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(target_rows[0].keys()))
            writer.writeheader()
            writer.writerows(target_rows)
    else:
        target_path.write_text("", encoding="utf-8")

    status_path = output_dir / "yellowtail_2014_sefcri_sample_status.csv"
    with status_path.open("w", encoding="utf-8", newline="") as handle:
        fieldnames = list(sample_status[0].keys()) if sample_status else list(SAMPLE_KEY_COLUMNS)
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(sample_status)

    state_counts = Counter(row["COUNT_STATE"] for row in target_rows)
    fish_count_sum = sum(
        float(row["NUM"]) for row in target_rows
        if (row["NUM"] or "").strip().casefold() not in {"", ".", "na", "n/a", "null", "unknown"}
    )
    summary = {
        "source": {
            "ncei_accession": NCEI_ACCESSION,
            "csv_url": CSV_URL,
            "species_dictionary_url": SPECIES_DICTIONARY_URL,
            "source_csv_sha256": sha256_file(csv_path),
            "source_csv_bytes": csv_path.stat().st_size,
        },
        "scope": {
            "year": EXPECTED_YEAR,
            "ncei_bounds_wgs84": BOUNDS,
            "region_values": dict(sorted(region_counts.items())),
        },
        "species": dictionary,
        "counts": {
            "source_rows": all_rows,
            "unique_primary_sampling_units": len({key[0] for key in all_sample_keys}),
            "unique_secondary_sampling_units": len(all_sample_keys),
            "yellowtail_rows": len(target_rows),
            "yellowtail_positive_rows": state_counts.get("positive", 0),
            "yellowtail_explicit_zero_rows": state_counts.get("explicit_zero", 0),
            "yellowtail_unknown_count_rows": state_counts.get("unknown_count", 0),
            "yellowtail_secondary_sampling_units_positive": sum(1 for item in sample_status if item["yellowtail_sample_status"] == "positive_observation"),
            "yellowtail_secondary_sampling_units_zero_only": sum(1 for item in sample_status if item["yellowtail_sample_status"] == "explicit_zero_record"),
            "secondary_sampling_units_with_positive_and_zero_rows": sum(
                1 for key, states in sample_target_rows.items()
                if "positive" in states and "explicit_zero" in states
            ),
            "zero_rows_in_positive_secondary_sampling_units": sum(
                1 for key, states in sample_target_rows.items()
                if "positive" in states
                for state in states if state == "explicit_zero"
            ),
            "secondary_sampling_units_with_no_yellowtail_record": sum(1 for item in sample_status if item["yellowtail_sample_status"] == "no_yellowtail_record"),
            "secondary_sampling_units_with_unknown_yellowtail_count": sum(1 for item in sample_status if item["yellowtail_sample_status"] == "yellowtail_record_count_unknown"),
            "sum_of_source_NUM_values": fish_count_sum,
            "missing_NUM_rows_in_target_species": missing_count_rows,
            "duplicate_exact_source_rows": duplicate_exact_rows,
        },
        "interpretation": {
            "zero_rows_are_source_generated_analysis_ready_values": True,
            "zero_rows_are_direct_field_observations": False,
            "zero_only_secondary_sampling_units_are_validated_non_detections": False,
            "no_yellowtail_record_is_absence": False,
            "missing_rows_are_zero": False,
            "production_eligible": False,
            "note": (
                "NOAA RVC parent InPort lineage states that analysis-ready files average "
                "replicates at the Second Stage Unit (SSU) and add all zeros for calculations. "
                "NUM=0 is therefore a source-encoded analysis-ready zero, not an independent "
                "raw diver observation. A zero-only SSU is a candidate surveyed non-detection, "
                "but remains unvalidated until sample completion/denominator and source-version "
                "counts are reconciled. The 2014 SEFCRI report lists 308 sampled PSUs, while "
                "this CSV contains 339 distinct PRIMARY_SAMPLE_UNIT identifiers. Missing rows "
                "remain unknown and are never converted to zero."
            ),
        },
        "outputs": {
            "yellowtail_rows": target_path.name,
            "sample_status": status_path.name,
        },
    }
    (output_dir / "yellowtail_2014_sefcri_audit.json").write_text(
        json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    return summary


def run(output_dir: Path, session=None) -> dict:
    output_dir.mkdir(parents=True, exist_ok=True)
    source_dir = output_dir / "source"
    source_dir.mkdir(parents=True, exist_ok=True)
    csv_path = source_dir / "sefcri2014_dat2.csv"
    dictionary_path = source_dir / "CodeDictionary_Sept2018_SPECIES.csv"
    def source_record(url: str, path: Path) -> dict:
        if path.is_file() and path.stat().st_size:
            with path.open("rb") as handle:
                preview = handle.read(2048).decode("utf-8-sig", errors="replace")
            return {
                "url": url,
                "bytes": path.stat().st_size,
                "sha256": sha256_file(path),
                "content_type": "",
                "content_disposition": "",
                "first_2kb_preview": preview,
                "status": "reused_existing_file",
            }
        record = download_file(url, path, session=session)
        record["status"] = "downloaded"
        return record

    csv_download = source_record(CSV_URL, csv_path)
    dictionary_download = source_record(SPECIES_DICTIONARY_URL, dictionary_path)
    download_manifest = {
        "ncei_accession": NCEI_ACCESSION,
        "csv_download": csv_download,
        "species_dictionary_download": dictionary_download,
    }
    (output_dir / "source-download-manifest.json").write_text(
        json.dumps(download_manifest, indent=2, sort_keys=True) + "\\n",
        encoding="utf-8",
    )
    dictionary = load_yellowtail_codes(dictionary_path)
    summary = audit_csv(csv_path, dictionary, output_dir)
    summary["source"]["csv_download"] = csv_download
    summary["source"]["species_dictionary_download"] = dictionary_download
    (output_dir / "yellowtail_2014_sefcri_audit.json").write_text(
        json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    summary = run(args.output_dir)
    print(json.dumps(summary["counts"], indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Research-only NOAA SEFCRI site crosswalk diagnostics.

Downloads the official 2014 100m boat log, accession sampling-point inventory,
journal and relevant dictionaries. Tests candidate joins against the already
audited analysis-ready SEFCRI table, but never normalizes or merges PSU IDs.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import os
import re
import tarfile
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

SOURCES = {
    "boatlog": "https://www.ncei.noaa.gov/archive/accession/0156445/3.3/data/1-data/RAW_Data/SEFCRI/SEFCRI_Boatlog_100m_2014-boatlog_sefcri2014_100m_correct.csv",
    "intermediate_boatlog": "https://www.ncei.noaa.gov/archive/accession/0156445/3.3/data/1-data/RAW_Data/SEFCRI/SEFCRI_boat_logs-boatlog_corrected.csv",
    "sampling_points": "https://www.ncei.noaa.gov/archive/accession/0156445/3.3/about/0156445_lonlat.txt",
    "journal": "https://www.ncei.noaa.gov/archive/accession/0156445/3.3/about/journal.txt",
    "strat_dictionary": "https://www.ncei.noaa.gov/archive/accession/0156445/3.3/data/1-data/Data_Documentation/CodeDictionary_Sept2018_STRAT.csv",
    "raw_sample_dictionary": "https://www.ncei.noaa.gov/archive/accession/0156445/3.3/data/1-data/Data_Documentation/RawDataDictionary_Fish-Sample.csv",
}
SOUTH_FLORIDA_BOUNDS = {"west": -83.1036, "east": -79.9938, "south": 24.4318, "north": 27.18972}
REQUIRED_BOATLOG = {"fieldid", "year", "month", "day", "siteid", "station_nr", "lat", "lon"}


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def build_session(retry_total: int | None = None, backoff_factor: float = 2) -> requests.Session:
    """Build a NOAA-friendly session with default or explicitly bounded retries."""
    retry = Retry(
        total=6 if retry_total is None else retry_total,
        connect=6 if retry_total is None else retry_total,
        read=4 if retry_total is None else retry_total,
        status=5 if retry_total is None else retry_total,
        backoff_factor=backoff_factor,
        status_forcelist=(429, 500, 502, 503, 504),
        allowed_methods=frozenset({"GET"}),
        respect_retry_after_header=False,
        raise_on_status=False,
    )
    adapter = HTTPAdapter(max_retries=retry, pool_connections=4, pool_maxsize=4)
    client = requests.Session()
    client.mount("https://", adapter)
    client.mount("http://", adapter)
    client.headers.update({
        "User-Agent": "LUPITA-research-audit/1.0 (NOAA SEFCRI source verification)"
    })
    return client


def download(url: str, path: Path, session=None, timeout=(30, 240)) -> dict:
    client = session or build_session()
    response = client.get(url, stream=True, timeout=timeout)
    response.raise_for_status()
    digest = hashlib.sha256()
    size = 0
    temporary_path = path.with_name(path.name + ".part")
    try:
        with temporary_path.open("wb") as handle:
            for chunk in response.iter_content(1024 * 1024):
                if chunk:
                    handle.write(chunk)
                    digest.update(chunk)
                    size += len(chunk)
        if not size:
            raise RuntimeError(f"Empty NOAA source download: {url}")
        os.replace(temporary_path, path)
    except Exception:
        temporary_path.unlink(missing_ok=True)
        raise
    return {"url": url, "bytes": size, "sha256": digest.hexdigest(),
            "content_type": response.headers.get("Content-Type", "")}


def recover_intermediate_boatlog_from_archive(path: Path) -> dict:
    """Recover the intermediate CSV from the versioned NOAA archive after a direct-fetch failure.

    Kept self-contained because this file is also executed directly by workflow
    steps; importing another script through the 'scripts' namespace is not
    reliable in that execution mode.
    """
    archive_url = (
        "https://www.ncei.noaa.gov/archive/archive-management-system/"
        "OAS/bin/prd/jquery/download/156445.3.3.tar.gz"
    )
    max_archive_bytes = 200 * 1024 * 1024
    archive_path = path.with_name("0156445.3.3-intermediate-fallback.tar.gz")
    archive_partial = archive_path.with_name(archive_path.name + ".part")
    archive_digest = hashlib.sha256()
    archive_size = 0
    client = build_session()
    try:
        response = client.get(archive_url, stream=True, timeout=(30, 300))
        response.raise_for_status()
        declared = response.headers.get("Content-Length")
        if declared and int(declared) > max_archive_bytes:
            raise ValueError(
                f"NOAA archive Content-Length {declared} exceeds {max_archive_bytes} byte limit"
            )
        try:
            with archive_partial.open("wb") as target:
                for chunk in response.iter_content(1024 * 1024):
                    if not chunk:
                        continue
                    archive_size += len(chunk)
                    if archive_size > max_archive_bytes:
                        raise ValueError(
                            f"NOAA archive exceeded {max_archive_bytes} byte download limit"
                        )
                    target.write(chunk)
                    archive_digest.update(chunk)
            if archive_size <= 0:
                raise RuntimeError("NOAA archive download was empty")
            os.replace(archive_partial, archive_path)
        except Exception:
            archive_partial.unlink(missing_ok=True)
            raise
        finally:
            response.close()

        expected_name = "SEFCRI_boat_logs-boatlog_corrected.csv"
        with tarfile.open(archive_path, mode="r:gz") as archive:
            matches = [
                member for member in archive.getmembers()
                if member.isfile()
                and not member.issym()
                and not member.islnk()
                and member.name.replace("\\\\", "/").endswith(
                    f"RAW_Data/SEFCRI/{expected_name}"
                )
            ]
            if len(matches) != 1:
                raise ValueError(
                    "Expected exactly one intermediate SEFCRI boatlog archive member; "
                    f"found {len(matches)}"
                )
            member = matches[0]
            if member.size <= 0 or member.size > 10 * 1024 * 1024:
                raise ValueError(
                    f"Intermediate boatlog member has unexpected size: {member.size}"
                )
            source = archive.extractfile(member)
            if source is None:
                raise RuntimeError("Could not read intermediate boatlog archive member")
            partial = path.with_name(path.name + ".part")
            digest = hashlib.sha256()
            written = 0
            try:
                with source, partial.open("wb") as target:
                    while True:
                        chunk = source.read(1024 * 1024)
                        if not chunk:
                            break
                        written += len(chunk)
                        if written > member.size or written > 10 * 1024 * 1024:
                            raise ValueError(
                                "Intermediate boatlog exceeded its declared size limit"
                            )
                        target.write(chunk)
                        digest.update(chunk)
                if written != member.size:
                    raise ValueError(
                        f"Intermediate boatlog size mismatch: {written} != {member.size}"
                    )
                os.replace(partial, path)
            except Exception:
                partial.unlink(missing_ok=True)
                raise
            return {
                "bytes": written,
                "sha256": digest.hexdigest(),
                "archive_url": archive_url,
                "archive_bytes": archive_size,
                "archive_sha256": archive_digest.hexdigest(),
                "archive_member": member.name,
                "content_type": "extracted NOAA archive member",
            }
    finally:
        client.close()
        archive_partial.unlink(missing_ok=True)
        archive_path.unlink(missing_ok=True)


def normalized_columns(headers):
    return {str(h).strip().casefold(): h for h in (headers or []) if h is not None}


def parse_psu_stem(value: str):
    """Return a candidate numeric stem for diagnostics only; never a canonical ID."""
    match = re.fullmatch(r"(\d+)[HU]", (value or "").strip(), flags=re.IGNORECASE)
    return match.group(1) if match else None


def parse_sampling_points(path: Path) -> dict:
    points = []
    invalid = []
    with path.open("r", encoding="utf-8-sig", errors="replace") as handle:
        for line_number, line in enumerate(handle, start=1):
            raw = line.strip()
            if not raw:
                continue
            parts = re.split(r"[\s,]+", raw)
            if len(parts) != 2:
                invalid.append(line_number)
                continue
            try:
                lon, lat = float(parts[0]), float(parts[1])
            except ValueError:
                invalid.append(line_number)
                continue
            if not (math.isfinite(lon) and math.isfinite(lat)):
                invalid.append(line_number)
                continue
            points.append((lon, lat))
    unique = set(points)
    south_fl = [
        (lon, lat) for lon, lat in points
        if SOUTH_FLORIDA_BOUNDS["west"] <= lon <= SOUTH_FLORIDA_BOUNDS["east"]
        and SOUTH_FLORIDA_BOUNDS["south"] <= lat <= SOUTH_FLORIDA_BOUNDS["north"]
    ]
    return {
        "nonblank_lines_parsed": len(points),
        "unique_coordinate_pairs": len(unique),
        "duplicate_coordinate_rows": len(points) - len(unique),
        "invalid_or_noncoordinate_lines": invalid[:100],
        "invalid_or_noncoordinate_line_count": len(invalid),
        "south_florida_bounds_matches": len(south_fl),
        "coordinate_order": "longitude, latitude (per NOAA InPort description)",
        "note": "This file is an accession sampling-point inventory. No PSU/site ID is supplied in its documented line format; point order is not treated as an identifier crosswalk.",
    }


def read_dict_rows(path: Path):
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        return reader.fieldnames or [], list(reader)


def load_boatlog(path: Path):
    headers, rows = read_dict_rows(path)
    columns = normalized_columns(headers)
    missing = REQUIRED_BOATLOG - set(columns)
    if missing:
        raise ValueError(f"NOAA boatlog schema missing fields {sorted(missing)}; headers={headers!r}")
    normalized = []
    for row_number, row in enumerate(rows, start=2):
        item = {name: (row.get(columns[name]) or "").strip() for name in columns}
        try:
            site_number = float(item["siteid"])
            if not site_number.is_integer() or site_number < 0:
                raise ValueError("siteid must be a nonnegative integer")
            # NOAA defines siteid as a four-digit identifier; retain leading zeros.
            site = str(int(site_number)).zfill(4)
            station_number = float(item["station_nr"])
            if not station_number.is_integer() or station_number < 0:
                raise ValueError("STATION_NR must be a nonnegative integer")
            station = str(int(station_number))
            year, month, day = int(float(item["year"])), int(float(item["month"])), int(float(item["day"]))
            sample_date = date(year, month, day).isoformat()
            lat, lon = float(item["lat"]), float(item["lon"])
        except (ValueError, TypeError) as exc:
            raise ValueError(f"Invalid boatlog identity/coordinate at row {row_number}: {exc}") from exc
        normalized.append({
            "fieldid": item["fieldid"], "siteid": site, "station_nr": station,
            "sample_date": sample_date, "lat": lat, "lon": lon,
            "replicate_cd": item.get("replicate_cd", ""),
        })
    return headers, normalized


def load_target_samples(path: Path):
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        # normalized_columns() case-folds header names, so required keys must be lowercase too.
        required = {"primary_sample_unit", "year", "month", "day", "station_nr", "lat_degrees", "lon_degrees"}
        columns = normalized_columns(reader.fieldnames)
        missing = required - set(columns)
        if missing:
            raise ValueError(f"Yellowtail SSU status file missing fields {sorted(missing)}")
        output = []
        for row in reader:
            get = lambda name: (row.get(columns[name]) or "").strip()
            sample_date = date(int(get("year")), int(get("month")), int(get("day"))).isoformat()
            output.append({
                "psu": get("primary_sample_unit"),
                "psu_stem_candidate": parse_psu_stem(get("primary_sample_unit")),
                "station_nr": str(int(float(get("station_nr")))),
                "sample_date": sample_date,
                "lat": float(get("lat_degrees")), "lon": float(get("lon_degrees")),
            })
    return output


def candidate_crosswalk(targets, boatlog):
    # Candidate only: NOAA defines siteid as a 4-digit grid ID and PSU as a
    # separate analysis-ready field. Equality of numeric stems is tested, not assumed.
    boat_by_key = defaultdict(list)
    for row in boatlog:
        boat_by_key[(row["siteid"], row["station_nr"], row["sample_date"])].append(row)

    matched = []
    unmatched = []
    candidate_counts = Counter()
    nearest_coordinate_deltas = []
    all_candidate_coordinate_deltas = []
    replicate_codes = Counter()

    for target in targets:
        stem = target["psu_stem_candidate"]
        key = (stem, target["station_nr"], target["sample_date"]) if stem else None
        candidates = boat_by_key.get(key, []) if key else []
        candidate_counts[len(candidates)] += 1
        if not candidates:
            unmatched.append(target["psu"])
            continue

        matched.append(target["psu"])
        deltas = [
            math.hypot(target["lat"] - item["lat"], target["lon"] - item["lon"])
            for item in candidates
        ]
        nearest_coordinate_deltas.append(min(deltas))
        all_candidate_coordinate_deltas.extend(deltas)
        replicate_codes.update(item.get("replicate_cd", "") or "(blank)" for item in candidates)

    # Descriptive only: paired H/U suffixes are not assigned a biological or
    # operational meaning by this pattern check.
    suffix_groups = defaultdict(lambda: defaultdict(list))
    for target in targets:
        match = re.fullmatch(r"(\d+)([HU])", (target["psu"] or "").strip(), flags=re.IGNORECASE)
        if match:
            suffix_groups[match.group(1)][match.group(2).upper()].append(target)

    paired_groups = [
        (stem, variants["H"], variants["U"])
        for stem, variants in suffix_groups.items()
        if variants.get("H") and variants.get("U")
    ]
    target_keys = {
        (target["psu_stem_candidate"], target["station_nr"], target["sample_date"])
        for target in targets if target["psu_stem_candidate"]
    }
    boatlog_keys = set(boat_by_key)
    boatlog_siteids = {row["siteid"] for row in boatlog}
    target_stems = {target["psu_stem_candidate"] for target in targets if target["psu_stem_candidate"]}
    unmatched_boatlog_keys = sorted(boatlog_keys - target_keys)
    boatlog_siteids_without_target_stem = sorted(boatlog_siteids - target_stems)
    same_date_pairs = 0
    distinct_station_pairs = 0
    station_pair_patterns = Counter()
    one_record_each_pairs = 0
    for _, h_rows, u_rows in paired_groups:
        if len(h_rows) == 1 and len(u_rows) == 1:
            one_record_each_pairs += 1
            h_row, u_row = h_rows[0], u_rows[0]
            if h_row["sample_date"] == u_row["sample_date"]:
                same_date_pairs += 1
            if h_row["station_nr"] != u_row["station_nr"]:
                distinct_station_pairs += 1
            station_pair_patterns[f"H={h_row['station_nr']},U={u_row['station_nr']}"] += 1

    exact_coordinate_rows = sum(delta == 0 for delta in all_candidate_coordinate_deltas)
    return {
        "candidate_join_rule": "numeric stem of PRIMARY_SAMPLE_UNIT equals boatlog siteid, plus exact STATION_NR and calendar date",
        "target_ssu_rows": len(targets),
        "target_rows_with_H_or_U_numeric_stem": sum(1 for x in targets if x["psu_stem_candidate"]),
        "target_rows_matching_candidate_boatlog_key": len(matched),
        "target_rows_not_matching_candidate_boatlog_key": len(unmatched),
        "distinct_matched_literal_psus": len(set(matched)),
        "distinct_unmatched_literal_psus": len(set(unmatched)),
        "candidate_key_cardinality_by_target_rows": {
            str(count): number_of_targets for count, number_of_targets in sorted(candidate_counts.items())
        },
        "candidate_boatlog_rows_examined": len(all_candidate_coordinate_deltas),
        "candidate_replicate_code_counts": dict(sorted(replicate_codes.items())),
        "target_rows_with_all_candidate_coordinates_exact": sum(
            1 for target in targets
            if (target["psu_stem_candidate"], target["station_nr"], target["sample_date"]) in boat_by_key
            and all(
                target["lat"] == item["lat"] and target["lon"] == item["lon"]
                for item in boat_by_key[(target["psu_stem_candidate"], target["station_nr"], target["sample_date"])]
            )
        ),
        "candidate_coordinate_delta_degrees": {
            "min": min(all_candidate_coordinate_deltas) if all_candidate_coordinate_deltas else None,
            "median": sorted(all_candidate_coordinate_deltas)[len(all_candidate_coordinate_deltas)//2] if all_candidate_coordinate_deltas else None,
            "max": max(all_candidate_coordinate_deltas) if all_candidate_coordinate_deltas else None,
            "exact_match_candidate_rows": exact_coordinate_rows,
            "candidate_rows": len(all_candidate_coordinate_deltas),
        },
        "nearest_candidate_coordinate_delta_degrees": {
            "min": min(nearest_coordinate_deltas) if nearest_coordinate_deltas else None,
            "median": sorted(nearest_coordinate_deltas)[len(nearest_coordinate_deltas)//2] if nearest_coordinate_deltas else None,
            "max": max(nearest_coordinate_deltas) if nearest_coordinate_deltas else None,
        },
        "psu_suffix_pattern": {
            "distinct_numeric_stems": len(suffix_groups),
            "stems_with_both_H_and_U": len(paired_groups),
            "paired_stems_with_one_record_each": one_record_each_pairs,
            "paired_stems_with_same_sample_date": same_date_pairs,
            "paired_stems_with_distinct_station_numbers": distinct_station_pairs,
            "station_number_pair_patterns": dict(sorted(station_pair_patterns.items())),
            "interpretation": "Descriptive identifier pattern only; H/U suffix semantics are not established.",
        },
        "boatlog_keys_without_target_ssu": {
            "count": len(unmatched_boatlog_keys),
            "examples": [
                {"siteid": key[0], "station_nr": key[1], "sample_date": key[2]}
                for key in unmatched_boatlog_keys[:30]
            ],
        },
        "boatlog_siteids_without_target_stem": {
            "count": len(boatlog_siteids_without_target_stem),
            "siteids": boatlog_siteids_without_target_stem,
        },
        "unmatched_psu_examples": sorted(set(unmatched))[:30],
        "interpretation": "Exploratory key test only. Matches do not define H/U suffix semantics or prove PSU equivalence. Candidate multiplicity, all replicate coordinates, identifier definitions and source-version scope must be reviewed before accepting any crosswalk.",
    }


def boatlog_identity_diagnostics(boatlog):
    """Describe actual fieldid composition without treating metadata length as authoritative."""
    lengths = Counter(len(row["fieldid"]) for row in boatlog)
    valid_components = sum(
        row["fieldid"] == f'{row["siteid"]}{row["station_nr"]}{row.get("replicate_cd", "")}'
        for row in boatlog
    )
    return {
        "fieldid_length_distribution": {str(length): count for length, count in sorted(lengths.items())},
        "fieldid_rows_matching_site_station_replicate_components": valid_components,
        "fieldid_rows_checked": len(boatlog),
        "replicate_code_counts": dict(sorted(Counter(
            row.get("replicate_cd", "") or "(blank)" for row in boatlog
        ).items())),
        "note": "Compare observed fieldid structure with NOAA's InPort description; this diagnostic does not redefine the source field.",
    }

def compare_boatlog_versions(intermediate_path: Path, final_path: Path) -> dict:
    """Compare intermediate/final NOAA boatlogs without inventing identifier mappings."""
    intermediate_headers, intermediate_rows = read_dict_rows(intermediate_path)
    final_headers, final_rows = read_dict_rows(final_path)
    intermediate_columns = normalized_columns(intermediate_headers)
    final_columns = normalized_columns(final_headers)
    common_columns = sorted(set(intermediate_columns) & set(final_columns))
    has_fieldid = "fieldid" in intermediate_columns and "fieldid" in final_columns

    def value(row, columns, name):
        source_name = columns.get(name)
        return (row.get(source_name) or "").strip() if source_name else ""

    def id_counts(rows, columns):
        if "fieldid" not in columns:
            return Counter()
        return Counter(value(row, columns, "fieldid") for row in rows)

    intermediate_ids = id_counts(intermediate_rows, intermediate_columns)
    final_ids = id_counts(final_rows, final_columns)
    shared_ids = set(intermediate_ids) & set(final_ids)
    intermediate_only = sorted(set(intermediate_ids) - set(final_ids))
    final_only = sorted(set(final_ids) - set(intermediate_ids))
    field_differences = Counter()
    changed_fieldid_count = 0
    examples = []
    if has_fieldid:
        intermediate_by_id = defaultdict(list)
        final_by_id = defaultdict(list)
        for row in intermediate_rows:
            intermediate_by_id[value(row, intermediate_columns, "fieldid")].append(row)
        for row in final_rows:
            final_by_id[value(row, final_columns, "fieldid")].append(row)
        for field_id in sorted(shared_ids):
            left_rows, right_rows = intermediate_by_id[field_id], final_by_id[field_id]
            if len(left_rows) != 1 or len(right_rows) != 1:
                continue
            left, right = left_rows[0], right_rows[0]
            changed = [
                name for name in common_columns
                if value(left, intermediate_columns, name) != value(right, final_columns, name)
            ]
            if changed:
                changed_fieldid_count += 1
                for name in changed:
                    field_differences[name] += 1
                if len(examples) < 25:
                    examples.append({"fieldid": field_id, "changed_common_fields": changed})

    return {
        "comparison_method": (
            "Exact fieldid comparison, then exact trimmed-value comparison for common "
            "columns on unique shared fieldids. No IDs or records are reconstructed."
            if has_fieldid
            else "Schema and row inventory only; fieldid is not present in both versions."
        ),
        "intermediate": {
            "rows": len(intermediate_rows),
            "columns": intermediate_headers,
            "fieldid_present": "fieldid" in intermediate_columns,
            "duplicate_fieldid_values": sum(count > 1 for count in intermediate_ids.values()),
        },
        "final": {
            "rows": len(final_rows),
            "columns": final_headers,
            "fieldid_present": "fieldid" in final_columns,
            "duplicate_fieldid_values": sum(count > 1 for count in final_ids.values()),
        },
        "common_columns": common_columns,
        "fieldid_comparison": {
            "performed": has_fieldid,
            "shared_distinct_fieldids": len(shared_ids) if has_fieldid else None,
            "intermediate_only_distinct_fieldids": len(intermediate_only) if has_fieldid else None,
            "final_only_distinct_fieldids": len(final_only) if has_fieldid else None,
            "intermediate_only_examples": intermediate_only[:30],
            "final_only_examples": final_only[:30],
            "shared_unique_fieldids_with_any_common_field_difference": changed_fieldid_count,
            "changed_common_field_counts": dict(sorted(field_differences.items())),
            "changed_field_examples": examples,
            "note": "A shared fieldid is a comparison key only; it is not proof that either file is authoritative for the analysis-ready table.",
        },
        "interpretation": (
            "Source-version comparison only. No source version is designated authoritative, "
            "and no candidate crosswalk or production data is changed."
        ),
    }



def build_boatlog_source_diagnostics(source_dir: Path, acquisition: dict) -> dict:
    """Build source-only diagnostics without requiring the analysis-ready fish CSV."""
    boat_path = source_dir / "boatlog.csv"
    intermediate_path = source_dir / "intermediate_boatlog.csv"
    report = {
        "purpose": "Research-only NOAA boatlog source acquisition and version comparison; no fish observations or PSU/site crosswalk.",
        "source_acquisition": acquisition,
        "boatlog": None,
        "intermediate_vs_final_boatlog": None,
        "sampling_points": None,
        "guardrails": {
            "analysis_ready_species_csv_required": False,
            "candidate_crosswalk_performed": False,
            "H_U_suffix_semantics_established": False,
            "PSU_identifiers_normalized_or_merged": False,
            "production_eligible": False,
            "data_branch_export": False,
        },
    }
    if boat_path.is_file():
        headers, rows = load_boatlog(boat_path)
        report["boatlog"] = {
            "rows": len(rows),
            "columns": headers,
            "distinct_siteid": len({row["siteid"] for row in rows}),
            "distinct_station_site_date_keys": len({
                (row["siteid"], row["station_nr"], row["sample_date"]) for row in rows
            }),
            "distinct_fieldid": len({row["fieldid"] for row in rows}),
            "duplicate_fieldid_rows": len(rows) - len({row["fieldid"] for row in rows}),
            "identity_diagnostics": boatlog_identity_diagnostics(rows),
            "date_min": min((row["sample_date"] for row in rows), default=None),
            "date_max": max((row["sample_date"] for row in rows), default=None),
            "sha256": sha256_file(boat_path),
        }
    if boat_path.is_file() and intermediate_path.is_file():
        report["intermediate_vs_final_boatlog"] = compare_boatlog_versions(
            intermediate_path, boat_path
        )
        report["intermediate_vs_final_boatlog"]["source_sha256"] = {
            "intermediate": sha256_file(intermediate_path),
            "final": sha256_file(boat_path),
        }
    points_path = source_dir / "sampling_points.txt"
    if points_path.is_file():
        report["sampling_points"] = {
            **parse_sampling_points(points_path),
            "sha256": sha256_file(points_path),
        }
    return report


def _write_boatlog_acquisition_report(output_dir: Path, source_dir: Path, acquisition: dict) -> dict:
    report = build_boatlog_source_diagnostics(source_dir, acquisition)
    report["source_hashes"] = {
        key: value.get("sha256")
        for key, value in acquisition.items() if value.get("sha256")
    }
    report["acquisition_complete"] = all(
        value.get("status") in {"downloaded", "reused_existing_file", "recovered_from_archive"}
        for value in acquisition.values()
    )
    report["acquisition_progress"] = {
        "sources_total": len(SOURCES),
        "sources_finished": sum(
            value.get("status") in {"downloaded", "reused_existing_file", "recovered_from_archive", "failed"}
            for value in acquisition.values()
        ),
        "sources_succeeded": sum(
            value.get("status") in {"downloaded", "reused_existing_file", "recovered_from_archive"}
            for value in acquisition.values()
        ),
    }
    destination = output_dir / "boatlog_source_acquisition.json"
    temporary = destination.with_name(destination.name + ".tmp")
    temporary.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    os.replace(temporary, destination)
    return report


def acquire_boatlog_sources(output_dir: Path, session=None) -> dict:
    """Acquire crosswalk sources independently and checkpoint after every source."""
    source_dir = output_dir / "source"
    source_dir.mkdir(parents=True, exist_ok=True)
    client = session or build_session(retry_total=1, backoff_factor=0.5)
    acquisition = {
        key: {"url": url, "status": "pending"}
        for key, url in SOURCES.items()
    }
    report = _write_boatlog_acquisition_report(output_dir, source_dir, acquisition)
    for key, url in SOURCES.items():
        suffix = ".txt" if key in {"sampling_points", "journal"} else ".csv"
        path = source_dir / f"{key}{suffix}"
        try:
            if path.is_file() and path.stat().st_size:
                acquisition[key] = {
                    "url": url, "status": "reused_existing_file",
                    "bytes": path.stat().st_size, "sha256": sha256_file(path),
                }
            else:
                result = download(url, path, session=client, timeout=(20, 90))
                acquisition[key] = {"status": "downloaded", **result}
        except Exception as exc:
            if key == "intermediate_boatlog":
                try:
                    recovered = recover_intermediate_boatlog_from_archive(path)
                    acquisition[key] = {
                        "url": url, "status": "recovered_from_archive",
                        "direct_download_error_type": type(exc).__name__,
                        "direct_download_error": str(exc)[:1000],
                        **recovered,
                    }
                except Exception as fallback_exc:
                    acquisition[key] = {
                        "url": url, "status": "failed",
                        "error_type": type(exc).__name__, "error": str(exc)[:1000],
                        "archive_fallback_error_type": type(fallback_exc).__name__,
                        "archive_fallback_error": str(fallback_exc)[:1000],
                    }
            else:
                acquisition[key] = {
                    "url": url, "status": "failed",
                    "error_type": type(exc).__name__, "error": str(exc)[:1000],
                }
        report = _write_boatlog_acquisition_report(output_dir, source_dir, acquisition)
    return report

def audit(audit_dir: Path, output_dir: Path, session=None) -> dict:
    source_dir = output_dir / "source"
    source_dir.mkdir(parents=True, exist_ok=True)
    downloads = {}
    client = session or build_session()
    for key, url in SOURCES.items():
        suffix = ".txt" if key in {"sampling_points", "journal"} else ".csv"
        path = source_dir / f"{key}{suffix}"
        if path.is_file() and path.stat().st_size:
            downloads[key] = {
                "url": url, "bytes": path.stat().st_size,
                "sha256": sha256_file(path), "status": "reused_existing_file",
            }
        else:
            try:
                downloads[key] = {"status": "downloaded", **download(url, path, session=client)}
            except Exception as exc:
                downloads[key] = {
                    "url": url, "status": "failed",
                    "error_type": type(exc).__name__, "error": str(exc)[:1000],
                }

    required_sources = {
        "boatlog", "sampling_points", "journal",
        "strat_dictionary", "raw_sample_dictionary",
    }
    missing_required = sorted(
        key for key in required_sources
        if downloads.get(key, {}).get("status") == "failed"
        or not (source_dir / (f"{key}.txt" if key in {"sampling_points", "journal"} else f"{key}.csv")).is_file()
    )
    if missing_required:
        raise RuntimeError(
            "Required NOAA crosswalk sources are unavailable: "
            + ", ".join(missing_required)
        )

    boat_headers, boatlog = load_boatlog(source_dir / "boatlog.csv")
    intermediate_path = source_dir / "intermediate_boatlog.csv"
    boatlog_version_comparison = (
        compare_boatlog_versions(intermediate_path, source_dir / "boatlog.csv")
        if intermediate_path.is_file() and intermediate_path.stat().st_size
        else None
    )
    targets = load_target_samples(audit_dir / "yellowtail_2014_sefcri_sample_status.csv")
    point_inventory = parse_sampling_points(source_dir / "sampling_points.txt")
    _, strat_rows = read_dict_rows(source_dir / "strat_dictionary.csv")
    _, sample_dict_rows = read_dict_rows(source_dir / "raw_sample_dictionary.csv")
    journal_text = (source_dir / "journal.txt").read_text(encoding="utf-8-sig", errors="replace")
    report = {
        "purpose": "Research-only source inventory and candidate PSU/site crosswalk diagnostics",
        "source_downloads": downloads,
        "source_hashes": {
            "analysis_ready_csv": sha256_file(audit_dir / "source" / "sefcri2014_dat2.csv"),
            "boatlog_csv": sha256_file(source_dir / "boatlog.csv"),
            **({
                "intermediate_boatlog_csv": sha256_file(intermediate_path)
            } if intermediate_path.is_file() and intermediate_path.stat().st_size else {}),
            "sampling_points": sha256_file(source_dir / "sampling_points.txt"),
        },
        "boatlog": {
            "rows": len(boatlog),
            "columns": boat_headers,
            "distinct_siteid": len({r["siteid"] for r in boatlog}),
            "distinct_station_site_date_keys": len({(r["siteid"], r["station_nr"], r["sample_date"]) for r in boatlog}),
            "distinct_fieldid": len({r["fieldid"] for r in boatlog}),
            "duplicate_fieldid_rows": len(boatlog) - len({r["fieldid"] for r in boatlog}),
            "identity_diagnostics": boatlog_identity_diagnostics(boatlog),
            "date_min": min((r["sample_date"] for r in boatlog), default=None),
            "date_max": max((r["sample_date"] for r in boatlog), default=None),
        },
        "intermediate_vs_final_boatlog": boatlog_version_comparison,
        "sampling_points": point_inventory,
        "dictionaries": {
            "strat_rows": len(strat_rows),
            "strat_columns": list(strat_rows[0].keys()) if strat_rows else [],
            "raw_sample_dictionary_rows": len(sample_dict_rows),
            "raw_sample_dictionary_columns": list(sample_dict_rows[0].keys()) if sample_dict_rows else [],
        },
        "journal": {
            "bytes": len(journal_text.encode("utf-8")),
            "contains_terms": {
                term: term.casefold() in journal_text.casefold()
                for term in ["SEFCRI", "boatlog", "sampling", "site", "revision", "2014"]
            },
        },
        "candidate_crosswalk": candidate_crosswalk(targets, boatlog),
        "guardrails": {
            "H_U_suffix_semantics_established": False,
            "PSU_identifiers_normalized_or_merged": False,
            "zero_only_ssus_validated_as_absence": False,
            "production_eligible": False,
            "data_branch_export": False,
        },
    }
    (output_dir / "sefcri_yellowtail_site_crosswalk_diagnostics.json").write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--audit-dir", type=Path,
                        help="Directory produced by audit_sefcri_yellowtail_2014.py")
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--boatlog-only", action="store_true",
                        help="Acquire and compare NOAA crosswalk sources without the species CSV")
    args = parser.parse_args()
    if args.boatlog_only:
        result = acquire_boatlog_sources(args.output_dir)
        print(json.dumps({
            "acquisition_complete": result["acquisition_complete"],
            "source_acquisition": result["source_acquisition"],
            "boatlog": result["boatlog"],
            "intermediate_vs_final_boatlog": result["intermediate_vs_final_boatlog"],
            "guardrails": result["guardrails"],
        }, indent=2))
        return
    if args.audit_dir is None:
        parser.error("--audit-dir is required unless --boatlog-only is used")
    result = audit(args.audit_dir, args.output_dir)
    print(json.dumps({
        "boatlog_rows": result["boatlog"]["rows"],
        "boatlog_distinct_siteid": result["boatlog"]["distinct_siteid"],
        "sampling_points": result["sampling_points"]["nonblank_lines_parsed"],
        "candidate_crosswalk": result["candidate_crosswalk"],
        "guardrails": result["guardrails"],
    }, indent=2))


if __name__ == "__main__":
    main()

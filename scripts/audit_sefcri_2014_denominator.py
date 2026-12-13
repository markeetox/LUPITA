#!/usr/bin/env python3
"""Research-only reconciliation of 2014 SEFCRI site and SSU denominators."""
from __future__ import annotations
import argparse, csv, json, re
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

def read_csv(path):
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        columns = {str(x).strip().casefold(): x for x in (reader.fieldnames or [])}
        return columns, list(reader)

def sample_date(row, columns):
    return date(int(row[columns["year"]]), int(row[columns["month"]]), int(row[columns["day"]])).isoformat()

def station_number(value):
    number = float(str(value).strip())
    if not number.is_integer() or number < 0:
        raise ValueError(f"Invalid station number: {value!r}")
    return str(int(number))

def load_analysis_ready(path):
    columns, rows = read_csv(path)
    required = {"region", "primary_sample_unit", "year", "month", "day", "station_nr"}
    if required - set(columns):
        raise ValueError(f"Analysis-ready CSV missing columns: {sorted(required - set(columns))}")
    literal_psus, keys, key_psus = set(), set(), defaultdict(set)
    for line, row in enumerate(rows, 2):
        if (row[columns["region"]] or "").strip().upper() != "SEFCRI":
            continue
        psu = (row[columns["primary_sample_unit"]] or "").strip()
        match = re.fullmatch(r"(\d{4})([HU])", psu)
        if not match:
            raise ValueError(f"Unexpected literal PRIMARY_SAMPLE_UNIT at row {line}: {psu!r}")
        stem = match.group(1)
        key = (stem, station_number(row[columns["station_nr"]]), sample_date(row, columns))
        literal_psus.add(psu); keys.add(key); key_psus[key].add(psu)
    collisions = [
        {"candidate_siteid": key[0], "station_nr": key[1], "sample_date": key[2], "literal_psus": sorted(values)}
        for key, values in key_psus.items() if len(values) > 1
    ]
    return literal_psus, keys, collisions

def load_boatlog(path):
    columns, rows = read_csv(path)
    required = {"siteid", "year", "month", "day", "station_nr", "replicate_cd"}
    if required - set(columns):
        raise ValueError(f"Boatlog CSV missing columns: {sorted(required - set(columns))}")
    keys_by_site, replicate_counts = defaultdict(set), Counter()
    for line, row in enumerate(rows, 2):
        number = float((row[columns["siteid"]] or "").strip())
        if not number.is_integer() or number < 0 or number > 9999:
            raise ValueError(f"Invalid four-digit siteid at row {line}")
        site = str(int(number)).zfill(4)
        key = (site, station_number(row[columns["station_nr"]]), sample_date(row, columns))
        keys_by_site[site].add(key); replicate_counts[key] += 1
    return keys_by_site, replicate_counts

def audit_denominators(analysis_ready_path: Path, boatlog_path: Path):
    literal_psus, target_keys, collisions = load_analysis_ready(analysis_ready_path)
    boat_sites, replicate_counts = load_boatlog(boatlog_path)
    target_by_site = defaultdict(set)
    for key in target_keys: target_by_site[key[0]].add(key)
    boat_keys = set().union(*boat_sites.values()) if boat_sites else set()
    target_stems, boat_siteids = set(target_by_site), set(boat_sites)
    matched, unmatched_boat = target_keys & boat_keys, boat_keys - target_keys
    site_rows = []
    for site in sorted(target_stems | boat_siteids):
        target, boat = target_by_site.get(site, set()), boat_sites.get(site, set())
        missing_target, missing_boat = boat - target, target - boat
        psus = sorted(psu for psu in literal_psus if psu[:4] == site)
        if not target: status = "boatlog_site_without_analysis_ready_stem"
        elif missing_target: status = "boatlog_station_key_without_analysis_ready_match"
        elif missing_boat: status = "analysis_ready_key_without_boatlog_match"
        else: status = "all_analysis_ready_keys_have_boatlog_candidate"
        site_rows.append({
            "candidate_siteid": site, "literal_primary_sample_units": ";".join(psus),
            "analysis_ready_station_count": len({key[1] for key in target}),
            "analysis_ready_ssu_key_count": len(target),
            "boatlog_station_count": len({key[1] for key in boat}),
            "boatlog_site_station_date_key_count": len(boat),
            "matched_candidate_key_count": len(target & boat),
            "boatlog_keys_without_analysis_ready_match": len(missing_target),
            "analysis_ready_keys_without_boatlog_match": len(missing_boat),
            "boatlog_stations_without_analysis_ready_match": ";".join(sorted({x[1] for x in missing_target})),
            "analysis_ready_stations_without_boatlog_match": ";".join(sorted({x[1] for x in missing_boat})),
            "status": status,
        })
    target_station_counts = Counter(len({key[1] for key in values}) for values in target_by_site.values())
    boat_station_counts = Counter(len({key[1] for key in values}) for values in boat_sites.values())
    single_station = [row for row in site_rows if row["analysis_ready_station_count"] == 1]
    no_target = [row for row in site_rows if row["analysis_ready_ssu_key_count"] == 0]
    summary = {
        "scope": "2014 SEFCRI analysis-ready CSV versus final corrected 100 m boatlog",
        "method": "Four-digit numeric stem of literal PRIMARY_SAMPLE_UNIT is compared provisionally to boatlog siteid, with exact station and date. Literal H/U identifiers are retained; no authoritative PSU equivalence is asserted.",
        "analysis_ready": {
            "literal_primary_sample_unit_count": len(literal_psus), "numeric_stem_candidate_count": len(target_stems),
            "distinct_psu_station_date_keys": len(target_keys), "sites_with_two_stations": target_station_counts.get(2, 0),
            "sites_with_one_station": target_station_counts.get(1, 0),
            "other_station_count_distribution": {str(k): v for k, v in sorted(target_station_counts.items()) if k not in (1, 2)},
            "candidate_key_collisions_across_literal_psus": collisions,
        },
        "final_corrected_boatlog": {
            "distinct_siteid_count": len(boat_siteids), "distinct_site_station_date_keys": len(boat_keys),
            "sites_with_two_stations": boat_station_counts.get(2, 0), "sites_with_one_station": boat_station_counts.get(1, 0),
            "other_station_count_distribution": {str(k): v for k, v in sorted(boat_station_counts.items()) if k not in (1, 2)},
        },
        "candidate_join": {
            "matched_analysis_ready_keys": len(matched), "unmatched_analysis_ready_keys": len(target_keys - boat_keys),
            "boatlog_keys_without_analysis_ready_match": len(unmatched_boat),
            "boatlog_siteids_without_analysis_ready_stem": sorted(boat_siteids - target_stems),
            "analysis_ready_stems_without_boatlog_siteid": sorted(target_stems - boat_siteids),
            "unmatched_boatlog_keys": [
                {"siteid": site, "station_nr": station, "sample_date": day, "replicate_rows": replicate_counts[(site, station, day)]}
                for site, station, day in sorted(unmatched_boat)
            ],
        },
        "single_station_analysis_ready_sites": [
            {"siteid_candidate": row["candidate_siteid"], "literal_primary_sample_units": row["literal_primary_sample_units"],
             "analysis_ready_station_count": row["analysis_ready_station_count"], "boatlog_station_count": row["boatlog_station_count"],
             "boatlog_stations_without_analysis_ready_match": row["boatlog_stations_without_analysis_ready_match"], "status": row["status"]}
            for row in single_station
        ],
        "boatlog_sites_without_analysis_ready_stem": [
            {"siteid": row["candidate_siteid"], "boatlog_station_count": row["boatlog_station_count"],
             "boatlog_site_station_date_key_count": row["boatlog_site_station_date_key_count"]}
            for row in no_target
        ],
        "interpretation_limits": {
            "308_vs_320_published_count_difference_resolved": False,
            "three_boatlog_sites_without_analysis_ready_stems_explained": False,
            "single_station_analysis_ready_sites_explained": False,
            "H_U_suffix_semantics_established": False, "candidate_stem_join_is_authoritative": False,
            "zero_only_ssus_validated_as_absence": False, "production_eligible": False, "data_branch_export": False,
        },
    }
    return summary, site_rows

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--analysis-ready", required=True, type=Path)
    parser.add_argument("--boatlog", required=True, type=Path)
    parser.add_argument("--output-dir", required=True, type=Path)
    args = parser.parse_args(); args.output_dir.mkdir(parents=True, exist_ok=True)
    summary, rows = audit_denominators(args.analysis_ready, args.boatlog)
    (args.output_dir / "sefcri_2014_denominator_reconciliation.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    with (args.output_dir / "sefcri_2014_site_denominator_reconciliation.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]) if rows else [])
        writer.writeheader(); writer.writerows(rows)
    print(json.dumps(summary, indent=2))

if __name__ == "__main__": main()

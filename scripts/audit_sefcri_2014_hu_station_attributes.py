#!/usr/bin/env python3
"""Research-only comparison of station attributes for paired 2014 SEFCRI H/U PSUs."""
from __future__ import annotations

import argparse
import csv
import json
from collections import Counter, defaultdict
from pathlib import Path

AR_FIELDS = [
    "YEAR", "MONTH", "DAY", "STATION_NR", "LAT_DEGREES", "LON_DEGREES",
    "DEPTH", "UNDERWATER_VISIBILITY", "MAPGRID_NR", "HABITAT_CD",
    "RUGOSITY_CD", "SUBREGION_NR", "STRAT", "REGION",
]
COMPARE_FIELDS = [
    "STATION_NR", "LAT_DEGREES", "LON_DEGREES", "DEPTH",
    "UNDERWATER_VISIBILITY", "MAPGRID_NR", "HABITAT_CD", "RUGOSITY_CD",
    "SUBREGION_NR", "STRAT",
]
BOAT_FIELDS = [
    "lat", "lon", "MAPGRID_NR", "MAP_HABITAT_CD", "MAP_DEPTH",
    "SUBREGION_NR", "RUGOSITY_CD", "groundtruth",
]


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))


def sample_date(row: dict[str, str]) -> str:
    return f"{int(row['YEAR']):04d}-{int(row['MONTH']):02d}-{int(row['DAY']):02d}"


def unique_values(rows: list[dict[str, str]], field: str) -> list[str]:
    return sorted({(r.get(field) or "").strip() for r in rows if (r.get(field) or "").strip()})


def median(values: list[float]) -> float | None:
    if not values:
        return None
    values = sorted(values)
    n = len(values)
    return values[n // 2] if n % 2 else (values[n // 2 - 1] + values[n // 2]) / 2


def numeric_summary(values: list[float]) -> dict:
    return {
        "n": len(values),
        "min": min(values) if values else None,
        "median": median(values),
        "max": max(values) if values else None,
        "mean": sum(values) / len(values) if values else None,
    }

def optional_float(value: str) -> float | None:
    if value is None or not value.strip():
        return None
    try:
        return float(value)
    except ValueError:
        return None


def build_diagnostic(analysis_ready_csv: Path, boatlog_csv: Path) -> tuple[list[dict], dict]:
    ar_rows, boat_rows = read_csv(analysis_ready_csv), read_csv(boatlog_csv)
    required_ar = {"PRIMARY_SAMPLE_UNIT", *AR_FIELDS}
    required_boat = {
        "siteid", "STATION_NR", "YEAR", "MONTH", "DAY", "REPLICATE_CD",
        "LOG_COMMENTS", *BOAT_FIELDS,
    }
    if not ar_rows or not required_ar.issubset(ar_rows[0]):
        raise ValueError(f"analysis-ready CSV missing fields: {sorted(required_ar - set(ar_rows[0] if ar_rows else []))}")
    if not boat_rows or not required_boat.issubset(boat_rows[0]):
        raise ValueError(f"boatlog CSV missing fields: {sorted(required_boat - set(boat_rows[0] if boat_rows else []))}")

    # Repeated species rows collapse only when all station-level attributes agree.
    station_groups: dict[tuple[str, str, str], list[dict[str, str]]] = defaultdict(list)
    for row in ar_rows:
        psu = (row.get("PRIMARY_SAMPLE_UNIT") or "").strip()
        if len(psu) == 5 and psu[:4].isdigit() and psu[-1] in {"H", "U"}:
            station_groups[(psu, sample_date(row), str(row["STATION_NR"]).strip())].append(row)

    stations, issues = {}, []
    for key, rows in station_groups.items():
        signatures = {tuple((r.get(f) or "").strip() for f in AR_FIELDS) for r in rows}
        if len(signatures) != 1:
            issues.append({"psu": key[0], "date": key[1], "station": key[2], "issue": "conflicting station-level attributes across species rows"})
            continue
        stations[key] = rows[0]

    paired: dict[str, dict[str, list[tuple[tuple[str, str, str], dict]]]] = defaultdict(lambda: defaultdict(list))
    for key, row in stations.items():
        paired[key[0][:4]][key[0][-1]].append((key, row))

    boat_index: dict[tuple[str, str, str], list[dict[str, str]]] = defaultdict(list)
    for row in boat_rows:
        stem = str(row.get("siteid", "")).strip().zfill(4)
        boat_index[(stem, str(row.get("STATION_NR", "")).strip(), sample_date(row))].append(row)

    output, mapping, replicate_patterns = [], Counter(), Counter()
    same = Counter()
    depth_delta, visibility_delta = [], []
    direction = Counter()
    boat_matches = 0
    for stem, suffixes in sorted(paired.items()):
        if set(suffixes) != {"H", "U"}:
            continue
        if len(suffixes["H"]) != 1 or len(suffixes["U"]) != 1:
            issues.append({"stem": stem, "issue": "paired stem does not have exactly one station row per suffix"})
            continue
        (hk, h), (uk, u) = suffixes["H"][0], suffixes["U"][0]
        if hk[1] != uk[1]:
            issues.append({"stem": stem, "issue": "H/U dates differ"})
            continue
        mapping[f"H={hk[2]},U={uk[2]}"] += 1
        hb, ub = boat_index.get((stem, hk[2], hk[1]), []), boat_index.get((stem, uk[2], uk[1]), [])
        boat_matches += bool(hb) + bool(ub)
        hr = sorted({r["REPLICATE_CD"].strip() for r in hb if r.get("REPLICATE_CD", "").strip()})
        ur = sorted({r["REPLICATE_CD"].strip() for r in ub if r.get("REPLICATE_CD", "").strip()})
        replicate_patterns[f"H:{'+'.join(hr) or 'none'}|U:{'+'.join(ur) or 'none'}"] += 1

        row = {
            "siteid_numeric_stem_candidate": stem,
            "sample_date": hk[1],
            "H_PRIMARY_SAMPLE_UNIT_literal": stem + "H",
            "U_PRIMARY_SAMPLE_UNIT_literal": stem + "U",
        }
        for suffix, source in (("H", h), ("U", u)):
            for field in COMPARE_FIELDS:
                row[f"{suffix}_{field}"] = (source.get(field) or "").strip()
        for suffix, source_rows in (("H", hb), ("U", ub)):
            row[f"{suffix}_boatlog_replicates"] = "+".join(sorted({r["REPLICATE_CD"].strip() for r in source_rows if r.get("REPLICATE_CD", "").strip()}))
            for field in BOAT_FIELDS:
                row[f"{suffix}_boatlog_{field}"] = " | ".join(unique_values(source_rows, field))
            row[f"{suffix}_boatlog_comments"] = " | ".join(unique_values(source_rows, "LOG_COMMENTS"))
        output.append(row)

        for field in ("HABITAT_CD", "STRAT", "RUGOSITY_CD"):
            same[field] += h[field] == u[field]
        hd, ud = optional_float(h.get("DEPTH", "")), optional_float(u.get("DEPTH", ""))
        hv, uv = optional_float(h.get("UNDERWATER_VISIBILITY", "")), optional_float(u.get("UNDERWATER_VISIBILITY", ""))
        if hd is not None and ud is not None:
            depth_delta.append(hd - ud)
            direction["H_deeper"] += hd > ud
            direction["depth_equal"] += hd == ud
            direction["H_shallower"] += hd < ud
        if hv is not None and uv is not None:
            visibility_delta.append(hv - uv)
            direction["H_higher_visibility"] += hv > uv
            direction["visibility_equal"] += hv == uv
            direction["H_lower_visibility"] += hv < uv

    pair_n = len(output)
    summary = {
        "purpose": "Research-only paired 2014 SEFCRI H/U station-attribute comparison; no suffix semantics assigned",
        "source_files": {"analysis_ready_csv": analysis_ready_csv.name, "boatlog_csv": boatlog_csv.name},
        "source_rows": {"analysis_ready": len(ar_rows), "boatlog": len(boat_rows)},
        "paired_numeric_stems": pair_n,
        "station_rows_in_paired_stems": pair_n * 2,
        "station_mapping_patterns": dict(sorted(mapping.items())),
        "attribute_comparisons": {
            "same_H_U_habitat_code_pairs": same["HABITAT_CD"],
            "different_H_U_habitat_code_pairs": pair_n - same["HABITAT_CD"],
            "same_H_U_strat_code_pairs": same["STRAT"],
            "different_H_U_strat_code_pairs": pair_n - same["STRAT"],
            "same_H_U_rugosity_code_pairs": same["RUGOSITY_CD"],
            "different_H_U_rugosity_code_pairs": pair_n - same["RUGOSITY_CD"],
            "H_minus_U_depth": numeric_summary(depth_delta),
            "H_minus_U_underwater_visibility": numeric_summary(visibility_delta),
            **dict(direction),
        },
        "boatlog_candidate_matches_for_paired_station_rows": boat_matches,
        "boatlog_replicate_patterns": dict(sorted(replicate_patterns.items())),
        "inconsistent_or_ambiguous_station_records": issues,
        "interpretation": "Descriptive comparison only. Station attributes do not establish the meaning or assignment rule for H/U. The 2016 verification chain is a separate-year process analogue, not a 2014 rule.",
        "guardrails": {
            "H_U_semantics_established": False,
            "PSUs_normalized_or_merged": False,
            "production_eligible": False,
            "data_branch_export": False,
        },
    }
    return output, summary


def write_outputs(rows: list[dict], summary: dict, output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    csv_path = output_dir / "sefcri_2014_hu_station_attribute_comparison.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        if rows:
            writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
        else:
            handle.write("")
    (output_dir / "sefcri_2014_hu_station_attribute_summary.json").write_text(
        json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--analysis-ready", type=Path, required=True)
    parser.add_argument("--boatlog", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    rows, summary = build_diagnostic(args.analysis_ready, args.boatlog)
    write_outputs(rows, summary, args.output_dir)
    print(json.dumps({
        "paired_numeric_stems": summary["paired_numeric_stems"],
        "station_mapping_patterns": summary["station_mapping_patterns"],
        "attribute_comparisons": summary["attribute_comparisons"],
        "boatlog_candidate_matches_for_paired_station_rows": summary["boatlog_candidate_matches_for_paired_station_rows"],
        "guardrails": summary["guardrails"],
    }, indent=2))


if __name__ == "__main__":
    main()

"""Extract a research-only White Grunt subset from NOAA NCEI RVC ERDDAP.

This script writes local CSV/JSON diagnostics only. It does not publish raw
observations, alter species profiles, or feed the production scoring pipeline.
It uses only the Python standard library.
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import math
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote
from urllib.request import urlopen


BASE_URL = "https://www.ncei.noaa.gov/erddap/tabledap/CRCP_Reef_Fish_Surveys_Florida"
DEFAULT_SPECIES = "Haemulon plumierii"
DEFAULT_COLUMNS = [
    "time", "latitude", "longitude", "Date_UTC",
    "PRIMARY_SAMPLE_UNIT", "STATION_NR", "YEAR", "MONTH", "DAY",
    "DEPTH", "UNDERWATER_VISIBILITY", "HABITAT_CD", "HABITAT_TYPE",
    "RUGOSITY_CD", "SUB_REGION_NR", "SUB_REGION_NAME", "SPECIES_NR",
    "SPECIES_CD", "SCIENTIFIC_NAME", "COMMON_NAME", "length_fish",
    "NUM", "TIME_SEEN", "TIME_SEEN_DESCR", "MPA_NR", "MPA_NAME",
    "PROT", "STRAT", "REGION", "REGION_DESCRIPTION", "sample_year",
]


def build_query_url(
    *,
    scientific_name: str = DEFAULT_SPECIES,
    region: str = "SEFCRI",
    start_year: int = 2014,
    end_year: int = 2024,
    columns: list[str] | None = None,
) -> str:
    """Build an ERDDAP tabledap CSV query for one species and survey region."""
    if not scientific_name.strip() or not region.strip():
        raise ValueError("scientific_name and region must be non-empty")
    if start_year > end_year:
        raise ValueError("start_year must be <= end_year")
    selected = columns or DEFAULT_COLUMNS
    projection = ",".join(selected)
    constraints = (
        f'&SCIENTIFIC_NAME="{scientific_name}"'
        f'&REGION="{region}"'
        f"&YEAR>={int(start_year)}"
        f"&YEAR<={int(end_year)}"
    )
    query = quote(projection + constraints, safe=",&=><\"")
    return f"{BASE_URL}.csv?{query}"


def _number(value):
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None
    return number if math.isfinite(number) else None


def _safe_unique(rows: list[dict], column: str) -> list[str]:
    values = {str(row[column]) for row in rows if row.get(column) not in (None, "")}
    return sorted(values)


def _numeric_range(rows: list[dict], column: str) -> dict | None:
    values = [
        value for row in rows
        if (value := _number(row.get(column))) is not None
        and not (column == "length_fish" and value == -9)
    ]
    if not values:
        return None
    return {"min": min(values), "max": max(values)}


def summarize_rows(rows: list[dict], *, query: dict | None = None) -> dict:
    """Summarize station support without inventing non-detections."""
    if not rows:
        raise ValueError("No rows returned; do not interpret this as species absence")

    valid_rows = []
    invalid_num_rows = 0
    for row in rows:
        number = _number(row.get("NUM"))
        if number is None or number < 0:
            invalid_num_rows += 1
            continue
        normalized = dict(row)
        normalized["_NUM"] = number
        valid_rows.append(normalized)
    if not valid_rows:
        raise ValueError("No valid NUM values returned; survey support is unknown")

    station_keys = [
        key for key in ("PRIMARY_SAMPLE_UNIT", "STATION_NR", "Date_UTC", "REGION")
        if key in valid_rows[0]
    ]
    if not station_keys or not any(row.get(key) not in (None, "") for row in valid_rows for key in station_keys):
        raise ValueError("No station identifier fields returned; cannot assess survey effort")

    station_totals = {}
    for row in valid_rows:
        key = tuple(row.get(field) for field in station_keys)
        station_totals[key] = station_totals.get(key, 0.0) + row["_NUM"]

    station_count = len(station_totals)
    positive_stations = sum(total > 0 for total in station_totals.values())
    zero_only_stations = sum(total == 0 for total in station_totals.values())
    total_individuals = sum(row["_NUM"] for row in valid_rows)
    result = {
        "retrieved_at_utc": datetime.now(timezone.utc).isoformat(),
        "query": query or {},
        "row_count": len(valid_rows),
        "station_count": station_count,
        "positive_station_count": positive_stations,
        "zero_only_station_count": zero_only_stations,
        "station_zero_semantics": (
            "Candidate surveyed non-detections only. Verify the ERDDAP station universe "
            "and source zero-row semantics before using zero-only stations as absences."
        ),
        "num_zero_row_count": sum(row["_NUM"] == 0 for row in valid_rows),
        "num_positive_row_count": sum(row["_NUM"] > 0 for row in valid_rows),
        "total_individuals": int(total_individuals) if total_individuals.is_integer() else total_individuals,
        "invalid_num_rows_excluded": invalid_num_rows,
        "length_missing_sentinel_count": sum(_number(row.get("length_fish")) == -9 for row in valid_rows),
        "scientific_names": _safe_unique(valid_rows, "SCIENTIFIC_NAME"),
        "common_names": _safe_unique(valid_rows, "COMMON_NAME"),
        "species_codes": _safe_unique(valid_rows, "SPECIES_CD"),
        "regions": _safe_unique(valid_rows, "REGION"),
        "habitat_types": _safe_unique(valid_rows, "HABITAT_TYPE"),
        "subregions": _safe_unique(valid_rows, "SUB_REGION_NAME"),
    }

    for field in ("YEAR", "DEPTH", "length_fish", "latitude", "longitude", "NUM"):
        value_range = _numeric_range(valid_rows, field)
        if value_range is not None:
            result[f"{field.lower()}_range"] = value_range

    result["years"] = sorted(
        {int(value) for row in valid_rows if (value := _number(row.get("YEAR"))) is not None}
    )

    habitat_totals = {}
    for row in valid_rows:
        habitat = row.get("HABITAT_TYPE") or "unknown"
        entry = habitat_totals.setdefault(habitat, {"rows": 0, "total_num": 0.0})
        entry["rows"] += 1
        entry["total_num"] += row["_NUM"]
    result["habitat_summary"] = [
        {
            "habitat_type": habitat,
            "rows": entry["rows"],
            "total_num": int(entry["total_num"]) if entry["total_num"].is_integer() else entry["total_num"],
        }
        for habitat, entry in sorted(habitat_totals.items())
    ]
    return result


def parse_erddap_csv(payload: str) -> list[dict]:
    """Parse ERDDAP .csv output, excluding its mandatory second-line units row."""
    reader = csv.reader(io.StringIO(payload))
    headers = next(reader, None)
    if not headers:
        return []
    units = next(reader, None)
    if units is None:
        raise ValueError("ERDDAP CSV is missing its second-line units row")
    if len(units) != len(headers):
        raise ValueError(
            f"ERDDAP CSV units row has {len(units)} columns; expected {len(headers)}"
        )

    rows = []
    for line_number, values in enumerate(reader, start=3):
        if not values or all(value == "" for value in values):
            continue
        if len(values) != len(headers):
            raise ValueError(
                f"ERDDAP CSV data row {line_number} has {len(values)} columns; "
                f"expected {len(headers)}"
            )
        rows.append(dict(zip(headers, values)))
    return rows


def download_csv(url: str) -> list[dict]:
    """Download and parse one constrained ERDDAP CSV response."""
    with urlopen(url, timeout=120) as response:
        payload = response.read().decode("utf-8-sig")
    return parse_erddap_csv(payload)


def write_csv(path: Path, rows: list[dict]) -> None:
    fieldnames = list(rows[0].keys())
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--region", default="SEFCRI")
    parser.add_argument("--scientific-name", default=DEFAULT_SPECIES)
    parser.add_argument("--alternate-scientific-name", default=None)
    parser.add_argument("--start-year", type=int, default=2014)
    parser.add_argument("--end-year", type=int, default=2024)
    parser.add_argument("--output-dir", type=Path, default=Path("artifacts/white-grunt-rvc"))
    args = parser.parse_args()

    args.output_dir.mkdir(parents=True, exist_ok=True)
    names = [args.scientific_name]
    if args.alternate_scientific_name:
        names.append(args.alternate_scientific_name)

    last_error = None
    rows = []
    used_name = None
    for name in names:
        url = build_query_url(
            scientific_name=name,
            region=args.region,
            start_year=args.start_year,
            end_year=args.end_year,
        )
        try:
            candidate = download_csv(url)
        except Exception as exc:
            last_error = str(exc)
            continue
        if candidate:
            rows, used_name = candidate, name
            break

    if not rows:
        raise RuntimeError(
            "No rows retrieved for requested scientific name(s). "
            f"Last network/query error: {last_error or 'empty ERDDAP response'}"
        )

    query = {
        "dataset": "CRCP_Reef_Fish_Surveys_Florida",
        "region": args.region,
        "scientific_name_used": used_name,
        "start_year": args.start_year,
        "end_year": args.end_year,
        "source_url": BASE_URL + ".html",
    }
    summary = summarize_rows(rows, query=query)
    csv_path = args.output_dir / "white_grunt_rvc_rows.csv"
    json_path = args.output_dir / "white_grunt_rvc_summary.json"
    write_csv(csv_path, rows)
    json_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "rows_path": str(csv_path),
        "summary_path": str(json_path),
        "summary": summary,
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

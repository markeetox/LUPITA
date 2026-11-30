"""Extract a research-only White Grunt subset from NOAA NCEI RVC ERDDAP.

This script writes local CSV/JSON diagnostics only. It does not publish raw
observations, alter species profiles, or feed the production scoring pipeline.
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote
from urllib.request import urlopen

import pandas as pd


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


def _safe_unique(frame: pd.DataFrame, column: str) -> list:
    if column not in frame:
        return []
    values = frame[column].dropna().astype(str).unique().tolist()
    return sorted(values)


def summarize_rows(frame: pd.DataFrame, *, query: dict | None = None) -> dict:
    """Summarize station support without inventing non-detections."""
    if frame.empty:
        raise ValueError("No rows returned; do not interpret this as species absence")

    data = frame.copy()
    if "NUM" not in data:
        raise ValueError("ERDDAP response is missing required NUM field")
    data["NUM"] = pd.to_numeric(data["NUM"], errors="coerce")
    valid_num = data["NUM"].notna() & (data["NUM"] >= 0)
    invalid_num_rows = int((~valid_num).sum())
    data = data.loc[valid_num].copy()

    station_keys = [
        key for key in ("PRIMARY_SAMPLE_UNIT", "STATION_NR", "Date_UTC", "REGION")
        if key in data.columns
    ]
    if not station_keys:
        raise ValueError("No station identifier fields returned; cannot assess survey effort")

    stations = (
        data.groupby(station_keys, dropna=False)
        .agg(total_num=("NUM", "sum"), row_count=("NUM", "size"))
        .reset_index()
    )
    station_total = len(stations)
    positive_stations = int((stations["total_num"] > 0).sum())
    zero_only_stations = int((stations["total_num"] == 0).sum())

    result = {
        "retrieved_at_utc": datetime.now(timezone.utc).isoformat(),
        "query": query or {},
        "row_count": int(len(data)),
        "station_count": station_total,
        "positive_station_count": positive_stations,
        "zero_only_station_count": zero_only_stations,
        "station_zero_semantics": (
            "Candidate surveyed non-detections only. Verify the ERDDAP station universe "
            "and source zero-row semantics before using zero-only stations as absences."
        ),
        "num_zero_row_count": int((data["NUM"] == 0).sum()),
        "num_positive_row_count": int((data["NUM"] > 0).sum()),
        "total_individuals": int(data["NUM"].sum()),
        "invalid_num_rows_excluded": invalid_num_rows,
        "scientific_names": _safe_unique(data, "SCIENTIFIC_NAME"),
        "common_names": _safe_unique(data, "COMMON_NAME"),
        "species_codes": _safe_unique(data, "SPECIES_CD"),
        "regions": _safe_unique(data, "REGION"),
        "habitat_types": _safe_unique(data, "HABITAT_TYPE"),
        "subregions": _safe_unique(data, "SUB_REGION_NAME"),
    }

    for field in ("YEAR", "DEPTH", "length_fish", "latitude", "longitude", "NUM"):
        if field in data:
            values = pd.to_numeric(data[field], errors="coerce").dropna()
            if len(values):
                result[f"{field.lower()}_min"] = float(values.min())
                result[f"{field.lower()}_max"] = float(values.max())

    if "YEAR" in data:
        result["years"] = sorted(
            int(value) for value in pd.to_numeric(data["YEAR"], errors="coerce").dropna().unique()
        )

    if "HABITAT_TYPE" in data:
        habitat = (
            data.groupby("HABITAT_TYPE", dropna=False)
            .agg(rows=("NUM", "size"), total_num=("NUM", "sum"))
            .reset_index()
        )
        result["habitat_summary"] = [
            {
                "habitat_type": None if pd.isna(row["HABITAT_TYPE"]) else str(row["HABITAT_TYPE"]),
                "rows": int(row["rows"]),
                "total_num": int(row["total_num"]),
            }
            for _, row in habitat.iterrows()
        ]

    return result


def download_csv(url: str) -> pd.DataFrame:
    """Download one constrained ERDDAP CSV response."""
    with urlopen(url, timeout=120) as response:
        return pd.read_csv(response)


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
    frame = pd.DataFrame()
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
        except Exception as exc:  # network/server failures are surfaced in the summary
            last_error = str(exc)
            continue
        if not candidate.empty:
            frame, used_name = candidate, name
            break

    if frame.empty:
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
    summary = summarize_rows(frame, query=query)
    csv_path = args.output_dir / "white_grunt_rvc_rows.csv"
    json_path = args.output_dir / "white_grunt_rvc_summary.json"
    frame.to_csv(csv_path, index=False)
    json_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "rows_path": str(csv_path),
        "summary_path": str(json_path),
        "summary": summary,
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

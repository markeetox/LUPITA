#!/usr/bin/env python3
"""Probe a catalogued NOAA archive CSV without downloading the full file."""
from __future__ import annotations

import argparse
import csv
import io
import json
import sys
import urllib.request

LEGACY_2021_URL = (
    "https://www.nodc.noaa.gov/archive/arc0201/0253454/1.1/data/0-data/"
    "NCRMP_Florida_2021_Fish/Data_Sets/Analysis_Ready_Data/"
    "NCRMP_SEFCRI2021_Fish_Data01_AnalysisReady.csv"
)
REQUIRED_COLUMNS = {
    "PRIMARY_SAMPLE_UNIT", "STATION_NR", "Year", "Month", "DAY",
    "SPECIES_CD", "NUM", "REGION",
}
MAX_BYTES = 65536
TIMEOUT_SECONDS = 25


def probe(url: str, max_bytes: int = MAX_BYTES, opener=None) -> dict:
    """Inspect response metadata, CSV header, and first data row only."""
    opener = urllib.request.urlopen if opener is None else opener
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": "LUPITA-research/1.0",
            "Accept": "text/csv,text/plain,application/octet-stream,*/*",
            "Range": f"bytes=0-{max_bytes - 1}",
        },
    )
    with opener(request, timeout=TIMEOUT_SECONDS) as response:
        status = response.getcode()
        headers = response.headers
        content_type = headers.get("Content-Type", "")
        content_range = headers.get("Content-Range", "")
        content_length = headers.get("Content-Length", "")
        sample = response.read(max_bytes)

    text = sample.decode("utf-8-sig", errors="replace")
    if status not in {200, 206}:
        raise ValueError(f"Unexpected HTTP status: {status}")
    if "text/html" in content_type.lower() or text.lstrip().lower().startswith(("<!doctype html", "<html")):
        raise ValueError(f"Archive returned HTML, not CSV (Content-Type: {content_type})")

    rows = csv.reader(io.StringIO(text))
    try:
        header = next(rows)
        first_row = next(rows)
    except StopIteration as error:
        raise ValueError("Response did not contain a CSV header and first data row") from error

    missing = sorted(REQUIRED_COLUMNS - {column.strip() for column in header})
    if missing:
        raise ValueError(f"CSV header missing required columns: {missing}")
    if len(first_row) != len(header):
        raise ValueError(
            f"First data row has {len(first_row)} fields; header has {len(header)}"
        )

    return {
        "url": url,
        "http_status": status,
        "content_type": content_type,
        "content_length_header": content_length or None,
        "content_range": content_range or None,
        "bytes_inspected": len(sample),
        "csv_header_valid": True,
        "first_data_row_valid": True,
        "column_count": len(header),
        "first_data_row_field_count": len(first_row),
        "result": "candidate_url_reachable_and_schema_compatible",
        "note": "Only the initial response bytes were inspected; the full archive was not downloaded.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", default=LEGACY_2021_URL)
    parser.add_argument("--max-bytes", type=int, default=MAX_BYTES)
    args = parser.parse_args()
    try:
        report = probe(args.url, max_bytes=args.max_bytes)
    except Exception as error:
        report = {
            "url": args.url,
            "result": "probe_failed",
            "error_type": type(error).__name__,
            "error": str(error),
        }
        print(json.dumps(report, indent=2))
        return 1
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())

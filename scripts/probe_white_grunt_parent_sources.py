#!/usr/bin/env python3
"""Diagnose NOAA parent CSV and accession TAR retrieval without downloading full files."""
from __future__ import annotations
import argparse, json, sys, time, urllib.error, urllib.request
from datetime import datetime, timezone
from pathlib import Path

# Direct execution as a script puts only scripts/ on sys.path. Add the
# repository root so the shared validator module imports in CLI and tests.
REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
if str(REPOSITORY_ROOT) not in sys.path:
    sys.path.insert(0, str(REPOSITORY_ROOT))

from scripts.validate_white_grunt_parent_rvc import SOURCES

ARCHIVE_2016_TAR_URL = "https://www.ncei.noaa.gov/archive/archive-management-system/OAS/bin/prd/jquery/accession/download/169400"
TIMEOUT_SECONDS = 20
SAMPLE_BYTES = 1024
RESPONSE_HEADERS = ("Content-Type", "Content-Length", "Content-Range", "Accept-Ranges", "Last-Modified", "ETag", "Location")

def probe_request(url: str, method: str, *, timeout: int = TIMEOUT_SECONDS, opener=None) -> dict:
    """Make a HEAD or bounded ranged GET and record response metadata."""
    opener = urllib.request.urlopen if opener is None else opener
    headers = {"User-Agent": "LUPITA-research/1.0", "Accept": "text/csv,application/octet-stream,*/*"}
    if method == "GET":
        headers["Range"] = f"bytes=0-{SAMPLE_BYTES - 1}"
    request = urllib.request.Request(url, headers=headers, method=method)
    started = time.monotonic()
    try:
        response = opener(request, timeout=timeout)
    except urllib.error.HTTPError as error:
        response = error
    except Exception as error:
        return {"method": method, "url": url, "result": "request_error",
                "error_type": type(error).__name__, "error": str(error),
                "elapsed_seconds": round(time.monotonic() - started, 3)}
    with response:
        status = response.getcode()
        response_headers = response.headers
        sample = response.read(SAMPLE_BYTES) if method == "GET" and status < 400 else b""
        elapsed = time.monotonic() - started
        return {
            "method": method, "requested_url": url,
            "final_url": response.geturl() if hasattr(response, "geturl") else url,
            "http_status": status,
            "headers": {name.lower().replace("-", "_"): response_headers.get(name)
                        for name in RESPONSE_HEADERS if response_headers.get(name) is not None},
            "bytes_sampled": len(sample),
            "time_to_first_byte_seconds": round(elapsed, 3) if method == "GET" and sample else None,
            "time_to_response_seconds": round(elapsed, 3),
            "result": "http_response",
            "note": "Only the first 1 KiB was read; a full response was not downloaded."
                    if method == "GET" else "HEAD request only; no response body was read.",
        }

def probe_source(name: str, url: str, *, probe_fn=probe_request) -> dict:
    return {"name": name, "url": url, "head": probe_fn(url, "HEAD"),
            "range_get": probe_fn(url, "GET")}

def run_probes(*, sources=None, archive_url: str = ARCHIVE_2016_TAR_URL, probe_fn=probe_request) -> dict:
    """Probe each configured CSV plus the catalogued 2016 TAR package."""
    sources = SOURCES if sources is None else sources
    csv_results = [probe_source(str(year), url, probe_fn=probe_fn)
                   for year, (url, _filename) in sources.items()]
    archive_result = probe_source("2016_accession_tar", archive_url, probe_fn=probe_fn)
    return {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "purpose": "Research-only retrieval diagnostics; does not validate SSU zero semantics.",
        "timeout_seconds_per_request": TIMEOUT_SECONDS, "range_sample_bytes": SAMPLE_BYTES,
        "csv_sources": csv_results, "alternate_archive": archive_result,
        "interpretation": "HEAD/ranged-GET responses diagnose reachability and transfer behavior only. "
                          "A successful TAR response does not establish that it contains the expected "
                          "SEFCRI analysis-ready CSV; inspect archive contents and verify the CSV schema "
                          "before use. No source URL is promoted automatically.",
    }

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path,
                        default=Path("artifacts/white-grunt-rvc/parent-source-probe.json"))
    args = parser.parse_args()
    report = run_probes()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

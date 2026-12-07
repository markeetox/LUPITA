"""Read-only metadata inventory for the USGS Florida Reef Tract lidar release.

This script fetches the public metadata page and checks remote archive headers.
It does not download large raster archives or create bathymetry model inputs.
"""
from __future__ import annotations

import argparse
import json
import re
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from typing import Any
from urllib.parse import urljoin

import requests

METADATA_URL = (
    "https://cmgds.marine.usgs.gov/catalog/spcmsc/"
    "Seafloor_Elevation_Change_Analysis_from_2016_to_2019_along_the_Florida_Reef_Tract_USA.faq.html"
)
DATA_RELEASE_URL = "https://www.usgs.gov/data/seafloor-elevation-and-volume-change-analyses-2016-2019-along-florida-reef-tract-usa"
KNOWN_ARCHIVES = [
    "https://coastal.er.usgs.gov/data-release/doi-P9CHC95D/data/2016_2019_LidarFiles.zip",
    "https://coastal.er.usgs.gov/data-release/doi-P9CHC95D/data/2016_2019_ProcessedTINs.zip",
    "https://coastal.er.usgs.gov/data-release/doi-P9CHC95D/data/HabitatClips.zip",
]
TIMEOUT = (15, 90)


class _PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.text: list[str] = []
        self.links: list[str] = []

    def handle_data(self, data: str) -> None:
        cleaned = " ".join(data.split())
        if cleaned:
            self.text.append(cleaned)

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag.lower() == "a":
            href = dict(attrs).get("href")
            if href:
                self.links.append(href)


def parse_metadata(html: str, base_url: str = METADATA_URL) -> dict[str, Any]:
    parser = _PageParser()
    parser.feed(html)
    text = " ".join(parser.text)
    links = sorted({
        urljoin(base_url, href)
        for href in parser.links
        if ".zip" in href.lower() or ".tif" in href.lower() or ".tiff" in href.lower()
    })
    date_ranges = re.findall(
        r"(?:collected|acquired) between ([A-Za-z]+ \d{1,2}, \d{4}) and ([A-Za-z]+ \d{1,2}, \d{4})",
        text,
        flags=re.IGNORECASE,
    )
    extent = re.search(
        r"West_Bounding_Coordinate:\s*(-?\d+(?:\.\d+)?)\s*"
        r"East_Bounding_Coordinate:\s*(-?\d+(?:\.\d+)?)\s*"
        r"North_Bounding_Coordinate:\s*(-?\d+(?:\.\d+)?)\s*"
        r"South_Bounding_Coordinate:\s*(-?\d+(?:\.\d+)?)",
        text,
        flags=re.IGNORECASE,
    )
    bin_size = re.search(r"Bin Size:\s*([\d.]+)", text, flags=re.IGNORECASE)
    horizontal_datum = re.search(r"Horizontal Datum:\s*([A-Z0-9 ()]+)", text, flags=re.IGNORECASE)
    vertical_datum = re.search(r"Vertical Datum:\s*([A-Z0-9 ()]+)", text, flags=re.IGNORECASE)
    return {
        "title": "Seafloor Elevation and Volume Change Analyses from 2016 to 2019 Along the Florida Reef Tract, USA",
        "doi": "10.5066/P9CHC95D",
        "metadata_url": base_url,
        "data_release_url": DATA_RELEASE_URL,
        "coverage_area_km2": 939.4 if "939.4 square-kilometer" in text else None,
        "collection_date_ranges": [list(pair) for pair in date_ranges],
        "bounding_box_wgs84": (
            {
                "west": float(extent.group(1)),
                "east": float(extent.group(2)),
                "north": float(extent.group(3)),
                "south": float(extent.group(4)),
            }
            if extent else None
        ),
        "bin_size_m": float(bin_size.group(1)) if bin_size else None,
        "horizontal_datum_text": horizontal_datum.group(1).strip() if horizontal_datum else None,
        "vertical_datum_text": vertical_datum.group(1).strip() if vertical_datum else None,
        "archive_links_found_in_page": links,
        "metadata_text_excerpt": text[:12000],
    }


def inspect_archive(session: requests.Session, url: str) -> dict[str, Any]:
    result: dict[str, Any] = {"url": url, "head_status": None, "content_length_bytes": None, "range_supported": None}
    try:
        response = session.head(url, allow_redirects=True, timeout=TIMEOUT)
        result["head_status"] = response.status_code
        result["content_length_bytes"] = (
            int(response.headers["Content-Length"])
            if response.headers.get("Content-Length", "").isdigit()
            else None
        )
        result["accept_ranges"] = response.headers.get("Accept-Ranges")
        if response.status_code < 400:
            result["range_supported"] = (
                response.headers.get("Accept-Ranges", "").lower() == "bytes"
            )
        response.close()
    except requests.RequestException as exc:
        result["head_error"] = f"{type(exc).__name__}: {exc}"
    return result


def run(output_dir: Path) -> dict[str, Any]:
    output_dir.mkdir(parents=True, exist_ok=True)
    session = requests.Session()
    session.headers.update({"User-Agent": "LUPITA-USGS-FRT-Lidar-Metadata-Audit/1.0"})
    response = session.get(METADATA_URL, timeout=TIMEOUT)
    response.raise_for_status()
    metadata = parse_metadata(response.text)
    (output_dir / "usgs-frt-lidar-metadata-source.html").write_text(
        response.text, encoding="utf-8"
    )
    archives = [inspect_archive(session, url) for url in KNOWN_ARCHIVES]
    report = {
        "report_version": 1,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "status": "complete",
        "purpose": "Read-only metadata and archive-header audit; no raster data downloaded and no model input generated.",
        "metadata": {key: value for key, value in metadata.items() if key != "metadata_text_excerpt"},
        "archives": archives,
        "known_source_facts": {
            "2016_lidar_collection": "July 21, 2016 to February 20, 2017",
            "2019_lidar_collection": "November 20, 2018 to March 23, 2019",
            "reported_2016_2019_analysis_area_km2": 939.4,
            "reported_output": "lidar-derived digital elevation models and habitat polygons",
            "reported_horizontal_reference": "NAD83 / UTM Zone 17N source; transformed to NAD83 NSRS2011",
            "reported_vertical_reference": "NAVD88 with GEOID12B",
            "reported_tiff_bin_size_m": 1.0,
        },
        "interpretation_guardrails": [
            "This is a historical 2016/2017 and 2019 bathymetric source, not current-condition bathymetry.",
            "The 939.4 km2 study area is a partial Florida Reef Tract coverage footprint, not continuous FRT coverage.",
            "The source was created for elevation and volume change analysis; depth support must retain survey date, vertical datum, uncertainty, and source tile footprint.",
            "Bathymetry or habitat polygons do not establish Permit aggregation-site use or fish movement.",
            "Do not use this release for production model inputs until raster tile metadata and coverage are independently reviewed.",
            "No large archives were downloaded by this audit.",
        ],
        "next_inspection_gate": "List archive members, then inspect raster CRS, vertical datum, pixel size, nodata, acquisition epoch, tile bounds, and vertical uncertainty before extracting any values.",
    }
    (output_dir / "usgs-frt-lidar-metadata-audit.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return report


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", default="artifacts/usgs-frt-lidar-metadata")
    args = parser.parse_args()
    report = run(Path(args.output_dir))
    print(f"USGS FRT lidar metadata audit: {report['status']}; archives checked: {len(report['archives'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

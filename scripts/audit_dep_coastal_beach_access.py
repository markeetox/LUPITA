"""Research-only extraction of Florida DEP public coastal beach-access points.

The layer documents public coastal access and amenities. It does not establish
that fishing is permitted at a specific access point or that fish are present.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import requests

SERVICE_URL = "https://ca.dep.state.fl.us/arcgis/rest/services/External_Services/ORP_APP/MapServer/1"
SOURCE_URL = SERVICE_URL
REGION = {
    "name": "South Florida coastal pilot envelope",
    "west": -82.0,
    "south": 24.4,
    "east": -79.7,
    "north": 27.3,
    "counties_of_interest": ["Miami-Dade", "Broward", "Palm Beach", "Monroe"],
}
PAGE_SIZE = 1000
MAX_PAGES = 20
TIMEOUT = (15, 90)
EXPECTED_FIELDS = {
    "OBJECTID", "COUNTY", "BEACH_OR_CITY_NAME", "ACCESS_NAME",
    "X_LONGITUDE", "Y_LATITUDE", "LOCATION_ADDRESS", "FEET_OF_FRONTAGE",
    "PANHANDLE_GULF_ATLANTIC", "GULF_COAST", "ATLANTIC_COAST",
    "ACCESS_SIGN", "PARK", "ENTRANCE_FEE", "ENTRANCE_FEE_AMOUNT",
    "PARKING_FEE", "PARKING_FEE_AMOUNT", "REGULAR_PARKING",
    "NUMBER_OF_SPACES", "ADA_PARKING", "ADA_SPACES", "RV_PARKING",
    "RV_SPACES", "LIFEGUARD", "RESTROOM", "SHOWER", "ADA_ACCESSIBLE",
    "BOARDWALK_TRAIL", "SHELTER_COVERED_PICNIC", "PICNIC_OPEN",
    "CAMPING_FULL_FACILITY", "PRIMITIVE_CAMPING", "BOAT_RAMP",
    "FISHING_PIER", "MARINA", "NUMBER_OF_SLIPS", "PETS_ALLOWED",
    "FOOD_ON_SITE", "FOOD_NEARBY", "NOTES", "OTHER", "PUBLIC_WEB_CAM",
    "WEB_URL", "SITE_ID", "COUNTY_ABB", "COUNTY_ID", "STATE_ID",
    "ACCESS_STATUS",
}


def _request_json(session: requests.Session, url: str, params: dict[str, Any]) -> dict:
    response = None
    for attempt in range(3):
        response = session.get(url, params=params, timeout=TIMEOUT)
        if response.status_code in {429, 500, 502, 503, 504} and attempt < 2:
            time.sleep(2 ** attempt)
            continue
        break
    response.raise_for_status()
    payload = response.json()
    if payload.get("error"):
        raise RuntimeError(f"DEP beach-access service error: {payload['error']}")
    return payload


def fetch_metadata(session: requests.Session) -> dict:
    payload = _request_json(session, SERVICE_URL, {"f": "json"})
    fields = {field.get("name") for field in payload.get("fields", [])}
    missing = sorted(EXPECTED_FIELDS - fields)
    if missing:
        raise RuntimeError(f"DEP beach-access layer schema is missing expected fields: {missing}")
    return {
        "service_name": payload.get("name"),
        "display_field": payload.get("displayField"),
        "geometry_type": payload.get("geometryType"),
        "object_id_field": payload.get("objectIdField"),
        "spatial_reference": payload.get("spatialReference"),
        "max_record_count": payload.get("maxRecordCount"),
        "supports_pagination": payload.get("advancedQueryCapabilities", {}).get("supportsPagination"),
        "fields": [
            {"name": field.get("name"), "type": field.get("type"), "alias": field.get("alias")}
            for field in payload.get("fields", [])
        ],
        "description": payload.get("description"),
        "copyright_text": payload.get("copyrightText"),
        "service_item_id": payload.get("serviceItemId"),
    }


def validate_point_feature(feature: dict[str, Any]) -> None:
    if feature.get("type") != "Feature":
        raise ValueError("Expected GeoJSON Feature")
    geometry = feature.get("geometry")
    if not isinstance(geometry, dict) or geometry.get("type") != "Point":
        raise ValueError("DEP beach-access record must have Point geometry")
    coordinates = geometry.get("coordinates")
    if not isinstance(coordinates, list) or len(coordinates) < 2:
        raise ValueError("Point geometry has invalid coordinates")
    lon, lat = float(coordinates[0]), float(coordinates[1])
    if not (-180 <= lon <= 180 and -90 <= lat <= 90):
        raise ValueError(f"Coordinate outside EPSG:4326 bounds: {coordinates!r}")
    props = feature.get("properties")
    if not isinstance(props, dict) or props.get("OBJECTID") is None:
        raise ValueError("Feature must preserve its source OBJECTID")


def fetch_features(session: requests.Session) -> tuple[list[dict], int]:
    features: list[dict] = []
    offset = 0
    pages = 0
    while pages < MAX_PAGES:
        params = {
            "where": "1=1",
            "geometry": f"{REGION['west']},{REGION['south']},{REGION['east']},{REGION['north']}",
            "geometryType": "esriGeometryEnvelope",
            "inSR": 4326,
            "spatialRel": "esriSpatialRelIntersects",
            "outFields": ",".join(sorted(EXPECTED_FIELDS)),
            "returnGeometry": "true",
            "outSR": 4326,
            "f": "geojson",
            "resultOffset": offset,
            "resultRecordCount": PAGE_SIZE,
            "orderByFields": "OBJECTID ASC",
            "returnExceededLimitFeatures": "true",
        }
        payload = _request_json(session, SERVICE_URL.rstrip("/") + "/query", params)
        page = payload.get("features")
        if not isinstance(page, list):
            raise RuntimeError("DEP query response did not contain a GeoJSON features array")
        for feature in page:
            validate_point_feature(feature)
        features.extend(page)
        pages += 1
        offset += len(page)
        if not page or (len(page) < PAGE_SIZE and not payload.get("exceededTransferLimit")):
            return features, pages
    raise RuntimeError(f"DEP beach-access query exceeded {MAX_PAGES} pages; refusing partial output")


def run(output_dir: Path) -> dict:
    output_dir.mkdir(parents=True, exist_ok=True)
    session = requests.Session()
    session.headers.update({"User-Agent": "LUPITA-coastal-beach-access-research/1.0"})
    metadata = fetch_metadata(session)
    features, pages = fetch_features(session)

    ids = [feature["properties"]["OBJECTID"] for feature in features]
    if len(ids) != len(set(ids)):
        raise RuntimeError("Duplicate source OBJECTID values returned across pages")

    county_counts = Counter(
        str((feature.get("properties") or {}).get("COUNTY") or "<missing>")
        for feature in features
    )
    access_status_counts = Counter(
        str((feature.get("properties") or {}).get("ACCESS_STATUS") or "<missing>")
        for feature in features
    )
    fishing_pier_counts = Counter(
        str((feature.get("properties") or {}).get("FISHING_PIER") or "<missing>")
        for feature in features
    )

    geojson = {
        "type": "FeatureCollection",
        "name": "dep_public_beach_access_south_florida_research",
        "crs": {"type": "name", "properties": {"name": "urn:ogc:def:crs:OGC:1.3:CRS84"}},
        "features": features,
    }
    (output_dir / "dep_public_beach_access.geojson").write_text(
        json.dumps(geojson, separators=(",", ":"), ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    report = {
        "report_version": 1,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "status": "complete",
        "publisher": "Florida Department of Environmental Protection, Florida Coastal Management Program",
        "source_url": SOURCE_URL,
        "source_service_item_id": metadata.get("service_item_id"),
        "source_layer_id": 1,
        "source_layer_name": metadata.get("service_name"),
        "source_metadata": metadata,
        "query_region": REGION,
        "query": {
            "where": "1=1",
            "spatial_relation": "esriSpatialRelIntersects",
            "input_crs": "EPSG:4326",
            "output_crs": "EPSG:4326",
            "page_size": PAGE_SIZE,
        },
        "feature_count": len(features),
        "page_count": pages,
        "county_counts": dict(sorted(county_counts.items())),
        "access_status_counts": dict(sorted(access_status_counts.items())),
        "fishing_pier_attribute_counts": dict(sorted(fishing_pier_counts.items())),
        "source_objectids_unique": True,
        "geometry_validation": "all returned features passed Point geometry, source ID, and WGS84 coordinate checks",
        "output_file": "dep_public_beach_access.geojson",
        "interpretation_limits": [
            "These are DEP public coastal beach-access reference points, not surveyed shoreline boundaries or exact casting positions.",
            "Public beach access does not establish permission to fish at that location.",
            "FISHING_PIER is an amenity attribute in a beach-access record; it is not a legal fishing-permission determination.",
            "ACCESS_STATUS and amenity fields preserve source values but do not replace current verification with the managing authority.",
            "A mapped access point does not establish safe access, current operating hours, or absence of swimming-zone and local restrictions.",
            "The layer contains no fish observations, species associations, catch rates, or fishing predictions.",
            "Do not infer species presence, habitat suitability, or site-specific catch opportunity from point proximity.",
            "Keep this research artifact separate from production scoring and published prediction outputs.",
        ],
    }
    (output_dir / "beach-access-summary.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", default="artifacts/coastal-access-research")
    args = parser.parse_args()
    try:
        report = run(Path(args.output_dir))
    except Exception as exc:
        print(f"DEP beach-access inventory failed: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1
    print(
        f"DEP beach-access inventory: {report['feature_count']} features "
        f"across {report['page_count']} pages; artifact only, not fishing permission or production input"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

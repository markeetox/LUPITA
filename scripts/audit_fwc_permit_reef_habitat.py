"""Research-only FWC Unified Reef Map inventory for the Florida Reef Tract.

Extracts source footprints, reef zones, detailed Level 1 habitat polygons, and
the overlapping reef-habitat detail view. These are habitat sampling units,
not Permit spawning/aggregation observations and never production model input.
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

REGION = {
    "name": "USGS Florida Reef Tract 2016-2019 lidar coverage envelope",
    "west": -81.958437,
    "south": 24.442791,
    "east": -80.086515,
    "north": 25.799164,
    "spatial_reference": 4326,
}
PAGE_SIZE = 1000
MAX_PAGES = 100
TIMEOUT = (15, 120)
BASE = "https://gis.myfwc.com/hosting/rest/services/Projects_FWC/UnifiedReefMapProject_v2_2/MapServer"

SOURCES = {
    "source_map_footprints": {
        "url": f"{BASE}/0",
        "geometry": "polygon",
        "out_fields": "OBJECTID,Date_Range,MinMapUnit,Legend,Source",
        "source_field": "Source",
        "class_fields": ["Legend", "MinMapUnit"],
        "purpose": "Contributing source-map footprints and provenance only; not habitat polygons.",
        "overlap_note": "Independent map-coverage metadata; do not interpret as habitat observations.",
    },
    "reef_zones": {
        "url": f"{BASE}/1",
        "geometry": "polygon",
        "out_fields": "OBJECTID,Zone_",
        "source_field": None,
        "class_fields": ["Zone_"],
        "purpose": "Regional geomorphic zones such as back reef, reef crest, fore reef, and bank/shelf.",
        "overlap_note": "Zone polygons are a separate regional classification and overlap habitat polygons.",
    },
    "bnp_detailed_reef_level_1": {
        "url": f"{BASE}/3",
        "geometry": "polygon",
        "out_fields": "OBJECTID,Source,FIRST_ClassLv0,FIRST_ClassLv1,FIRST_ClassLv2,FIRST_ClassLv3,FIRST_ClassLv4",
        "source_field": "Source",
        "class_fields": [
            "FIRST_ClassLv0", "FIRST_ClassLv1", "FIRST_ClassLv2",
            "FIRST_ClassLv3", "FIRST_ClassLv4",
        ],
        "purpose": "Biscayne National Park detailed reef-habitat source layer; preserves its component Source attribute for source-label attribution research.",
        "overlap_note": "Separate detailed BNP component layer. Its inshore PhotoScience and offshore Avineon/NPS components overlap the unified Level 1 map; do not add its counts or area to Level 1 totals. Layer polygons are simplified with a 10 m tolerance.",
    },
    "unified_level_1": {
        "url": f"{BASE}/7",
        "geometry": "polygon",
        "out_fields": "OBJECTID,FIRST_Source,FIRST_Zone_,FIRST_ClassLv0,FIRST_ClassLv1,FIRST_ClassLv2,FIRST_ClassLv3,FIRST_ClassLv4",
        "source_field": "FIRST_Source",
        "class_fields": [
            "FIRST_ClassLv0", "FIRST_ClassLv1", "FIRST_ClassLv2",
            "FIRST_ClassLv3", "FIRST_ClassLv4",
        ],
        "purpose": "Detailed unified benthic habitat polygons retaining provider and hierarchical class fields.",
        "overlap_note": "Primary habitat sampling frame. Polygons are simplified with 10 m tolerance and dissolved by source, percent biological cover, ClassLv3, and ClassLv4.",
    },
    "reef_habitat_detail": {
        "url": f"{BASE}/13",
        "geometry": "polygon",
        "out_fields": "OBJECTID,FIRST_Source,FIRST_Zone_,FIRST_ClassLv0,FIRST_ClassLv1,FIRST_ClassLv2,FIRST_ClassLv3,FIRST_ClassLv4",
        "source_field": "FIRST_Source",
        "class_fields": [
            "FIRST_ClassLv1", "FIRST_ClassLv2", "FIRST_ClassLv3", "FIRST_ClassLv4",
        ],
        "purpose": "FWC reef-habitat detail view, including aggregate reef, patch reef, ridge, and spur-and-groove classes.",
        "overlap_note": "Overlapping subset/view of reef habitat; do not add its counts or area to unified Level 1 totals.",
    },
}

POLYGON_TYPES = {"Polygon", "MultiPolygon"}


def _positions(geometry: dict[str, Any]):
    kind = geometry.get("type")
    coords = geometry.get("coordinates")
    if kind == "Polygon":
        for ring in coords:
            yield from ring
    elif kind == "MultiPolygon":
        for polygon in coords:
            for ring in polygon:
                yield from ring
    else:
        raise ValueError(f"Expected polygon geometry, got {kind!r}")


def validate_feature(feature: dict[str, Any]) -> None:
    geometry = feature.get("geometry")
    if not isinstance(geometry, dict) or geometry.get("type") not in POLYGON_TYPES:
        raise ValueError("Feature is missing polygon geometry")
    rings = (
        geometry.get("coordinates", [])
        if geometry["type"] == "Polygon"
        else [ring for polygon in geometry.get("coordinates", []) for ring in polygon]
    )
    if not rings:
        raise ValueError("Polygon has no rings")
    for ring in rings:
        if len(ring) < 4 or ring[0][:2] != ring[-1][:2]:
            raise ValueError("Polygon ring is too short or not closed")
    positions = list(_positions(geometry))
    if not positions:
        raise ValueError("Polygon has no coordinate positions")
    for point in positions:
        if not isinstance(point, (list, tuple)) or len(point) < 2:
            raise ValueError("Invalid coordinate pair")
        lon, lat = float(point[0]), float(point[1])
        if not (-180 <= lon <= 180 and -90 <= lat <= 90):
            raise ValueError(f"Coordinate outside EPSG:4326 bounds: {point!r}")


def query_params(offset: int, region: dict[str, Any] = REGION) -> dict[str, Any]:
    return {
        "where": "1=1",
        "geometry": (
            f"{region['west']},{region['south']},"
            f"{region['east']},{region['north']}"
        ),
        "geometryType": "esriGeometryEnvelope",
        "inSR": region["spatial_reference"],
        "spatialRel": "esriSpatialRelIntersects",
        "outFields": "*",
        "returnGeometry": "true",
        "outSR": 4326,
        "f": "geojson",
        "resultOffset": offset,
        "resultRecordCount": PAGE_SIZE,
        "orderByFields": "OBJECTID ASC",
        "returnExceededLimitFeatures": "true",
    }


def fetch_metadata(session: requests.Session, source: dict) -> dict:
    response = session.get(source["url"], params={"f": "json"}, timeout=TIMEOUT)
    response.raise_for_status()
    payload = response.json()
    if payload.get("error"):
        raise RuntimeError(payload["error"])
    return {
        "name": payload.get("name"),
        "displayField": payload.get("displayField"),
        "geometryType": payload.get("geometryType"),
        "spatialReference": payload.get("spatialReference"),
        "extent": payload.get("extent"),
        "maxRecordCount": payload.get("maxRecordCount"),
        "fields": [
            {"name": field.get("name"), "type": field.get("type"), "alias": field.get("alias")}
            for field in payload.get("fields", [])
        ],
        "description": payload.get("description"),
        "copyrightText": payload.get("copyrightText"),
    }


def fetch_page(session: requests.Session, source: dict, offset: int) -> dict:
    response = None
    for attempt in range(3):
        response = session.get(
            source["url"].rstrip("/") + "/query",
            params={**query_params(offset), "outFields": source["out_fields"]},
            timeout=TIMEOUT,
        )
        if response.status_code in {429, 500, 502, 503, 504} and attempt < 2:
            time.sleep(2 ** attempt)
            continue
        break
    response.raise_for_status()
    payload = response.json()
    if payload.get("error"):
        raise RuntimeError(payload["error"])
    if not isinstance(payload.get("features"), list):
        raise RuntimeError("ArcGIS response has no GeoJSON features array")
    return payload


def extract_source(session: requests.Session, name: str, source: dict, output_dir: Path) -> dict:
    metadata = fetch_metadata(session, source)
    features: list[dict] = []
    offset = 0
    pages = 0
    while pages < MAX_PAGES:
        payload = fetch_page(session, source, offset)
        page = payload["features"]
        for feature in page:
            validate_feature(feature)
        features.extend(page)
        pages += 1
        offset += len(page)
        if not page or (len(page) < PAGE_SIZE and not payload.get("exceededTransferLimit")):
            break
    else:
        raise RuntimeError(f"{name} exceeded {MAX_PAGES} pages; refusing partial output")

    class_counts = {field: Counter() for field in source["class_fields"]}
    source_counts: Counter = Counter()
    geometry_counts: Counter = Counter()
    for feature in features:
        props = feature.get("properties") or {}
        geometry_counts[(feature.get("geometry") or {}).get("type", "<missing>")] += 1
        if source["source_field"]:
            value = props.get(source["source_field"])
            source_counts[str(value if value not in (None, "") else "<missing>")] += 1
        for field in source["class_fields"]:
            value = props.get(field)
            class_counts[field][str(value if value not in (None, "") else "<missing>")] += 1

    output_path = output_dir / f"{name}.geojson"
    collection = {
        "type": "FeatureCollection",
        "name": name,
        "crs": {"type": "name", "properties": {"name": "urn:ogc:def:crs:OGC:1.3:CRS84"}},
        "features": features,
    }
    output_path.write_text(
        json.dumps(collection, separators=(",", ":"), ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    return {
        "service_url": source["url"],
        "purpose": source["purpose"],
        "overlap_note": source["overlap_note"],
        "metadata": metadata,
        "query_region": REGION,
        "query_relation": "esriSpatialRelIntersects",
        "output_crs": "EPSG:4326",
        "feature_count": len(features),
        "pages": pages,
        "geometry_types": dict(geometry_counts),
        "source_counts": dict(sorted(source_counts.items())),
        "class_counts": {
            field: dict(sorted(counts.items())) for field, counts in class_counts.items()
        },
        "output_file": output_path.name,
        "validation": "all returned polygon rings closed and coordinates passed EPSG:4326 bounds checks",
    }


def run(output_dir: Path) -> dict:
    output_dir.mkdir(parents=True, exist_ok=True)
    session = requests.Session()
    session.headers.update({"User-Agent": "LUPITA-Permit-FWC-Reef-Habitat-Audit/1.0"})
    sources, errors = {}, {}
    for name, source in SOURCES.items():
        try:
            sources[name] = extract_source(session, name, source, output_dir)
            print(f"{name}: {sources[name]['feature_count']} features")
        except Exception as exc:
            errors[name] = f"{type(exc).__name__}: {exc}"
            print(f"ERROR {name}: {errors[name]}", file=sys.stderr)
    report = {
        "report_version": 1,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "status": "complete" if not errors else ("partial" if sources else "failed"),
        "purpose": "Research-only Permit reef-tract habitat sampling frame inventory; not Permit aggregation-site evidence and not production input.",
        "region": REGION,
        "sources": sources,
        "errors": errors,
        "interpretation_guardrails": [
            "FWC polygons describe mapped benthic habitat or geomorphic zones, not observed Permit occupancy or spawning aggregation sites.",
            "The unified Level 1 layer is the primary habitat sampling frame; retain source and all ClassLv0-ClassLv4 fields.",
            "Source-map footprints describe map provenance and coverage, not habitat.",
            "The reef-habitat detail layer overlaps unified classes; never add its counts or area to unified Level 1 totals.",
            "FWC states that detailed Level 4 descriptions vary by provider; preserve source identity and provider-specific attributes.",
            "A missing polygon is unknown mapped coverage, not proof that habitat or Permit are absent.",
            "The region is the published USGS FRT lidar footprint envelope; it does not imply complete FRT coverage.",
            "No aggregation nodes, network edges, fish-use claims, suitability scores, weights, probabilities, ranks, or production inputs are created.",
        ],
    }
    (output_dir / "inventory-summary.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return report


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", default="artifacts/permit-fwc-reef-habitat")
    args = parser.parse_args()
    report = run(Path(args.output_dir))
    print(
        f"Inventory status: {report['status']}; "
        f"successful layers: {len(report['sources'])}; errors: {len(report['errors'])}"
    )
    return 0 if report["sources"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

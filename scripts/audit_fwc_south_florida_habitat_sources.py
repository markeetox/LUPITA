"""Research-only FWC habitat source inventory for the South Florida White Grunt pilot.

Downloads unsimplified service geometries in a bounded SE Florida survey envelope.
Outputs are review artifacts only; this script does not feed production scoring.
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
    "name": "SE Florida reef survey envelope",
    "lat": [25.65, 27.30],
    "lon": [-80.35, -79.85],
}
PAGE_SIZE = 1000
MAX_PAGES = 100
TIMEOUT = (15, 90)

SOURCES = {
    "source_map_footprints": {
        "url": "https://gis.myfwc.com/hosting/rest/services/Projects_FWC/UnifiedReefMapProject_v2_2/MapServer/0",
        "geometry": "polygon",
        "out_fields": "OBJECTID,Source,Date_Range,MinMapUnit,Legend",
        "class_fields": [],
        "source_field": "Source",
        "vintage": "Individual source-map dates; read Date_Range per feature",
        "scale": "Varies by contributing source map; MinMapUnit is the service's minimum map-unit descriptor, not a numeric scale denominator",
        "purpose": "Map coverage and source provenance only; not habitat polygons or bay boundaries",
    },
    "unified_level_0": {
        "url": "https://gis.myfwc.com/hosting/rest/services/Projects_FWC/UnifiedReefMapProject_v2_2/MapServer/10",
        "geometry": "polygon",
        "out_fields": "OBJECTID,FIRST_Source,FIRST_Zone_,FIRST_ClassLv0,FIRST_ClassLv1,FIRST_ClassLv2,FIRST_ClassLv3,FIRST_ClassLv4",
        "class_fields": ["FIRST_ClassLv0", "FIRST_ClassLv1"],
        "source_field": "FIRST_Source",
        "vintage": "Unified Reef Map v2.2, released January 2025; component source dates vary",
        "scale": "Regional integrated map; component mapping scales vary",
        "purpose": "Broad standardized habitat classes: reef/hardbottom, seagrass, sediment, artificial, dredged/excavated",
    },
    "unified_level_1": {
        "url": "https://gis.myfwc.com/hosting/rest/services/Projects_FWC/UnifiedReefMapProject_v2_2/MapServer/7",
        "geometry": "polygon",
        "out_fields": "OBJECTID,FIRST_Source,FIRST_Zone_,FIRST_ClassLv0,FIRST_ClassLv1,FIRST_ClassLv2,FIRST_ClassLv3,FIRST_ClassLv4",
        "class_fields": ["FIRST_ClassLv1", "FIRST_ClassLv2", "FIRST_ClassLv3", "FIRST_ClassLv4"],
        "source_field": "FIRST_Source",
        "vintage": "Unified Reef Map v2.2, released January 2025; component source dates vary",
        "scale": "Regional integrated map; source-specific resolution and mapping scale vary",
        "purpose": "Detailed benthic classes including continuous/discontinuous seagrass, unconsolidated sediment, reef forms, rubble, and artificial/dredged classes",
    },
    "reef_habitat_detail": {
        "url": "https://gis.myfwc.com/hosting/rest/services/Projects_FWC/UnifiedReefMapProject_v2_2/MapServer/13",
        "geometry": "polygon",
        "out_fields": "OBJECTID,FIRST_Source,FIRST_Zone_,FIRST_ClassLv0,FIRST_ClassLv1,FIRST_ClassLv2,FIRST_ClassLv3,FIRST_ClassLv4",
        "class_fields": ["FIRST_ClassLv2", "FIRST_ClassLv3", "FIRST_ClassLv4"],
        "source_field": "FIRST_Source",
        "vintage": "Unified Reef Map v2.2, released January 2025; component source dates vary",
        "scale": "Regional integrated reef-habitat view; source-specific resolution varies",
        "purpose": "Reef-form subset/view; overlapping representation of reef classes already present in unified layers, not an independent evidence source",
    },
    "artificial_reef_deployments": {
        "url": "https://gis.myfwc.com/mapping/rest/services/Open_Data/Artificial_Reef_Locations_in_Florida/MapServer/12",
        "geometry": "point",
        "out_fields": "OBJECTID,Name,Description,DDate,Tonnage,Depth,Relief,Jurisdiction,Coast,County,MatDescrip,MatCat,DeployDate,Long_DD,Lat_DD,LocAccuracy,last_edited_date",
        "class_fields": ["MatCat", "Jurisdiction", "County"],
        "source_field": "County",
        "vintage": "Deployment records through May 7, 2026 (service item metadata)",
        "scale": "Point deployment records; positional accuracy varies and is not a reef polygon or surveyed boundary",
        "purpose": "Artificial reef deployment events; duplicate coordinates on different deployment dates may represent separate events",
    },
}

POLYGON_TYPES = {"Polygon", "MultiPolygon"}


def _walk_positions(geometry: dict[str, Any]):
    kind = geometry.get("type")
    coords = geometry.get("coordinates")
    if kind == "Point":
        yield coords
    elif kind in {"MultiPoint", "LineString"}:
        yield from coords
    elif kind in {"MultiLineString", "Polygon"}:
        for part in coords:
            yield from part
    elif kind == "MultiPolygon":
        for polygon in coords:
            for ring in polygon:
                yield from ring
    elif kind == "GeometryCollection":
        for child in geometry.get("geometries", []):
            yield from _walk_positions(child)
    else:
        raise ValueError(f"Unsupported GeoJSON geometry type: {kind!r}")


def validate_feature(feature: dict[str, Any], expected_geometry: str) -> None:
    geometry = feature.get("geometry")
    if not isinstance(geometry, dict):
        raise ValueError("Feature has no geometry")
    kind = geometry.get("type")
    if expected_geometry == "polygon" and kind not in POLYGON_TYPES:
        raise ValueError(f"Expected polygon geometry, got {kind!r}")
    if expected_geometry == "point" and kind != "Point":
        raise ValueError(f"Expected point geometry, got {kind!r}")
    positions = list(_walk_positions(geometry))
    minimum = 4 if expected_geometry == "polygon" else 1
    if len(positions) < minimum:
        raise ValueError("Feature geometry has too few coordinate positions")
    for point in positions:
        if not isinstance(point, (list, tuple)) or len(point) < 2:
            raise ValueError("Invalid coordinate pair")
        lon, lat = float(point[0]), float(point[1])
        if not (-180 <= lon <= 180 and -90 <= lat <= 90):
            raise ValueError(f"Coordinate outside EPSG:4326 bounds: {point!r}")


def _service_metadata(session: requests.Session, source: dict) -> dict:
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
        "minScale": payload.get("minScale"),
        "maxScale": payload.get("maxScale"),
        "fields": [
            {"name": field.get("name"), "type": field.get("type"), "alias": field.get("alias")}
            for field in payload.get("fields", [])
        ],
        "description": payload.get("description"),
        "copyrightText": payload.get("copyrightText"),
    }


def _query_page(session: requests.Session, source: dict, offset: int) -> dict:
    url = source["url"].rstrip("/") + "/query"
    lon0, lon1 = REGION["lon"]
    lat0, lat1 = REGION["lat"]
    params = {
        "where": "1=1",
        "geometry": f"{lon0},{lat0},{lon1},{lat1}",
        "geometryType": "esriGeometryEnvelope",
        "inSR": 4326,
        "spatialRel": "esriSpatialRelIntersects",
        "outFields": source["out_fields"],
        "returnGeometry": "true",
        "outSR": 4326,
        "f": "geojson",
        "resultOffset": offset,
        "resultRecordCount": PAGE_SIZE,
        "orderByFields": "OBJECTID ASC",
        "returnExceededLimitFeatures": "true",
    }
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
        raise RuntimeError(payload["error"])
    if not isinstance(payload.get("features"), list):
        raise RuntimeError("ArcGIS response has no GeoJSON features array")
    return payload


def extract_source(session: requests.Session, name: str, source: dict, output_dir: Path) -> dict:
    metadata = _service_metadata(session, source)
    features = []
    offset = 0
    pages = 0
    while pages < MAX_PAGES:
        payload = _query_page(session, source, offset)
        page = payload["features"]
        for feature in page:
            validate_feature(feature, source["geometry"])
        features.extend(page)
        pages += 1
        offset += len(page)
        if not page or (len(page) < PAGE_SIZE and not payload.get("exceededTransferLimit")):
            break
    else:
        raise RuntimeError(f"{name} exceeded {MAX_PAGES} pages; refusing partial output")

    source_counts, class_counts = Counter(), {field: Counter() for field in source["class_fields"]}
    for feature in features:
        props = feature.get("properties") or {}
        source_value = props.get(source["source_field"])
        source_counts[str(source_value if source_value not in (None, "") else "<missing>")] += 1
        for field in source["class_fields"]:
            value = props.get(field)
            class_counts[field][str(value if value not in (None, "") else "<missing>")] += 1

    geojson = {
        "type": "FeatureCollection",
        "name": name,
        "crs": {"type": "name", "properties": {"name": "urn:ogc:def:crs:OGC:1.3:CRS84"}},
        "features": features,
    }
    output_path = output_dir / f"{name}.geojson"
    output_path.write_text(json.dumps(geojson, separators=(",", ":"), ensure_ascii=False) + "\n", encoding="utf-8")

    return {
        "url": source["url"],
        "purpose": source["purpose"],
        "expected_geometry": source["geometry"],
        "vintage": source["vintage"],
        "scale_and_resolution": source["scale"],
        "metadata": metadata,
        "query_region": REGION,
        "query_where": "1=1 with spatialRel=esriSpatialRelIntersects against the configured WGS84 envelope",
        "output_crs": "EPSG:4326",
        "feature_count": len(features),
        "pages": pages,
        "geometry_types": dict(Counter((f.get("geometry") or {}).get("type", "<missing>") for f in features)),
        "source_counts": dict(sorted(source_counts.items())),
        "class_counts": {field: dict(sorted(counts.items())) for field, counts in class_counts.items()},
        "output_file": output_path.name,
        "validation": "all returned feature geometries and coordinates passed checks",
    }


def run(output_dir: Path) -> dict:
    output_dir.mkdir(parents=True, exist_ok=True)
    session = requests.Session()
    session.headers.update({"User-Agent": "LUPITA-FWC-South-Florida-Habitat-Audit/1.0"})
    results, errors = {}, {}
    for name, source in SOURCES.items():
        try:
            results[name] = extract_source(session, name, source, output_dir)
            print(f"{name}: {results[name]['feature_count']} features")
        except Exception as exc:
            errors[name] = f"{type(exc).__name__}: {exc}"
            print(f"ERROR {name}: {errors[name]}", file=sys.stderr)
    report = {
        "report_version": 1,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "status": "complete" if not errors else ("failed" if not results else "partial"),
        "purpose": "Research-only FWC source inventory for South Florida White Grunt survey comparison. Not production input.",
        "region": REGION,
        "sources": results,
        "errors": errors,
        "interpretation_guardrails": [
            "Source map footprints describe contributing map coverage, not bay boundaries or habitat.",
            "Unified Reef Map Level 0 and Level 1 are two classification resolutions of an integrated product, not independent observations.",
            "The reef-habitat detail layer overlaps the unified classes and must not be double-counted as independent habitat evidence.",
            "Artificial reef records are deployment-event points, not polygon boundaries or verified reef condition; FWC says most locations have not been independently confirmed.",
            "The Unified Reef Map v2.2 release date is January 2025, but source map dates, methods, scales, and resolution vary by contributor.",
            "All output geometry is returned in EPSG:4326. Source layer metadata reports WKID 6439 (NAD 1983 2011 Florida GDL Albers).",
            "No point-to-polygon match is a fish suitability score, and missing mapped coverage is unknown rather than habitat absence.",
            "No production species profiles, factors, scores, weights, gates, thresholds, or NOAA source settings are modified.",
        ],
    }
    (output_dir / "inventory-summary.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return report


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", default="artifacts/fwc-south-florida-habitat")
    args = parser.parse_args()
    report = run(Path(args.output_dir))
    print(f"Inventory status: {report['status']}; successful sources: {len(report['sources'])}; errors: {len(report['errors'])}")
    return 0 if report["sources"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

"""Research-only audit of Miami-Dade ParkFinder parks marked for fishing.

Fetches the source layer metadata and a bounded FISHING='Yes' query in both
native and WGS84 spatial references. Native ArcGIS features are preserved
verbatim in a source JSON file; the WGS84 GeoJSON is a separate transformed
representation. This does not establish site-specific fishing permission.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import sys
import time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import requests

SERVICE_URL = "https://gisweb.miamidade.gov/ArcGIS/rest/services/ParkFinder/MapServer/0"
SOURCE_URL = SERVICE_URL
SOURCE_WKID = 2236  # Current EPSG/ArcGIS WKID; legacy alias 102658 is also accepted.
LEGACY_SOURCE_WKID = 102658
SUPPORTED_SOURCE_WKIDS = {SOURCE_WKID, LEGACY_SOURCE_WKID}
OUTPUT_WKID = 4326
PAGE_SIZE = 500
MAX_PAGES = 20
TIMEOUT = (15, 60)
EXPECTED_FIELDS = {
    "OBJECTID", "ID", "NAME", "ADDRESS", "CITY", "ZIPCODE", "FISHING",
    "MunicipalCounty", "LAT", "LON", "POINT_X", "POINT_Y", "TYPE", "MNGTAGCY",
}


def _get_json(session: requests.Session, url: str, params: dict[str, Any]) -> dict:
    last_error: Exception | None = None
    for attempt in range(3):
        try:
            response = session.get(url, params=params, timeout=TIMEOUT)
            if response.status_code in {429, 500, 502, 503, 504} and attempt < 2:
                time.sleep(2 ** attempt)
                continue
            response.raise_for_status()
            payload = response.json()
            if not isinstance(payload, dict):
                raise RuntimeError("ArcGIS response must be a JSON object")
            if payload.get("error"):
                raise RuntimeError(f"ArcGIS REST error: {payload['error']}")
            return payload
        except Exception as exc:
            last_error = exc
            if attempt < 2:
                time.sleep(2 ** attempt)
    raise RuntimeError(f"Unable to retrieve ArcGIS JSON: {last_error}") from last_error


def validate_source_spatial_reference(spatial_reference: Any) -> int:
    """Accept the service's equivalent legacy/current ArcGIS WKID identifiers."""
    if not isinstance(spatial_reference, dict):
        raise RuntimeError("ParkFinder metadata is missing its source spatial reference")
    identifiers = {
        int(value)
        for value in (spatial_reference.get("wkid"), spatial_reference.get("latestWkid"))
        if value is not None
    }
    if not identifiers or not identifiers.issubset(SUPPORTED_SOURCE_WKIDS):
        raise RuntimeError(f"Unexpected source spatial reference WKID values: {sorted(identifiers)}")
    return int(spatial_reference.get("latestWkid") or spatial_reference.get("wkid"))


def fetch_metadata(session: requests.Session) -> dict[str, Any]:
    payload = _get_json(session, SERVICE_URL, {"f": "json"})
    fields = {field.get("name") for field in payload.get("fields", [])}
    missing = sorted(EXPECTED_FIELDS - fields)
    if missing:
        raise RuntimeError(f"ParkFinder layer is missing expected fields: {missing}")
    geometry_type = payload.get("geometryType")
    if geometry_type != "esriGeometryPoint":
        raise RuntimeError(f"Expected Point geometry, received {geometry_type!r}")
    spatial_reference = payload.get("extent", {}).get("spatialReference")
    native_wkid = validate_source_spatial_reference(spatial_reference)
    return {
        "name": payload.get("name"),
        "display_field": payload.get("displayField"),
        "geometry_type": geometry_type,
        "object_id_field": payload.get("objectIdField"),
        "max_record_count": payload.get("maxRecordCount"),
        "supports_pagination": payload.get("advancedQueryCapabilities", {}).get("supportsPagination"),
        "source_spatial_reference": payload.get("extent", {}).get("spatialReference"),
        "canonical_source_wkid": native_wkid,
        "fields": [
            {"name": f.get("name"), "type": f.get("type"), "alias": f.get("alias"), "domain": f.get("domain")}
            for f in payload.get("fields", [])
        ],
        "description": payload.get("description"),
        "copyright_text": payload.get("copyrightText"),
        "service_item_id": payload.get("serviceItemId"),
    }


def _query_pages(session: requests.Session, out_wkid: int, response_format: str) -> tuple[list[dict], int]:
    features: list[dict] = []
    offset = 0
    page_count = 0
    while page_count < MAX_PAGES:
        params = {
            "where": "FISHING = 'Yes'",
            "outFields": "*",
            "returnGeometry": "true",
            "outSR": out_wkid,
            "f": response_format,
            "resultOffset": offset,
            "resultRecordCount": PAGE_SIZE,
            "orderByFields": "OBJECTID ASC",
            "returnExceededLimitFeatures": "true",
        }
        payload = _get_json(session, SERVICE_URL.rstrip("/") + "/query", params)
        page = payload.get("features")
        if not isinstance(page, list):
            raise RuntimeError(f"ArcGIS {response_format} query did not return a features array")
        features.extend(page)
        page_count += 1
        offset += len(page)
        if not page or (len(page) < PAGE_SIZE and not payload.get("exceededTransferLimit")):
            return features, page_count
    raise RuntimeError(f"ParkFinder query exceeded {MAX_PAGES} pages; refusing partial output")



def query_fishing_attribute_distribution(session: requests.Session) -> dict[str, Any]:
    """Read-only, unfiltered count and complete FISHING-value distribution."""
    query_url = SERVICE_URL.rstrip("/") + "/query"
    count_payload = _get_json(session, query_url, {
        "where": "1=1",
        "returnCountOnly": "true",
        "returnGeometry": "false",
        "f": "json",
    })
    total_count = count_payload.get("count")
    if not isinstance(total_count, int) or total_count < 0:
        raise RuntimeError("ParkFinder unfiltered count query returned an invalid count")

    records: list[dict[str, Any]] = []
    seen_ids: set[int] = set()
    offset = 0
    page_count = 0
    while page_count < MAX_PAGES:
        payload = _get_json(session, query_url, {
            "where": "1=1",
            "outFields": "OBJECTID,FISHING",
            "returnGeometry": "false",
            "f": "json",
            "resultOffset": offset,
            "resultRecordCount": PAGE_SIZE,
            "orderByFields": "OBJECTID ASC",
            "returnExceededLimitFeatures": "true",
        })
        page = payload.get("features")
        if not isinstance(page, list):
            raise RuntimeError("ParkFinder unfiltered attribute query did not return a features array")
        for feature in page:
            attributes = feature.get("attributes") if isinstance(feature, dict) else None
            if not isinstance(attributes, dict) or attributes.get("OBJECTID") is None:
                raise RuntimeError("ParkFinder unfiltered query returned a record without OBJECTID")
            object_id = int(attributes["OBJECTID"])
            if object_id in seen_ids:
                raise RuntimeError(f"Duplicate OBJECTID {object_id} in unfiltered ParkFinder pages")
            seen_ids.add(object_id)
            records.append({"OBJECTID": object_id, "FISHING": attributes.get("FISHING")})
        page_count += 1
        offset += len(page)
        if not page:
            break
        if len(page) < PAGE_SIZE and not payload.get("exceededTransferLimit"):
            break
    else:
        raise RuntimeError(f"ParkFinder unfiltered query exceeded {MAX_PAGES} pages; refusing partial output")

    if len(records) != total_count:
        raise RuntimeError(
            f"ParkFinder unfiltered query incomplete: count endpoint={total_count}, "
            f"extracted records={len(records)}"
        )

    raw_counts: Counter[str] = Counter()
    normalized_counts: Counter[str] = Counter()
    for record in records:
        value = record["FISHING"]
        if value is None:
            raw_key = "<null>"
            normalized_counts["unknown"] += 1
        else:
            raw_value = str(value)
            raw_key = raw_value if raw_value.strip() else "<blank>"
            normalized = raw_value.strip().casefold()
            if normalized == "yes":
                normalized_counts["yes"] += 1
            elif normalized == "no":
                normalized_counts["no"] += 1
            elif not normalized:
                normalized_counts["unknown"] += 1
            else:
                normalized_counts["other"] += 1
        raw_counts[raw_key] += 1

    return {
        "status": "complete",
        "where": "1=1",
        "count_endpoint_total": total_count,
        "extracted_record_count": len(records),
        "page_count": page_count,
        "unique_objectids": len(seen_ids),
        "count_matches_extracted_records": len(records) == total_count,
        "raw_fishing_value_counts": dict(sorted(raw_counts.items())),
        "normalized_fishing_value_counts": {
            key: normalized_counts.get(key, 0) for key in ("yes", "no", "unknown", "other")
        },
        "records": records,
    }


def _object_id(feature: dict[str, Any]) -> int:
    props = feature.get("attributes") if "attributes" in feature else feature.get("properties")
    if not isinstance(props, dict) or props.get("OBJECTID") is None:
        raise ValueError("Feature is missing source OBJECTID")
    return int(props["OBJECTID"])


def validate_native_feature(feature: dict[str, Any]) -> None:
    if not isinstance(feature.get("attributes"), dict):
        raise ValueError("Native feature must preserve ArcGIS attributes")
    geometry = feature.get("geometry")
    if not isinstance(geometry, dict) or geometry.get("x") is None or geometry.get("y") is None:
        raise ValueError("Native feature must preserve ArcGIS point x/y geometry")
    x, y = float(geometry["x"]), float(geometry["y"])
    if not (math.isfinite(x) and math.isfinite(y)):
        raise ValueError("Native point coordinates must be finite")
    if str(feature["attributes"].get("FISHING", "")).strip().lower() != "yes":
        raise ValueError("Query returned a feature not marked FISHING=Yes")


def validate_geojson_feature(feature: dict[str, Any]) -> None:
    if feature.get("type") != "Feature":
        raise ValueError("Expected GeoJSON Feature")
    geometry = feature.get("geometry")
    if not isinstance(geometry, dict) or geometry.get("type") != "Point":
        raise ValueError("Expected GeoJSON Point geometry")
    coords = geometry.get("coordinates")
    if not isinstance(coords, list) or len(coords) < 2:
        raise ValueError("Invalid GeoJSON Point coordinates")
    lon, lat = float(coords[0]), float(coords[1])
    if not (math.isfinite(lon) and math.isfinite(lat) and -180 <= lon <= 180 and -90 <= lat <= 90):
        raise ValueError("GeoJSON coordinates are not valid WGS84 longitude/latitude")
    if str((feature.get("properties") or {}).get("FISHING", "")).strip().lower() != "yes":
        raise ValueError("GeoJSON query returned a feature not marked FISHING=Yes")


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def run(output_dir: Path, session: requests.Session | None = None) -> dict[str, Any]:
    output_dir.mkdir(parents=True, exist_ok=True)
    session = session or requests.Session()
    session.headers.update({"User-Agent": "LUPITA-Miami-Dade-ParkFinder-audit/1.0"})
    metadata = fetch_metadata(session)
    fishing_distribution = query_fishing_attribute_distribution(session)
    native_features, native_pages = _query_pages(session, SOURCE_WKID, "json")
    geojson_features, geojson_pages = _query_pages(session, OUTPUT_WKID, "geojson")

    for feature in native_features:
        validate_native_feature(feature)
    for feature in geojson_features:
        validate_geojson_feature(feature)

    native_ids = [_object_id(feature) for feature in native_features]
    geojson_ids = [_object_id(feature) for feature in geojson_features]
    if len(native_ids) != len(set(native_ids)) or len(geojson_ids) != len(set(geojson_ids)):
        raise RuntimeError("Duplicate OBJECTID values returned across query pages")
    if set(native_ids) != set(geojson_ids):
        raise RuntimeError("Native and WGS84 queries returned different OBJECTID sets")

    native_by_id = {_object_id(feature): feature for feature in native_features}
    geojson_by_id = {_object_id(feature): feature for feature in geojson_features}
    ordered_ids = sorted(native_by_id)
    if ordered_ids != sorted(geojson_by_id):
        raise RuntimeError("Source feature identity mismatch after ordering")

    distribution_path = output_dir / "miami_dade_parkfinder_fishing_attribute_distribution.json"
    distribution_document = {
        "source_url": SOURCE_URL,
        "retrieved_at_utc": datetime.now(timezone.utc).isoformat(),
        "query": {"where": "1=1", "outFields": "OBJECTID,FISHING", "returnGeometry": False},
        **{key: value for key, value in fishing_distribution.items() if key != "records"},
        "records": fishing_distribution["records"],
        "source_field_domain": next(
            (field.get("domain") for field in metadata["fields"] if field.get("name") == "FISHING"),
            None,
        ),
    }
    distribution_path.write_text(
        json.dumps(distribution_document, indent=2, ensure_ascii=False) + "\\n", encoding="utf-8"
    )

    native_document = {
        "source_url": SOURCE_URL,
        "retrieved_at_utc": datetime.now(timezone.utc).isoformat(),
        "source_spatial_reference": metadata["source_spatial_reference"],
        "query": {"where": "FISHING = 'Yes'", "outFields": "*", "outSR": SOURCE_WKID, "f": "json"},
        "features": [native_by_id[i] for i in ordered_ids],
    }
    geojson_document = {
        "type": "FeatureCollection",
        "name": "miami_dade_parkfinder_fishing_yes_research",
        "features": [geojson_by_id[i] for i in ordered_ids],
    }

    native_path = output_dir / "miami_dade_parkfinder_fishing_yes_source.json"
    geojson_path = output_dir / "miami_dade_parkfinder_fishing_yes.geojson"
    native_path.write_text(json.dumps(native_document, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    geojson_path.write_text(json.dumps(geojson_document, separators=(",", ":"), ensure_ascii=False) + "\n", encoding="utf-8")

    county_counts = Counter(
        str((feature.get("attributes") or {}).get("MunicipalCounty") or "<missing>")
        for feature in native_features
    )
    summary = {
        "report_version": 1,
        "status": "complete",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "publisher": "Miami-Dade County",
        "source_url": SOURCE_URL,
        "source_metadata": metadata,
        "query": {
            "where": "FISHING = 'Yes'",
            "out_fields": "*",
            "native_output_wkid": SOURCE_WKID,
            "derived_geojson_output_wkid": OUTPUT_WKID,
            "page_size": PAGE_SIZE,
        },
        "feature_count": len(native_features),
        "unfiltered_fishing_attribute_distribution": {
            key: value for key, value in fishing_distribution.items() if key != "records"
        },
        "unfiltered_distribution_file": distribution_path.name,
        "unfiltered_distribution_sha256": _sha256(distribution_path),
        "native_page_count": native_pages,
        "wgs84_page_count": geojson_pages,
        "source_objectids_unique": True,
        "native_and_wgs84_objectid_sets_match": True,
        "county_or_municipal_class_counts": dict(sorted(county_counts.items())),
        "native_source_file": native_path.name,
        "native_source_sha256": _sha256(native_path),
        "wgs84_geojson_file": geojson_path.name,
        "wgs84_geojson_sha256": _sha256(geojson_path),
        "interpretation_limits": [
            "FISHING=Yes is a source park amenity attribute, not a current site-specific legal permission determination.",
            "Park point geometry is not a surveyed shoreline, pier footprint or exact casting position.",
            "The native ArcGIS features and native spatial reference are preserved separately from the server-transformed WGS84 GeoJSON.",
            "No source record is merged with FWC or DEP records by proximity or name.",
            "No species presence, abundance, catch rate, habitat suitability or fishing prediction is inferred.",
            "All records are research-only and production-ineligible pending independent access, permission, operating-status, restriction and ecological review.",
        ],
        "production_input": False,
        "data_branch_export": False,
    }
    (output_dir / "miami-dade-parkfinder-audit-summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return summary


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", default="artifacts/coastal-access-research")
    args = parser.parse_args()
    try:
        report = run(Path(args.output_dir))
    except Exception as exc:
        print(f"Miami-Dade ParkFinder audit failed: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1
    print(f"Miami-Dade ParkFinder audit status={report['status']}; features={report['feature_count']}; native/WGS84 IDs matched")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

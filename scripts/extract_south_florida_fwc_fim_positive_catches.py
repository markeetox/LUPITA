"""Extract bounded South Florida FWC/FWRI inshore FIM positive-catch survey records.

This is a source-preserving, research-only spatial extract. The FWC public layer
contains positive-catch species records only; missing rows are not absences.
Survey locations are not beaches, public access points, or recreational catch
reports. No production model inputs or predictions are changed.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
import time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import requests

SERVICE_URL = (
    "https://gis.myfwc.com/hosting/rest/services/Open_Data/"
    "Inshore_Saltwater_FIM_Stratified_Random_Sampling/MapServer"
)
REGION = {
    "name": "South Florida coastal and estuarine pilot envelope",
    "west": -82.0,
    "south": 24.4,
    "east": -79.7,
    "north": 27.3,
}
PAGE_SIZE_CAP = 2000
MAX_FEATURES = 100_000
TIMEOUT = (15, 90)
REQUIRED_FIELDS = {
    "OBJECTID", "Scientificname", "Commonname", "Reference",
    "Sampling_Date", "Latitude", "Longitude", "Gear", "TotalNum",
}


def request_json(session: requests.Session, url: str, params: dict[str, Any]) -> dict[str, Any]:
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
                raise RuntimeError(f"Expected JSON object from {url}")
            if payload.get("error"):
                raise RuntimeError(f"FWC ArcGIS error from {url}: {payload['error']}")
            return payload
        except Exception as exc:
            last_error = exc
            if attempt < 2:
                time.sleep(2 ** attempt)
    raise RuntimeError(f"FWC ArcGIS request failed: {last_error}") from last_error


def fetch_layer_metadata(session: requests.Session) -> tuple[int, dict[str, Any]]:
    service = request_json(session, SERVICE_URL, {"f": "json"})
    layers = service.get("layers") or []
    if not layers:
        raise RuntimeError("FWC FIM service does not advertise a feature layer")
    layer_id = int(layers[0]["id"])
    layer_url = f"{SERVICE_URL}/{layer_id}"
    metadata = request_json(session, layer_url, {"f": "json"})
    fields = {field.get("name") for field in metadata.get("fields", [])}
    missing = sorted(REQUIRED_FIELDS - fields)
    if missing:
        raise RuntimeError(f"FWC FIM layer is missing required fields: {missing}")
    if metadata.get("geometryType") != "esriGeometryPoint":
        raise RuntimeError("FWC FIM layer geometry is not Point")
    return layer_id, metadata


def query_params() -> dict[str, Any]:
    return {
        "where": "1=1",
        "geometry": f"{REGION['west']},{REGION['south']},{REGION['east']},{REGION['north']}",
        "geometryType": "esriGeometryEnvelope",
        "inSR": 4326,
        "spatialRel": "esriSpatialRelIntersects",
    }


def validate_feature(feature: dict[str, Any]) -> None:
    attrs = feature.get("attributes")
    geometry = feature.get("geometry")
    if not isinstance(attrs, dict) or attrs.get("OBJECTID") is None:
        raise ValueError("FWC FIM feature is missing source OBJECTID")
    if not isinstance(geometry, dict):
        raise ValueError(f"FWC FIM feature {attrs.get('OBJECTID')} is missing geometry")
    x, y = geometry.get("x"), geometry.get("y")
    if (
        not isinstance(x, (int, float)) or isinstance(x, bool)
        or not isinstance(y, (int, float)) or isinstance(y, bool)
        or not math.isfinite(x) or not math.isfinite(y)
        or not -180 <= x <= 180 or not -90 <= y <= 90
    ):
        raise ValueError(f"FWC FIM feature {attrs.get('OBJECTID')} has invalid WGS84 coordinates")
    if not (REGION["west"] <= x <= REGION["east"] and REGION["south"] <= y <= REGION["north"]):
        raise ValueError(f"FWC FIM feature {attrs.get('OBJECTID')} falls outside the requested envelope")
    for field, coordinate in (("Longitude", x), ("Latitude", y)):
        source_value = attrs.get(field)
        if source_value not in (None, ""):
            try:
                if abs(float(source_value) - float(coordinate)) > 0.001:
                    raise ValueError(
                        f"FWC FIM feature {attrs.get('OBJECTID')} geometry disagrees with {field}"
                    )
            except (TypeError, ValueError) as exc:
                if isinstance(exc, ValueError) and "disagrees" in str(exc):
                    raise
                raise ValueError(
                    f"FWC FIM feature {attrs.get('OBJECTID')} has invalid {field}"
                ) from exc


def fetch_features(
    session: requests.Session, layer_url: str, metadata: dict[str, Any]
) -> tuple[list[dict[str, Any]], int, int]:
    params = query_params()
    count_payload = request_json(session, f"{layer_url}/query", {
        **params, "returnCountOnly": "true", "f": "json",
    })
    expected_count = int(count_payload.get("count", -1))
    if expected_count < 0:
        raise RuntimeError("FWC FIM count query did not return a valid count")
    if expected_count > MAX_FEATURES:
        raise RuntimeError(
            f"FWC FIM South Florida query returned {expected_count} records, "
            f"above the {MAX_FEATURES} safety cap"
        )

    page_size = min(int(metadata.get("maxRecordCount") or 1000), PAGE_SIZE_CAP)
    offset = 0
    page_count = 0
    features: list[dict[str, Any]] = []
    seen_ids: set[str] = set()
    while True:
        page = request_json(session, f"{layer_url}/query", {
            **params,
            "outFields": "*",
            "returnGeometry": "true",
            "outSR": 4326,
            "resultOffset": offset,
            "resultRecordCount": page_size,
            "orderByFields": (metadata.get("objectIdField") or "OBJECTID") + " ASC",
            "f": "json",
        })
        batch = page.get("features")
        if not isinstance(batch, list):
            raise RuntimeError("FWC FIM query page did not contain a features array")
        page_count += 1
        for feature in batch:
            validate_feature(feature)
            oid = str(feature["attributes"]["OBJECTID"])
            if oid in seen_ids:
                raise RuntimeError(f"FWC FIM pagination repeated OBJECTID {oid}")
            seen_ids.add(oid)
            features.append(feature)
        offset += len(batch)
        if len(features) > MAX_FEATURES:
            raise RuntimeError(f"FWC FIM extraction exceeded safety cap {MAX_FEATURES}")
        if not batch or (len(batch) < page_size and not page.get("exceededTransferLimit", False)):
            break
        if page_count > (MAX_FEATURES // max(page_size, 1)) + 2:
            raise RuntimeError("FWC FIM pagination exceeded safety page limit")

    if len(features) != expected_count:
        raise RuntimeError(
            f"FWC FIM count mismatch: service reported {expected_count}, retrieved {len(features)}"
        )
    return features, expected_count, page_count


def date_label(value: Any) -> str | None:
    if value in (None, ""):
        return None
    if isinstance(value, (int, float)) or (isinstance(value, str) and value.isdigit()):
        numeric = int(value)
        # ArcGIS Date fields are Unix epoch milliseconds.
        return datetime.fromtimestamp(numeric / 1000, tz=timezone.utc).date().isoformat()
    return str(value)


def run(output_dir: Path, session: requests.Session | None = None) -> dict[str, Any]:
    output_dir.mkdir(parents=True, exist_ok=True)
    session = session or requests.Session()
    session.headers.update({"User-Agent": "LUPITA-FWC-FIM-South-Florida-positive-catch-research/1.0"})
    layer_id, metadata = fetch_layer_metadata(session)
    layer_url = f"{SERVICE_URL}/{layer_id}"
    features, expected_count, page_count = fetch_features(session, layer_url, metadata)

    geojson_features = []
    scientific_counts: Counter[str] = Counter()
    common_counts: Counter[str] = Counter()
    gear_counts: Counter[str] = Counter()
    date_values: list[str] = []
    total_num_sum = 0.0
    total_num_valid = 0
    total_num_zero = 0
    total_num_negative = 0
    total_num_missing = 0

    for feature in features:
        attrs = feature["attributes"]
        geometry = feature["geometry"]
        props = dict(attrs)
        geojson_features.append({
            "type": "Feature",
            "id": attrs["OBJECTID"],
            "geometry": {"type": "Point", "coordinates": [geometry["x"], geometry["y"]]},
            "properties": props,
        })
        scientific_counts[str(attrs.get("Scientificname") or "<missing>")] += 1
        common_counts[str(attrs.get("Commonname") or "<missing>")] += 1
        gear_counts[str(attrs.get("Gear") or "<missing>")] += 1
        label = date_label(attrs.get("Sampling_Date"))
        if label:
            date_values.append(label)
        raw_total = attrs.get("TotalNum")
        try:
            number = float(raw_total)
            if math.isfinite(number):
                total_num_sum += number
                total_num_valid += 1
                if number == 0:
                    total_num_zero += 1
                elif number < 0:
                    total_num_negative += 1
            else:
                total_num_missing += 1
        except (TypeError, ValueError):
            total_num_missing += 1

    geojson = {
        "type": "FeatureCollection",
        "name": "fwc_fim_south_florida_positive_catch_survey_records",
        "source": {
            "publisher": "Florida Fish and Wildlife Conservation Commission, Fish and Wildlife Research Institute",
            "service_url": SERVICE_URL,
            "layer_url": layer_url,
            "layer_name": metadata.get("name"),
            "layer_id": layer_id,
            "source_object_id_field": metadata.get("objectIdField"),
            "source_spatial_reference": metadata.get("spatialReference"),
            "source_definition_expression": metadata.get("definitionExpression"),
            "retrieved_at_utc": datetime.now(timezone.utc).isoformat(),
            "query_region": REGION,
            "source_layer_description": metadata.get("description"),
            "source_credit": metadata.get("copyrightText"),
            "interpretation_limits": [
                "The FWC public GIS layer is a positive-catch species-record export; it does not provide the complete survey denominator or zero-catch deployments.",
                "Missing species records are not non-detections or evidence of absence.",
                "These are fisheries-independent survey records at FIM sampling locations, not recreational catch reports, public fishing access points, or exact beach casting positions.",
                "Survey gear, sampling design, spatial coverage and date must be considered when interpreting the observations.",
                "Source point geometry identifies the FWC survey location; it is not a shoreline or beach boundary.",
                "TotalNum and size fields are preserved as reported; no catch-rate or abundance normalization is performed by this extract.",
                "Research-only; not a production model input or prediction layer."
            ]
        },
        "features": geojson_features,
    }
    geojson_path = output_dir / "fwc_fim_south_florida_positive_catches.geojson"
    geojson_path.write_text(json.dumps(geojson, separators=(",", ":"), ensure_ascii=False) + "\n", encoding="utf-8")

    summary = {
        "schema_version": 1,
        "status": "complete",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "publisher": "Florida Fish and Wildlife Conservation Commission, Fish and Wildlife Research Institute",
        "service_url": SERVICE_URL,
        "layer_url": layer_url,
        "layer_name": metadata.get("name"),
        "layer_id": layer_id,
        "source_object_id_field": metadata.get("objectIdField"),
        "source_geometry_type": metadata.get("geometryType"),
        "source_spatial_reference": metadata.get("spatialReference"),
        "source_definition_expression": metadata.get("definitionExpression"),
        "positive_catch_only_basis": "FWC FGDC metadata audit documented the public GIS extract as positive-catch-only (CNT > 0); no zero-catch denominator is included.",
        "query_region": REGION,
        "query": {
            **query_params(),
            "out_spatial_reference": 4326,
            "where": "1=1",
            "count_endpoint_matched": True,
            "page_size": min(int(metadata.get("maxRecordCount") or 1000), PAGE_SIZE_CAP),
        },
        "expected_feature_count": expected_count,
        "retrieved_feature_count": len(features),
        "page_count": page_count,
        "unique_source_objectids": len({str(f["attributes"]["OBJECTID"]) for f in features}),
        "species_record_counts": dict(sorted(scientific_counts.items())),
        "common_name_record_counts": dict(sorted(common_counts.items())),
        "gear_record_counts": dict(sorted(gear_counts.items())),
        "sampling_date_min": min(date_values) if date_values else None,
        "sampling_date_max": max(date_values) if date_values else None,
        "total_num_sum_unadjusted": round(total_num_sum, 6),
        "total_num_valid_records": total_num_valid,
        "total_num_zero_records": total_num_zero,
        "total_num_negative_records": total_num_negative,
        "total_num_missing_or_invalid_records": total_num_missing,
        "source_positive_catch_only": True,
        "absence_inference_permitted": False,
        "production_eligible": False,
        "production_change": False,
        "data_branch_export": False,
        "output_file": geojson_path.name,
        "interpretation_limits": geojson["source"]["interpretation_limits"],
    }
    summary_path = output_dir / "fwc_fim_south_florida_summary.json"
    summary_path.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return summary


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", default="artifacts/fwc-fim-south-florida")
    args = parser.parse_args()
    try:
        summary = run(Path(args.output_dir))
    except Exception as exc:
        print(f"FWC FIM South Florida extract failed: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1
    print(
        f"FWC FIM South Florida positive-catch records: "
        f"{summary['retrieved_feature_count']} features across {summary['page_count']} pages; "
        f"{len(summary['species_record_counts'])} species; research-only"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

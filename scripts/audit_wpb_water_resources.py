"""Read-only public-access/schema diagnostic for West Palm Beach Water Resources."""
from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import requests

SERVICE_URL = "https://wpbgisportal.wpb.org/server/rest/services/Watershed/Water_Resources/FeatureServer/0"
TIMEOUT = (15, 45)
SAMPLE_SIZE = 5
EXPECTED_FIELDS = {"OBJECTID", "name", "type", "fishing", "fishpier", "waterbody"}


def _get_json(session: requests.Session, url: str, params: dict[str, Any]) -> dict[str, Any]:
    response = session.get(url, params=params, timeout=TIMEOUT)
    response.raise_for_status()
    payload = response.json()
    if not isinstance(payload, dict):
        raise RuntimeError("West Palm Beach ArcGIS response must be a JSON object")
    if payload.get("error"):
        raise RuntimeError(f"West Palm Beach ArcGIS REST error: {payload['error']}")
    return payload


def run(output_dir: Path, session: requests.Session | None = None) -> dict[str, Any]:
    session = session or requests.Session()
    session.headers.update({"User-Agent": "LUPITA-WPB-Water-Resources-audit/1.0"})
    metadata = _get_json(session, SERVICE_URL, {"f": "json"})

    if metadata.get("geometryType") != "esriGeometryPoint":
        raise RuntimeError(f"Expected Point geometry, received {metadata.get('geometryType')!r}")
    spatial_reference = metadata.get("extent", {}).get("spatialReference", {})
    identifiers = {
        int(value)
        for value in (spatial_reference.get("wkid"), spatial_reference.get("latestWkid"))
        if value is not None
    }
    if not identifiers or identifiers != {2881}:
        raise RuntimeError(f"Unexpected West Palm Beach source WKID values: {sorted(identifiers)}")
    wkid = 2881

    fields = metadata.get("fields")
    if not isinstance(fields, list):
        raise RuntimeError("West Palm Beach layer metadata has no fields array")
    field_names = {field.get("name") for field in fields}
    missing = sorted(EXPECTED_FIELDS - field_names)
    if missing:
        raise RuntimeError(f"West Palm Beach layer is missing expected fields: {missing}")

    query_url = SERVICE_URL.rstrip("/") + "/query"
    count_payload = _get_json(session, query_url, {
        "where": "1=1",
        "returnCountOnly": "true",
        "returnGeometry": "false",
        "f": "json",
    })
    total_count = count_payload.get("count")
    if not isinstance(total_count, int) or total_count < 0:
        raise RuntimeError("West Palm Beach count query returned an invalid count")

    sample_payload = _get_json(session, query_url, {
        "where": "1=1",
        "outFields": "OBJECTID,name,type,fishing,fishpier,waterbody",
        "returnGeometry": "false",
        "resultOffset": 0,
        "resultRecordCount": SAMPLE_SIZE,
        "orderByFields": "OBJECTID ASC",
        "f": "json",
    })
    features = sample_payload.get("features")
    if not isinstance(features, list):
        raise RuntimeError("West Palm Beach sample query did not return a features array")
    sample = []
    ids = set()
    for feature in features:
        attrs = feature.get("attributes") if isinstance(feature, dict) else None
        if not isinstance(attrs, dict) or attrs.get("OBJECTID") is None:
            raise RuntimeError("West Palm Beach sample contains a record without OBJECTID")
        object_id = int(attrs["OBJECTID"])
        if object_id in ids:
            raise RuntimeError(f"Duplicate OBJECTID in West Palm Beach sample: {object_id}")
        ids.add(object_id)
        sample.append(attrs)
    if len(sample) != min(total_count, SAMPLE_SIZE):
        raise RuntimeError(
            f"West Palm Beach sample incomplete: expected {min(total_count, SAMPLE_SIZE)}, got {len(sample)}"
        )

    renderer = metadata.get("drawingInfo", {}).get("renderer", {})
    type_values = renderer.get("uniqueValueInfos", []) if isinstance(renderer, dict) else []
    report = {
        "status": "complete",
        "publisher": "City of West Palm Beach",
        "source_url": SERVICE_URL,
        "retrieved_at_utc": datetime.now(timezone.utc).isoformat(),
        "public_query_access": True,
        "layer_name": metadata.get("name"),
        "display_field": metadata.get("displayField"),
        "geometry_type": metadata.get("geometryType"),
        "source_spatial_reference": spatial_reference,
        "max_record_count": metadata.get("maxRecordCount"),
        "supports_pagination": metadata.get("advancedQueryCapabilities", {}).get("supportsPagination"),
        "supports_statistics": metadata.get("advancedQueryCapabilities", {}).get("supportsStatistics"),
        "fields": fields,
        "renderer_type_field": renderer.get("field1") if isinstance(renderer, dict) else None,
        "renderer_type_values": [
            {"value": item.get("value"), "label": item.get("label")}
            for item in type_values if isinstance(item, dict)
        ],
        "unfiltered_count": total_count,
        "sample_query": {
            "where": "1=1",
            "out_fields": "OBJECTID,name,type,fishing,fishpier,waterbody",
            "return_geometry": False,
            "sample_size": len(sample),
        },
        "sample_records": sample,
        "source_purpose": "City parks with fishing access or boat launches, intended as reference for the Water Resource Locator web map.",
        "source_update_frequency": "Not on an update workflow, according to layer metadata.",
        "interpretation_limits": [
            "The Fishing Allowed attribute is source information, not an independent current legal-permission verification.",
            "Fishing Site, Boat Launch and Marina are distinct facility categories and must not be conflated.",
            "Point geometry is a park/resource reference, not a surveyed shoreline, pier footprint or casting position.",
            "The sample is diagnostic only; this run does not perform full extraction, normalize records, or merge with other sources.",
            "No fish presence, abundance, catch rate, habitat suitability or fishing prediction is inferred.",
        ],
        "full_extraction_performed": False,
        "production_input": False,
        "data_branch_export": False,
    }
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "wpb-water-resources-access-diagnostic.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", default="artifacts/coastal-access-research")
    args = parser.parse_args()
    try:
        report = run(Path(args.output_dir))
    except Exception as exc:
        print(f"West Palm Beach Water Resources audit failed: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1
    print(
        "West Palm Beach Water Resources diagnostic "
        f"status={report['status']}; count={report['unfiltered_count']}; "
        f"sample={len(report['sample_records'])}; public query confirmed"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

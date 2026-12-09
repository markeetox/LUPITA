"""Build a source-preserving, research-only coastal structure/access inventory.

This is a bulk ingestion/normalization layer, not a production fishing-location
publisher. Source features and their attributes are copied intact. Records from
different publishers remain separate, even when their points overlap.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

SOURCE_CONFIG = {
    "fwc_structures": {
        "path_arg": "fwc",
        "publisher": "Florida Fish and Wildlife Conservation Commission",
        "source_url": "https://services2.arcgis.com/z6TmTIyYXEYhuNM0/arcgis/rest/services/Fishing_Piers_Jetties_and_Bridges_Public/FeatureServer/0",
        "id_field": "FID",
        "role": "fishing_structure_inventory",
        "name_fields": ("Name",),
        "county_fields": ("County",),
        "type_fields": ("Pier_Jetty",),
        "address_fields": ("Address",),
    },
    "dep_public_access": {
        "path_arg": "dep_access",
        "publisher": "Florida Department of Environmental Protection",
        "source_url": "https://ca.dep.state.fl.us/arcgis/rest/services/External_Services/ORP_APP/MapServer/1",
        "id_field": "OBJECTID",
        "role": "public_access_reference",
        "name_fields": ("ACCESS_NAME", "BEACH_OR_CITY_NAME"),
        "county_fields": ("COUNTY",),
        "type_fields": (),
        "address_fields": ("LOCATION_ADDRESS",),
    },
    "dep_inlet_management": {
        "path_arg": "dep_inlets",
        "publisher": "Florida Department of Environmental Protection",
        "source_url": "https://ca.dep.state.fl.us/arcgis/rest/services/OpenData/COASTAL_ENV_PERM/MapServer/7",
        "id_field": "OBJECTID",
        "role": "inlet_management_reference",
        "name_fields": ("INLET_NAME", "SBMP_INLET_NAME"),
        "county_fields": ("COUNTY",),
        "type_fields": (),
        "address_fields": (),
    },
}


def _first_source_value(properties: dict[str, Any], fields: tuple[str, ...]) -> Any:
    for field in fields:
        value = properties.get(field)
        if value is not None and (not isinstance(value, str) or value.strip()):
            return value
    return None


def _load_feature_collection(path: Path) -> tuple[dict[str, Any], list[dict[str, Any]], bytes]:
    raw = path.read_bytes()
    try:
        payload = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise ValueError(f"{path} is not valid JSON: {exc}") from exc
    if not isinstance(payload, dict) or payload.get("type") != "FeatureCollection":
        raise ValueError(f"{path} must be a GeoJSON FeatureCollection")
    features = payload.get("features")
    if not isinstance(features, list):
        raise ValueError(f"{path} must contain a features array")
    return payload, features, raw


def _validate_feature(feature: dict[str, Any], source_key: str, id_field: str) -> tuple[str, float, float]:
    if not isinstance(feature, dict) or feature.get("type") != "Feature":
        raise ValueError(f"{source_key}: expected GeoJSON Feature")
    properties = feature.get("properties")
    if not isinstance(properties, dict):
        raise ValueError(f"{source_key}: feature properties must be an object")
    source_id = properties.get(id_field)
    if source_id is None or str(source_id).strip() == "":
        raise ValueError(f"{source_key}: missing source identifier {id_field}")
    geometry = feature.get("geometry")
    if not isinstance(geometry, dict) or geometry.get("type") != "Point":
        raise ValueError(f"{source_key}:{source_id}: expected Point geometry")
    coordinates = geometry.get("coordinates")
    if not isinstance(coordinates, list) or len(coordinates) < 2:
        raise ValueError(f"{source_key}:{source_id}: invalid Point coordinates")
    lon, lat = coordinates[:2]
    if (not isinstance(lon, (int, float)) or isinstance(lon, bool)
            or not isinstance(lat, (int, float)) or isinstance(lat, bool)
            or not math.isfinite(lon) or not math.isfinite(lat)
            or not -180 <= lon <= 180 or not -90 <= lat <= 90):
        raise ValueError(f"{source_key}:{source_id}: coordinates are not valid WGS84")
    return str(source_id), float(lon), float(lat)


def _verification(role: str) -> dict[str, Any]:
    if role == "fishing_structure_inventory":
        return {
            "site_identity": "official_source_record_present_not_independently_resolved",
            "public_access": "unknown",
            "fishing_permission": "unknown_pending_current_authority_check",
            "operating_status": "unverified_current_conditions",
            "restrictions_and_closures": "not_reviewed",
            "species_presence_and_catch_evidence": "not_assessed",
            "production_eligible": False,
        }
    if role == "public_access_reference":
        return {
            "public_access": "source_reference_only_not_currently_verified",
            "fishing_permission": "unknown",
            "operating_status": "unverified_current_conditions",
            "species_presence_and_catch_evidence": "not_assessed",
            "production_eligible": False,
        }
    return {
        "management_reference": "official_inlet_management_point_only",
        "public_access": "unknown",
        "fishing_permission": "unknown",
        "species_presence_and_catch_evidence": "not_assessed",
        "production_eligible": False,
    }


def build_inventory(input_paths: dict[str, Path]) -> dict[str, Any]:
    records: list[dict[str, Any]] = []
    source_manifest: list[dict[str, Any]] = []
    seen_record_ids: set[str] = set()
    exact_coordinate_groups: dict[tuple[str, float, float], list[str]] = defaultdict(list)
    source_counts: Counter[str] = Counter()
    role_counts: Counter[str] = Counter()

    for source_key, config in SOURCE_CONFIG.items():
        path = input_paths.get(source_key)
        if path is None:
            continue
        payload, features, raw = _load_feature_collection(path)
        source_ids: set[str] = set()
        source_records = []
        for feature in features:
            source_id, lon, lat = _validate_feature(feature, source_key, config["id_field"])
            if source_id in source_ids:
                raise ValueError(f"{source_key}: duplicate {config['id_field']} {source_id}")
            source_ids.add(source_id)
            record_id = f"{source_key}:{source_id}"
            if record_id in seen_record_ids:
                raise ValueError(f"Duplicate namespaced record ID: {record_id}")
            seen_record_ids.add(record_id)
            properties = feature["properties"]
            name = _first_source_value(properties, config["name_fields"])
            county = _first_source_value(properties, config["county_fields"])
            structure_type = _first_source_value(properties, config["type_fields"])
            address = _first_source_value(properties, config["address_fields"])
            flags = []
            if name is None:
                flags.append("source_name_missing")
            if county is None:
                flags.append("source_county_missing")
            if address is None and config["address_fields"]:
                flags.append("source_address_missing")
            if config["role"] == "fishing_structure_inventory" and not properties.get("Managing_E"):
                flags.append("source_managing_entity_missing")
            record = {
                "record_id": record_id,
                "record_role": config["role"],
                "display_name_source_value": name,
                "county_source_value": county,
                "structure_type_source_value": structure_type,
                "address_source_value": address,
                "coordinates_wgs84_source_geometry": [lon, lat],
                "source": {
                    "source_key": source_key,
                    "publisher": config["publisher"],
                    "source_url": config["source_url"],
                    "source_id_field": config["id_field"],
                    "source_id": properties[config["id_field"]],
                    "feature_collection_name": payload.get("name"),
                    "feature_id": feature.get("id"),
                },
                "source_feature": feature,
                "review_flags": flags,
                "verification": _verification(config["role"]),
            }
            source_records.append(record)
            exact_coordinate_groups[(source_key, lon, lat)].append(record_id)
            role_counts[config["role"]] += 1

        source_counts[source_key] = len(source_records)
        source_manifest.append({
            "source_key": source_key,
            "publisher": config["publisher"],
            "source_url": config["source_url"],
            "source_id_field": config["id_field"],
            "record_role": config["role"],
            "input_file_name": path.name,
            "input_sha256": hashlib.sha256(raw).hexdigest(),
            "feature_collection_name": payload.get("name"),
            "feature_count": len(features),
            "unique_source_id_count": len(source_ids),
            "source_metadata": payload.get("source") if isinstance(payload.get("source"), dict) else None,
        })
        records.extend(source_records)

    colocated_groups = [
        {
            "source_key": source_key,
            "coordinates_wgs84": [lon, lat],
            "record_ids": sorted(record_ids),
            "interpretation": "exact_source_point_co_location_only_records_not_merged",
        }
        for (source_key, lon, lat), record_ids in sorted(exact_coordinate_groups.items())
        if len(record_ids) > 1
    ]

    return {
        "schema_version": 1,
        "inventory_id": "south-florida-coastal-structure-bulk-inventory",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "status": "research_only",
        "production_export": False,
        "source_manifest": source_manifest,
        "summary": {
            "source_record_count": len(records),
            "source_counts": dict(sorted(source_counts.items())),
            "record_role_counts": dict(sorted(role_counts.items())),
            "exact_coordinate_co_location_group_count": len(colocated_groups),
            "records_requiring_review": len(records),
            "production_eligible_record_count": 0,
        },
        "record_identity_policy": "source_key plus source_id; cross-source records are never merged by this builder",
        "geometry_policy": "source GeoJSON Point copied intact; coordinates are source reference points, not surveyed footprints or casting positions",
        "missing_data_policy": "missing, blank, and unknown source attributes remain unknown and are not converted to negative assertions",
        "co_location_groups": colocated_groups,
        "records": records,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fwc", type=Path, default=Path("artifacts/fwc-pier-finder-audit/fwc-pier-finder-south-florida.geojson"))
    parser.add_argument("--dep-access", type=Path, default=Path("artifacts/coastal-access-research/dep_public_beach_access.geojson"))
    parser.add_argument("--dep-inlets", type=Path, default=Path("artifacts/coastal-access-research/dep_coastal_inlet_management.geojson"))
    parser.add_argument("--output-dir", type=Path, default=Path("artifacts/coastal-access-research"))
    args = parser.parse_args()
    input_paths = {
        "fwc_structures": args.fwc,
        "dep_public_access": args.dep_access,
        "dep_inlet_management": args.dep_inlets,
    }
    missing = [str(path) for path in input_paths.values() if not path.is_file()]
    if missing:
        parser.error("Required audited source artifact(s) missing: " + ", ".join(missing))
    try:
        inventory = build_inventory(input_paths)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    args.output_dir.mkdir(parents=True, exist_ok=True)
    output = args.output_dir / "coastal-structure-bulk-inventory.json"
    output.write_text(json.dumps(inventory, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(inventory["summary"], indent=2))
    print(f"Wrote research-only inventory: {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

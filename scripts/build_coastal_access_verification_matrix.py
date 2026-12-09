"""Build a research-only coastal access verification matrix from audited source artifacts."""
from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

try:
    from scripts.crosswalk_fwc_dep_coastal_access import (
        load_feature_collection,
        nearest_record,
        point_coordinates,
    )
except ModuleNotFoundError:  # Direct execution: python scripts/build_....py
    from crosswalk_fwc_dep_coastal_access import (
        load_feature_collection,
        nearest_record,
        point_coordinates,
    )


FWC_SOURCE = "https://myfwc.com/research/gis/fisheries/"
DEP_SOURCE = "https://floridadep.gov/rcp/coastal-access-guide/content/florida-coastal-access-guide"
FWC_DESTINATION_SOURCE = "https://myfwc.com/fishing/saltwater/outreach/wheretofish/"


def load_json(path: Path) -> dict[str, Any]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError(f"{path} must contain a JSON object")
    return payload


def source_record_id(prefix: str, value: Any) -> str:
    if value is None or str(value).strip() == "":
        raise ValueError(f"Missing source identifier for {prefix} record")
    return f"{prefix}:{value}"


def build_matrix(
    fwc: list[dict[str, Any]],
    dep: list[dict[str, Any]],
    candidates_payload: dict[str, Any],
    crosswalk: dict[str, Any],
) -> dict[str, Any]:
    candidate_destinations = candidates_payload.get("destinations")
    if not isinstance(candidate_destinations, list):
        raise ValueError("Named destination inventory must contain a destinations array")

    crosswalk_rows = {
        row.get("fwc_fid"): row
        for row in crosswalk.get("fwc_dep_spatial_crosswalk", {}).get("nearest_dep_candidates", [])
    }
    coordinate_audit = crosswalk.get("fwc_coordinate_audit", {})
    discrepant_fids = {
        row.get("fid") for row in coordinate_audit.get("geometry_attribute_discrepancies", [])
    }
    colocated_by_fid: dict[Any, list[Any]] = {}
    for group in coordinate_audit.get("exact_colocated_coordinate_groups", []):
        for fid in group.get("fids", []):
            colocated_by_fid[fid] = list(group.get("fids", []))

    sites = []
    for feature in fwc:
        props = feature.get("properties") or {}
        fid = props.get("FID")
        record_id = source_record_id("fwc-pier-finder", fid)
        match = crosswalk_rows.get(fid)
        flags = []
        if fid in discrepant_fids:
            flags.append("geometry_vs_londd_latdd_discrepancy")
        if fid in colocated_by_fid:
            flags.append("exact_coordinate_shared_with_other_source_record")
        if not props.get("Managing_E"):
            flags.append("managing_authority_missing")
        if not props.get("Hours") and not props.get("Days"):
            flags.append("operating_hours_not_supplied")
        if not props.get("Feature_Ve") and not props.get("Date_Visit"):
            flags.append("recent_feature_verification_not_supplied")
        sites.append({
            "id": record_id,
            "record_class": "official_fwc_fishing_structure_inventory_record",
            "name": props.get("Name"),
            "county_source_value": props.get("County"),
            "structure_type_source_value": props.get("Pier_Jetty"),
            "source_record": {
                "publisher": "Florida Fish and Wildlife Conservation Commission",
                "source_url": FWC_SOURCE,
                "source_id_field": "FID",
                "source_id": fid,
                "global_id": props.get("GlobalID"),
                "source_geometry": feature.get("geometry"),
                "coordinate_attributes": {
                    "LonDD": props.get("LonDD"),
                    "LatDD": props.get("LatDD"),
                },
                "managing_entity_source_value": props.get("Managing_E"),
                "management_area_source_value": props.get("Manage_Are"),
                "water_body_source_value": props.get("Water_Body"),
                "hours_source_value": props.get("Hours"),
                "days_source_value": props.get("Days"),
                "status_source_value": props.get("Status"),
                "feature_verified_source_value": props.get("Feature_Ve"),
                "date_visited_source_value": props.get("Date_Visit"),
                "comments_source_value": props.get("Comments"),
            },
            "nearest_dep_access_reference": ({
                "dep_objectid": match.get("nearest_dep_objectid"),
                "name": match.get("nearest_dep_name"),
                "county_source_value": match.get("nearest_dep_county"),
                "distance_m": match.get("distance_m"),
                "interpretation": "proximity_candidate_only_not_same_site_or_permission_evidence",
            } if match else None),
            "review_flags": flags,
            "verification": {
                "site_identity": "official_source_record_present_not_independently_resolved",
                "managing_authority": "source_attribute_unverified",
                "public_access": "unknown",
                "fishing_permission": "unknown_pending_current_authority_check",
                "operating_status": "unverified_current_conditions",
                "hours_fees_parking_accessibility": "source_attributes_may_be_stale_or_incomplete",
                "restrictions_and_closures": "not_reviewed",
                "species_presence_and_catch_evidence": "not_assessed",
                "evidence_class": "official_inventory_listing_only",
                "production_eligible": False,
            },
        })

    named_candidates = []
    monroe_matches = {
        row.get("candidate_id"): row
        for row in crosswalk.get("monroe_named_candidate_crosswalk", {}).get("nearest_fwc_candidates", [])
    }
    for candidate in candidate_destinations:
        candidate_id = candidate.get("id")
        if not candidate_id:
            raise ValueError("Named destination candidate is missing its stable id")
        locator = candidate.get("source_map_reference_point")
        match = monroe_matches.get(candidate_id)
        named_candidates.append({
            "id": candidate_id,
            "record_class": "fwc_regional_named_destination_candidate",
            "name": candidate.get("name"),
            "county": candidate.get("county"),
            "source_label": candidate.get("source_label"),
            "source_record": {
                "publisher": "Florida Fish and Wildlife Conservation Commission",
                "source_url": candidate.get("source_detail_url") or FWC_DESTINATION_SOURCE,
                "geometry": None,
                "source_map_locator": locator,
            },
            "nearest_fwc_structure_candidate": ({
                "fwc_fid": match.get("fwc_fid"),
                "fwc_name": match.get("fwc_name"),
                "distance_m": match.get("distance_m"),
                "interpretation": "locator_proximity_candidate_only_not_identity_or_position_validation",
            } if match else None),
            "verification": {
                "site_identity": "regional_named_candidate_not_site_verified",
                "public_access": "unknown",
                "fishing_permission": "not_verified",
                "operating_status": "not_verified",
                "restrictions_and_closures": "not_reviewed",
                "site_specific_species_evidence": "not_established_by_regional_guidance",
                "evidence_class": "regional_fishing_destination_guidance",
                "production_eligible": False,
            },
        })

    dep_references = []
    for feature in dep:
        props = feature.get("properties") or {}
        object_id = props.get("OBJECTID")
        dep_references.append({
            "id": source_record_id("dep-public-beach-access", object_id),
            "name": props.get("ACCESS_NAME"),
            "county_source_value": props.get("COUNTY"),
            "source_geometry": feature.get("geometry"),
            "access_status_source_value": props.get("ACCESS_STATUS"),
            "fishing_pier_amenity_source_value": props.get("FISHING_PIER"),
            "source_url": DEP_SOURCE,
            "interpretation": "public_access_reference_only_not_fishing_permission_or_fish_presence",
        })

    return {
        "schema_version": 1,
        "matrix_id": "south-florida-coastal-access-verification-matrix",
        "status": "research_only",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "region": "south_florida_pilot_envelope_including_adjacent_counties_returned_by_source_query",
        "source_counts": {
            "fwc_fishing_structure_records": len(fwc),
            "fwc_named_destination_candidates": len(named_candidates),
            "dep_public_beach_access_references": len(dep_references),
        },
        "verification_contract": {
            "public_access_is_not_fishing_permission": True,
            "proximity_is_not_site_identity": True,
            "source_listing_is_not_current_operating_verification": True,
            "habitat_is_not_species_presence": True,
            "missing_values_remain_unknown": True,
            "production_eligible_by_default": False,
        },
        "sites": sites,
        "named_destination_candidates": named_candidates,
        "supporting_public_access_references": dep_references,
        "interpretation_limits": [
            "FWC source points are not surveyed structure footprints or exact casting positions.",
            "DEP points describe public beach-access references and amenities; they do not establish fishing permission.",
            "FWC regional named destinations are not site-specific access, permission, species-presence, or catch evidence.",
            "Nearest-point crosswalks are screening candidates only and do not establish same-site identity.",
            "Current managing authority, public access, fishing permission, hours, fees, restrictions and closures require current authoritative verification.",
            "No species-site links, habitat suitability, catch rates, scores, predictions or production permissions are created by this matrix.",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--fwc", default="artifacts/fwc-pier-finder-audit/fwc-pier-finder-south-florida.geojson")
    parser.add_argument("--dep", default="artifacts/coastal-access-research/dep_public_beach_access.geojson")
    parser.add_argument("--candidates", default="data/spatial/research/coastal_fishing/fwc_south_florida_destination_candidates.json")
    parser.add_argument("--crosswalk", default="artifacts/coastal-access-research/fwc-dep-coastal-access-crosswalk.json")
    parser.add_argument("--output-dir", default="artifacts/coastal-access-research")
    args = parser.parse_args()
    try:
        fwc = load_feature_collection(Path(args.fwc))
        dep = load_feature_collection(Path(args.dep))
        matrix = build_matrix(fwc, dep, load_json(Path(args.candidates)), load_json(Path(args.crosswalk)))
    except Exception as exc:
        parser.exit(1, f"Coastal access verification matrix failed: {type(exc).__name__}: {exc}\n")
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "coastal-access-verification-matrix.json"
    output_path.write_text(json.dumps(matrix, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("Coastal access verification matrix: "
          f"{matrix['source_counts']['fwc_fishing_structure_records']} FWC structures, "
          f"{matrix['source_counts']['fwc_named_destination_candidates']} named candidates, "
          f"{matrix['source_counts']['dep_public_beach_access_references']} DEP references; "
          "all sites research-only")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

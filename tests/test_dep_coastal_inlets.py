import json
from pathlib import Path

import pytest

from scripts.audit_dep_coastal_inlets import (
    EXPECTED_FIELDS,
    REGION,
    validate_point_feature,
)


ROOT = Path(__file__).parents[1]


def _feature(object_id=1, coordinates=(-80.2, 25.7), geometry_type="Point"):
    return {
        "type": "Feature",
        "geometry": {"type": geometry_type, "coordinates": list(coordinates)},
        "properties": {"OBJECTID": object_id, "INLET_NAME": "Example Inlet"},
    }


def test_expected_schema_tracks_management_context_not_fishing_access():
    assert {"OBJECTID", "INLET_NAME", "COUNTY", "MANAGED_INLET", "INLET_MGMT_PLAN"} <= EXPECTED_FIELDS
    assert "fishing_permission" not in EXPECTED_FIELDS
    assert REGION["counties_of_interest"] == ["Miami-Dade", "Broward", "Palm Beach", "Monroe"]


def test_valid_source_point_is_accepted():
    validate_point_feature(_feature())


@pytest.mark.parametrize("geometry_type", ["LineString", "Polygon", "MultiPoint", None])
def test_non_point_geometry_is_rejected(geometry_type):
    feature = _feature(geometry_type=geometry_type)
    if geometry_type is None:
        feature["geometry"] = None
    with pytest.raises(ValueError):
        validate_point_feature(feature)


@pytest.mark.parametrize("coordinates", [(181, 25), (-80, 91), (None, 25), (-80,)])
def test_invalid_coordinates_are_rejected(coordinates):
    with pytest.raises((ValueError, TypeError)):
        validate_point_feature(_feature(coordinates=coordinates))


def test_missing_source_objectid_is_rejected():
    feature = _feature()
    feature["properties"].pop("OBJECTID")
    with pytest.raises(ValueError):
        validate_point_feature(feature)


def test_fwc_named_destinations_remain_unlocated_candidates_with_regional_species_context():
    path = ROOT / "data/spatial/research/coastal_fishing/fwc_south_florida_destination_candidates.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    assert len(data["destinations"]) == 36
    assert all(item["id"] and item["name"] and item["county"] for item in data["destinations"])
    assert all(item.get("geometry") is None for item in data["destinations"])
    assert data["interpretation"]["fishing_permission_status"] == "not_verified"
    assert data["interpretation"]["site_specific_species_evidence"] is False
    assert {item["region_id"] for item in data["regional_species_context"]} == {
        "miami-dade-broward", "palm-beach", "florida-keys"
    }
    assert all(item["evidence_scope"].startswith("Regional FWC guidance") for item in data["regional_species_context"])


def test_florida_keys_fwc_fishing_structures_preserve_old_survey_caveat():
    path = ROOT / "data/spatial/research/coastal_fishing/fwc_south_florida_destination_candidates.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    keys = [item for item in data["destinations"] if item["county"] == "Monroe"]
    assert len(keys) == 20
    assert all(item["fwc_listing_type"] for item in keys)
    assert all(item["survey_date_status"] == "verified_on_individual_FWC_detail_page" for item in keys)
    assert sum(item["survey_date"] == "2010-10" for item in keys) == 18
    assert sum(item["survey_date"] == "2011-04" for item in keys) == 2
    assert all(item["source_map_reference_point"]["geometry_status"] == "source_map_locator_only" for item in keys)
    assert all(item["source_map_reference_point"]["type"] == "Point" for item in keys)
    assert all(-180 <= item["source_map_reference_point"]["coordinates"][0] <= 180 for item in keys)
    assert all(-90 <= item["source_map_reference_point"]["coordinates"][1] <= 90 for item in keys)
    assert all("not a surveyed structure footprint" in item["source_map_reference_point"]["limitation"] for item in keys)
    assert all(item["current_access_status"] == "requires_current_verification" for item in keys)
    assert all(item["source_detail_url"].startswith("https://gis.myfwc.com/boating_guides/") for item in keys)
    assert any("source_discrepancy" in item for item in keys)


def test_keys_species_context_spans_multiple_environments_without_site_links():
    candidate_path = ROOT / "data/spatial/research/coastal_fishing/fwc_south_florida_destination_candidates.json"
    data = json.loads(candidate_path.read_text(encoding="utf-8"))
    keys = next(item for item in data["regional_species_context"] if item["region_id"] == "florida-keys")
    by_name = {item["species_name"]: item["source_description"] for item in keys["species_habitat_guidance"]}
    assert "tidal passes" in by_name["Snook"]
    assert "bridges" in by_name["Tarpon"]
    assert "in channels" in by_name["Permit"]
    assert "sandy beaches" in by_name["Florida Pompano"]
    assert "site-specific" in keys["evidence_scope"]


def test_regional_fwc_species_guidance_links_only_to_existing_canonical_profiles():
    path = ROOT / "data/spatial/research/coastal_fishing/fwc_south_florida_destination_candidates.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    species_root = ROOT / "data/species"
    linked = 0
    for region in data["regional_species_context"]:
        for group in ("inshore_coastal_species", "offshore_species_guidance", "species_habitat_guidance"):
            for item in region.get(group, []):
                profile_id = item.get("species_profile_id")
                if profile_id:
                    assert (species_root / f"{profile_id}.json").is_file()
                    assert item["profile_link_status"] == "exact_filename_match_pending_profile_content_review"
                    linked += 1
                else:
                    assert item["profile_link_status"] == "no_exact_species_profile_mapping"
    assert linked == data["species_integration"]["exact_filename_match_count"]
    assert {"Catfish", "Goliath Grouper", "Snappers"} <= set(data["species_integration"]["unlinked_names"])

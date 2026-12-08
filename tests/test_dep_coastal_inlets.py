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
    assert len(data["destinations"]) == 16
    assert all(item["id"] and item["name"] and item["county"] for item in data["destinations"])
    assert all(item.get("geometry") is None for item in data["destinations"])
    assert data["interpretation"]["fishing_permission_status"] == "not_verified"
    assert data["interpretation"]["site_specific_species_evidence"] is False
    assert {item["region_id"] for item in data["regional_species_context"]} == {
        "miami-dade-broward", "palm-beach"
    }
    assert all(item["evidence_scope"].startswith("Regional FWC guidance") for item in data["regional_species_context"])

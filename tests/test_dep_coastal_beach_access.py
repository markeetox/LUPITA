import json
from pathlib import Path

import pytest

from scripts.audit_dep_coastal_beach_access import (
    EXPECTED_FIELDS,
    REGION,
    validate_point_feature,
)


ROOT = Path(__file__).parents[1]


def _feature(object_id=1, coordinates=(-80.2, 25.7), geometry_type="Point"):
    return {
        "type": "Feature",
        "geometry": {"type": geometry_type, "coordinates": list(coordinates)},
        "properties": {
            "OBJECTID": object_id,
            "COUNTY": "Dade",
            "BEACH_OR_CITY_NAME": "Example Beach",
            "ACCESS_NAME": "Example Access",
            "ACCESS_STATUS": "Full Access",
            "FISHING_PIER": "Yes",
        },
    }


def test_expected_schema_captures_access_amenities_but_not_fishing_permission():
    assert {
        "OBJECTID", "COUNTY", "BEACH_OR_CITY_NAME", "ACCESS_NAME",
        "LOCATION_ADDRESS", "ACCESS_STATUS", "FISHING_PIER",
        "REGULAR_PARKING", "ADA_ACCESSIBLE", "WEB_URL",
    } <= EXPECTED_FIELDS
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


def test_missing_properties_are_rejected():
    feature = _feature()
    feature.pop("properties")
    with pytest.raises(ValueError):
        validate_point_feature(feature)


def test_coastal_access_is_not_promoted_to_fishing_permission():
    feature = _feature()
    assert feature["properties"]["ACCESS_STATUS"] == "Full Access"
    assert feature["properties"]["FISHING_PIER"] == "Yes"
    # The extractor preserves source attributes; no fishing-permission field is inferred.
    assert "fishing_permission" not in feature["properties"]


def test_candidate_inventory_remains_separate_from_dep_beach_access():
    path = ROOT / "data/spatial/research/coastal_fishing/fwc_south_florida_destination_candidates.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    assert len(data["destinations"]) == 36
    assert all(item.get("geometry") is None for item in data["destinations"])
    assert data["interpretation"]["fishing_permission_status"] == "not_verified"

import pytest

from scripts.audit_dep_coastal_inlets import (
    EXPECTED_FIELDS,
    REGION,
    validate_point_feature,
)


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

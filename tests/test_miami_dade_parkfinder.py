from scripts.audit_miami_dade_parkfinder import (
    _object_id,
    validate_geojson_feature,
    validate_native_feature,
    validate_source_spatial_reference,
)


def test_native_arcgis_feature_preserves_source_identity_and_geometry():
    feature = {
        "attributes": {"OBJECTID": 7, "FISHING": "Yes", "NAME": "Example Park"},
        "geometry": {"x": 900000.0, "y": 500000.0},
    }
    validate_native_feature(feature)
    assert _object_id(feature) == 7


def test_native_feature_rejects_missing_geometry():
    feature = {"attributes": {"OBJECTID": 7, "FISHING": "Yes"}, "geometry": None}
    try:
        validate_native_feature(feature)
    except ValueError as exc:
        assert "point x/y" in str(exc)
    else:
        raise AssertionError("Expected invalid native geometry to fail")


def test_native_feature_rejects_non_fishing_record():
    feature = {
        "attributes": {"OBJECTID": 7, "FISHING": "No"},
        "geometry": {"x": 900000.0, "y": 500000.0},
    }
    try:
        validate_native_feature(feature)
    except ValueError as exc:
        assert "FISHING=Yes" in str(exc)
    else:
        raise AssertionError("Expected non-fishing record to fail")


def test_geojson_point_accepts_valid_wgs84_coordinates():
    feature = {
        "type": "Feature",
        "properties": {"OBJECTID": 7, "FISHING": "Yes"},
        "geometry": {"type": "Point", "coordinates": [-80.2, 25.7]},
    }
    validate_geojson_feature(feature)
    assert _object_id(feature) == 7


def test_geojson_point_rejects_out_of_range_coordinates():
    feature = {
        "type": "Feature",
        "properties": {"OBJECTID": 7, "FISHING": "Yes"},
        "geometry": {"type": "Point", "coordinates": [-200.0, 25.7]},
    }
    try:
        validate_geojson_feature(feature)
    except ValueError as exc:
        assert "WGS84" in str(exc)
    else:
        raise AssertionError("Expected out-of-range coordinates to fail")


def test_geojson_point_rejects_non_fishing_record():
    feature = {
        "type": "Feature",
        "properties": {"OBJECTID": 7, "FISHING": "No"},
        "geometry": {"type": "Point", "coordinates": [-80.2, 25.7]},
    }
    try:
        validate_geojson_feature(feature)
    except ValueError as exc:
        assert "FISHING=Yes" in str(exc)
    else:
        raise AssertionError("Expected non-fishing record to fail")



def test_source_spatial_reference_accepts_legacy_and_current_wkid_pair():
    assert validate_source_spatial_reference({"wkid": 102658, "latestWkid": 2236}) == 2236


def test_source_spatial_reference_accepts_current_wkid_only():
    assert validate_source_spatial_reference({"wkid": 2236}) == 2236


def test_source_spatial_reference_rejects_unexpected_wkid():
    try:
        validate_source_spatial_reference({"wkid": 2881})
    except RuntimeError as exc:
        assert "Unexpected source spatial reference" in str(exc)
    else:
        raise AssertionError("Expected unsupported source WKID to fail")

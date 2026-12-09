from scripts import audit_miami_dade_parkfinder as audit
from scripts.audit_miami_dade_parkfinder import (
    query_fishing_attribute_distribution,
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



class _FakeResponse:
    status_code = 200

    def __init__(self, payload):
        self._payload = payload

    def raise_for_status(self):
        return None

    def json(self):
        return self._payload


class _FakeSession:
    def __init__(self, responses):
        self.responses = list(responses)
        self.headers = {}

    def get(self, url, params, timeout):
        assert params["where"] == "1=1"
        return _FakeResponse(self.responses.pop(0))


def test_unfiltered_fishing_distribution_counts_all_values_and_pages(monkeypatch):
    monkeypatch.setattr(audit, "PAGE_SIZE", 2)
    session = _FakeSession([
        {"count": 3},
        {"features": [
            {"attributes": {"OBJECTID": 1, "FISHING": "Yes"}},
            {"attributes": {"OBJECTID": 2, "FISHING": "No"}},
        ]},
        {"features": [
            {"attributes": {"OBJECTID": 3, "FISHING": None}},
        ]},
    ])

    result = query_fishing_attribute_distribution(session)

    assert result["count_endpoint_total"] == 3
    assert result["extracted_record_count"] == 3
    assert result["page_count"] == 2
    assert result["unique_objectids"] == 3
    assert result["raw_fishing_value_counts"] == {"<null>": 1, "No": 1, "Yes": 1}
    assert result["normalized_fishing_value_counts"] == {
        "yes": 1, "no": 1, "unknown": 1, "other": 0
    }


def test_unfiltered_fishing_distribution_fails_on_partial_pagination(monkeypatch):
    monkeypatch.setattr(audit, "PAGE_SIZE", 2)
    session = _FakeSession([
        {"count": 3},
        {"features": [
            {"attributes": {"OBJECTID": 1, "FISHING": "Yes"}},
        ]},
    ])

    try:
        query_fishing_attribute_distribution(session)
    except RuntimeError as exc:
        assert "incomplete" in str(exc)
    else:
        raise AssertionError("Expected incomplete unfiltered extraction to fail")

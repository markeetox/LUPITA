from scripts import audit_fwc_south_florida_habitat_sources as audit


def _polygon():
    return {"type": "Polygon", "coordinates": [[
        [-80.1, 25.8], [-80.0, 25.8], [-80.0, 25.9],
        [-80.1, 25.9], [-80.1, 25.8]
    ]]}


def test_validate_polygon_geometry_and_wgs84_coordinates():
    audit.validate_feature({"geometry": _polygon()}, "polygon")


def test_validate_artificial_reef_point_geometry():
    audit.validate_feature({"geometry": {"type": "Point", "coordinates": [-80.05, 26.1]}, "properties": {}}, "point")


def test_reject_wrong_geometry_type():
    try:
        audit.validate_feature({"geometry": {"type": "Point", "coordinates": [-80.05, 26.1]}}, "polygon")
    except ValueError as exc:
        assert "Expected polygon" in str(exc)
    else:
        raise AssertionError("Point geometry must not pass a polygon-source check")


def test_reject_coordinates_outside_wgs84():
    invalid = {"type": "Point", "coordinates": [-190, 25.8]}
    try:
        audit.validate_feature({"geometry": invalid}, "point")
    except ValueError as exc:
        assert "outside EPSG:4326" in str(exc)
    else:
        raise AssertionError("Out-of-range coordinate must fail validation")


def test_region_is_limited_to_south_florida_survey_footprint():
    assert audit.REGION["lat"] == [25.65, 27.30]
    assert audit.REGION["lon"] == [-80.35, -79.85]
    assert audit.SOURCES["artificial_reef_deployments"]["geometry"] == "point"
    assert audit.SOURCES["unified_level_1"]["geometry"] == "polygon"

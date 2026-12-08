from scripts.audit_fwc_permit_reef_habitat import (
    POLYGON_TYPES,
    REGION,
    SOURCES,
    query_params,
    validate_feature,
)


def polygon_feature(coords, geometry_type="Polygon"):
    return {
        "type": "Feature",
        "properties": {},
        "geometry": {"type": geometry_type, "coordinates": coords},
    }


def test_permit_region_matches_documented_frt_lidar_envelope():
    assert REGION["west"] == -81.958437
    assert REGION["south"] == 24.442791
    assert REGION["east"] == -80.086515
    assert REGION["north"] == 25.799164
    assert REGION["spatial_reference"] == 4326


def test_query_uses_spatial_intersection_and_wgs84_output():
    params = query_params(2000)
    assert params["where"] == "1=1"
    assert params["geometryType"] == "esriGeometryEnvelope"
    assert params["spatialRel"] == "esriSpatialRelIntersects"
    assert params["inSR"] == 4326
    assert params["outSR"] == 4326
    assert params["resultOffset"] == 2000
    assert params["resultRecordCount"] == 1000


def test_accepts_closed_polygon_in_wgs84():
    ring = [[-80.5, 25.0], [-80.4, 25.0], [-80.4, 25.1], [-80.5, 25.0]]
    validate_feature(polygon_feature([ring]))


def test_accepts_multipolygon_in_wgs84():
    ring = [[-80.5, 25.0], [-80.4, 25.0], [-80.4, 25.1], [-80.5, 25.0]]
    validate_feature(polygon_feature([[ring]], "MultiPolygon"))


def test_rejects_open_polygon_ring():
    ring = [[-80.5, 25.0], [-80.4, 25.0], [-80.4, 25.1], [-80.5, 25.1]]
    try:
        validate_feature(polygon_feature([ring]))
    except ValueError as exc:
        assert "not closed" in str(exc)
    else:
        raise AssertionError("Expected open polygon ring to fail")


def test_rejects_non_polygon_geometry():
    feature = {
        "type": "Feature",
        "properties": {},
        "geometry": {"type": "Point", "coordinates": [-80.5, 25.0]},
    }
    try:
        validate_feature(feature)
    except ValueError as exc:
        assert "polygon geometry" in str(exc)
    else:
        raise AssertionError("Expected point geometry to fail")


def test_rejects_coordinates_outside_wgs84_bounds():
    ring = [[-80.5, 25.0], [-80.4, 25.0], [-80.4, 95.0], [-80.5, 25.0]]
    try:
        validate_feature(polygon_feature([ring]))
    except ValueError as exc:
        assert "EPSG:4326 bounds" in str(exc)
    else:
        raise AssertionError("Expected invalid latitude to fail")


def test_layer_inventory_keeps_overlapping_reef_detail_separate():
    assert set(SOURCES) == {
        "source_map_footprints",
        "reef_zones",
        "bnp_detailed_reef_level_1",
        "unified_level_1",
        "reef_habitat_detail",
    }
    assert "do not add" in SOURCES["reef_habitat_detail"]["overlap_note"]
    assert "FIRST_ClassLv4" in SOURCES["unified_level_1"]["out_fields"]


def test_bnp_detailed_layer_preserves_source_and_class_fields():
    source = SOURCES["bnp_detailed_reef_level_1"]
    assert source["url"] == f"{audit.BASE}/3" if False else source["url"].endswith("/MapServer/3")
    assert source["source_field"] == "Source"
    assert "FIRST_ClassLv2" in source["out_fields"]
    assert "PhotoScience" in source["overlap_note"]
    assert "Avineon" in source["overlap_note"]

import geopandas as gpd
from shapely.geometry import Polygon, box

from scripts.compare_usgs_fwc_habitat_versions import compare_layers


def test_comparison_preserves_crs_classes_and_excludes_invalid_geometry():
    crs = "EPSG:6346"
    historical = gpd.GeoDataFrame(
        {
            "ClassLv2": ["Pavement", "Seagrass Continuous"],
            "block": ["Block01", "Block01"],
        },
        geometry=[
            box(500000, 2800000, 500100, 2800100),
            Polygon([(500200, 2800000), (500300, 2800100), (500200, 2800100), (500300, 2800000), (500200, 2800000)]),
        ],
        crs=crs,
    )
    fwc = gpd.GeoDataFrame(
        {"FIRST_ClassLv2": ["Pavement"], "OBJECTID": [7]},
        geometry=[box(500000, 2800000, 500100, 2800100)],
        crs=crs,
    ).to_crs("EPSG:4326")

    result = compare_layers(historical, fwc)

    assert result["historical_record_count"] == 2
    assert result["historical_valid_count"] == 1
    assert result["historical_invalid"]["count"] == 1
    assert result["fwc_feature_count"] == 1
    assert result["fwc_features_intersecting_block_extent_union"] == 1
    assert result["fwc_invalid_in_block_extent_union"]["count"] == 0
    assert result["positive_area_intersection_pairs"] == 1
    assert result["class_crosswalk"][0]["historical_class"] == "Pavement"
    assert result["class_crosswalk"][0]["fwc_v22_class"] == "Pavement"
    assert result["class_crosswalk"][0]["exact_label_match"] is True
    assert result["crs_transform_applied"] is True


def test_comparison_requires_block_provenance():
    crs = "EPSG:6346"
    historical = gpd.GeoDataFrame(
        {"ClassLv2": ["Pavement"]},
        geometry=[box(500000, 2800000, 500100, 2800100)],
        crs=crs,
    )
    fwc = gpd.GeoDataFrame(
        {"FIRST_ClassLv2": ["Pavement"]},
        geometry=[box(500000, 2800000, 500100, 2800100)],
        crs=crs,
    )

    try:
        compare_layers(historical, fwc)
    except ValueError as exc:
        assert "block identifier" in str(exc)
    else:
        raise AssertionError("Expected missing block provenance to be rejected.")

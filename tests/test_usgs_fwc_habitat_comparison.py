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
    assert result["geometry_repair_sensitivity"]["historical_invalid_repair_count"] == 1
    assert result["geometry_repair_sensitivity"]["fwc_invalid_candidate_repair_count"] == 0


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



def test_repair_sensitivity_reports_area_delta_without_changing_baseline():
    crs = "EPSG:6346"
    bowtie = Polygon([(500000, 2800000), (500200, 2800200), (500000, 2800200), (500200, 2800000), (500000, 2800000)])
    historical = gpd.GeoDataFrame(
        {"ClassLv2": ["Pavement"], "block": ["Block01"]},
        geometry=[bowtie],
        crs=crs,
    )
    fwc = gpd.GeoDataFrame(
        {"FIRST_ClassLv2": ["Pavement"], "OBJECTID": [9]},
        geometry=[box(499900, 2799900, 500300, 2800300)],
        crs=crs,
    )

    result = compare_layers(historical, fwc)
    sensitivity = result["geometry_repair_sensitivity"]

    assert result["historical_valid_count"] == 0
    assert result["positive_area_intersection_pairs"] == 0
    assert sensitivity["historical_invalid_repair_count"] == 1
    assert sensitivity["historical_repairs"][0]["repaired_valid"] is True
    assert sensitivity["historical_repairs"][0]["area_delta_km2"] > 0
    assert sensitivity["historical_area_change_summary"]["max_absolute_feature_area_delta_km2"] > 0
    assert "previously excluded invalid features" in sensitivity["repaired_overlay"]["area_accounting_note"]
    assert sensitivity["repaired_overlay"]["positive_area_intersection_pairs"] == 1
    assert sensitivity["repaired_overlay"]["pairwise_intersection_area_km2"] > 0



def test_unique_area_accounting_dissolves_duplicate_and_overlapping_features():
    crs = "EPSG:6346"
    first = box(500000, 2800000, 500100, 2800100)
    second = box(500050, 2800000, 500150, 2800100)
    historical = gpd.GeoDataFrame(
        {"ClassLv2": ["Pavement", "Pavement"], "block": ["Block01", "Block01"]},
        geometry=[first, second],
        crs=crs,
    )
    fwc = gpd.GeoDataFrame(
        {"FIRST_ClassLv2": ["Pavement", "Pavement"], "OBJECTID": [11, 12]},
        geometry=[first, second],
        crs=crs,
    )
    fwc.index = [7, 19]  # Non-contiguous source IDs must not misalign clipped geometries.

    result = compare_layers(historical, fwc)
    unique = result["unique_area_accounting"]

    # Each input pair is 10,000 m²; the two source polygons overlap by 5,000 m².
    # The dissolved union is therefore 15,000 m², not 20,000 m².
    assert unique["historical_valid_unique_union_area_km2"] == 0.015
    assert unique["fwc_valid_unique_union_area_within_block_extent_union_km2"] == 0.015
    assert unique["unique_common_overlap_area_km2"] == 0.015
    assert result["pairwise_intersection_area_km2"] > unique["unique_common_overlap_area_km2"]
    assert unique["historical_union_valid"] is True
    assert unique["fwc_union_valid"] is True
    assert len(unique["historical_unique_area_by_class"]) == 1
    assert len(unique["fwc_unique_area_by_class"]) == 1



def test_seagrass_source_lineage_attributes_invalid_feature_and_source_footprint():
    crs = "EPSG:6346"
    historical_geom = box(500000, 2800000, 500200, 2800200)
    invalid_bowtie = Polygon([
        (500050, 2800050), (500150, 2800150),
        (500050, 2800150), (500150, 2800050),
        (500050, 2800050),
    ])
    valid_piece = box(500000, 2800000, 500050, 2800050)
    historical = gpd.GeoDataFrame(
        {"ClassLv2": ["Seagrass Continuous"], "block": ["Block03"]},
        geometry=[historical_geom],
        crs=crs,
    )
    fwc = gpd.GeoDataFrame(
        {
            "OBJECTID": [101, 102],
            "FIRST_Source": ["Keys NOAA", "Keys NOAA"],
            "FIRST_ClassLv0": ["Seagrass", "Seagrass"],
            "FIRST_ClassLv1": ["Seagrass (Continuous)", "Seagrass (Continuous)"],
            "FIRST_ClassLv2": ["Seagrass (Continuous)", "Seagrass (Continuous)"],
            "FIRST_ClassLv3": ["Seagrass (Continuous)", "Seagrass (Continuous)"],
            "FIRST_ClassLv4": ["Sand, Seagrass (Continuous)", "Sand, Seagrass (Continuous)"],
        },
        geometry=[valid_piece, invalid_bowtie],
        crs=crs,
    )
    footprints = gpd.GeoDataFrame(
        {
            "OBJECTID": [7],
            "Source": ["Florida Keys NOAA"],
            "Date_Range": ["2006 - 2011"],
            "MinMapUnit": ["1 acre MMU"],
            "Legend": ["Florida Keys NOAA (1 acre MMU)"],
        },
        geometry=[historical_geom],
        crs=crs,
    )

    result = compare_layers(historical, fwc, source_footprints=footprints)
    lineage = result["seagrass_source_lineage"]

    assert lineage["status"] == "complete"
    assert lineage["historical_class"] == "Seagrass Continuous"
    assert lineage["fwc_invalid_candidate_count"] == 1
    assert len(lineage["source_rows"]) == 1
    source = lineage["source_rows"][0]
    assert source["fwc_source"] == "Keys NOAA"
    assert source["invalid_candidate_feature_count"] == 1
    assert source["invalid_features"][0]["OBJECTID"] == 102
    assert source["invalid_features"][0]["FIRST_ClassLv4"] == "Sand, Seagrass (Continuous)"
    assert source["invalid_features"][0]["repaired_valid"] is True
    assert source["repaired_invalid_unique_overlap_km2"] > 0
    assert source["combined_unique_overlap_after_diagnostic_repair_km2"] >= source["valid_unique_overlap_km2"]
    assert lineage["source_footprints"][0]["footprint_source"] == "Florida Keys NOAA"
    assert lineage["source_footprints"][0]["date_range"] == "2006 - 2011"
    assert lineage["source_footprints"][0]["overlap_pct_of_historical_class"] == 100.0


def test_invalid_historical_lineage_reports_fwc_classes_and_source_footprints():
    crs = "EPSG:6346"
    invalid_historical = Polygon([
        (500020, 2800020), (500180, 2800180),
        (500020, 2800180), (500180, 2800020),
        (500020, 2800020),
    ])
    historical = gpd.GeoDataFrame(
        {
            "ClassLv2": ["Pavement with Sand Channels"],
            "block": ["Block03"],
        },
        geometry=[invalid_historical],
        crs=crs,
    )
    fwc = gpd.GeoDataFrame(
        {
            "OBJECTID": [31, 32],
            "FIRST_Source": ["Keys NOAA", "Keys NOAA"],
            "FIRST_ClassLv2": ["Pavement", "Seagrass (Continuous)"],
        },
        geometry=[
            box(500000, 2800000, 500200, 2800200),
            Polygon([
                (500050, 2800050), (500150, 2800150),
                (500050, 2800150), (500150, 2800050),
                (500050, 2800050),
            ]),
        ],
        crs=crs,
    )
    footprints = gpd.GeoDataFrame(
        {
            "OBJECTID": [8],
            "Source": ["Florida Keys NOAA"],
            "Date_Range": ["2006 - 2011"],
            "MinMapUnit": ["1 acre MMU"],
            "Legend": ["Florida Keys NOAA (1 acre MMU)"],
        },
        geometry=[box(499900, 2799900, 500300, 2800300)],
        crs=crs,
    )

    result = compare_layers(historical, fwc, source_footprints=footprints)
    lineage = result["historical_invalid_lineage"]

    assert lineage["status"] == "complete"
    assert lineage["historical_invalid_record_count"] == 1
    record = lineage["invalid_historical_records"][0]
    assert record["historical_class"] == "Pavement with Sand Channels"
    assert record["repaired_valid"] is True
    assert record["intersecting_fwc_feature_count"] == 2
    overlaps = {item["fwc_v22_class"]: item for item in record["fwc_class_overlaps"]}
    assert overlaps["Pavement"]["valid_fwc_unique_overlap_km2"] > 0
    assert overlaps["Seagrass (Continuous)"]["repaired_invalid_fwc_unique_overlap_km2"] > 0
    assert record["fwc_unique_overlap_all_classes_km2"] > 0
    footprint = record["source_footprint_overlaps"][0]
    assert footprint["footprint_source"] == "Florida Keys NOAA"
    assert footprint["source_date_range"] == "2006 - 2011"
    assert footprint["minimum_mapping_unit"] == "1 acre MMU"
    source_class = {
        (item["fwc_v22_source"], item["fwc_v22_class"]): item
        for item in record["fwc_source_class_overlaps"]
    }
    assert source_class[("Keys NOAA", "Pavement")]["valid_fwc_unique_overlap_km2"] > 0
    assert source_class[("Keys NOAA", "Seagrass (Continuous)")]["repaired_invalid_fwc_unique_overlap_km2"] > 0
    assert lineage["records_by_historical_class"][0]["count"] == 1

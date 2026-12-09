"""Tests for source-preserving coastal bulk inventory ingestion."""
import json

import pytest

from scripts.build_coastal_structure_bulk_inventory import build_inventory


def feature(source_id, lon=-80.0, lat=25.0, **properties):
    return {
        "type": "Feature",
        "id": source_id,
        "geometry": {"type": "Point", "coordinates": [lon, lat]},
        "properties": properties,
    }


def write_fc(path, name, features, source=None):
    payload = {"type": "FeatureCollection", "name": name, "features": features}
    if source is not None:
        payload["source"] = source
    path.write_text(json.dumps(payload), encoding="utf-8")
    return path


def test_bulk_inventory_preserves_original_features_and_separates_roles(tmp_path):
    fwc = write_fc(tmp_path / "fwc.geojson", "fwc", [
        feature(1, Name="Pier One", FID=1, County="Miami-Dade",
                Pier_Jetty="Fishing Pier", Address="1 Ocean Ave", Managing_E="City"),
        feature(2, Name="Pier Two", FID=2, County="Broward",
                Pier_Jetty="Fishing Jetty", Address="2 Ocean Ave", Managing_E="County"),
    ], source={"audited_at_utc": "2026-12-09T00:00:00Z"})
    dep_access = write_fc(tmp_path / "access.geojson", "dep-access", [
        feature(10, OBJECTID=10, ACCESS_NAME="Beach Access", COUNTY="Broward",
                ACCESS_STATUS="Full Access", FISHING_PIER="Yes"),
    ])
    dep_inlets = write_fc(tmp_path / "inlets.geojson", "dep-inlets", [
        feature(20, OBJECTID=20, INLET_NAME="Example Inlet", COUNTY="Miami-Dade",
                MANAGED_INLET="Yes"),
    ])

    result = build_inventory({
        "fwc_structures": fwc,
        "dep_public_access": dep_access,
        "dep_inlet_management": dep_inlets,
    })
    assert result["status"] == "research_only"
    assert result["production_export"] is False
    assert result["summary"]["source_record_count"] == 4
    assert result["summary"]["production_eligible_record_count"] == 0
    by_id = {record["record_id"]: record for record in result["records"]}
    assert by_id["fwc_structures:1"]["source_feature"]["properties"]["Managing_E"] == "City"
    assert by_id["dep_public_access:10"]["record_role"] == "public_access_reference"
    assert by_id["dep_inlet_management:20"]["record_role"] == "inlet_management_reference"
    assert by_id["dep_public_access:10"]["verification"]["fishing_permission"] == "unknown"
    assert by_id["fwc_structures:1"]["verification"]["production_eligible"] is False
    assert result["source_manifest"][0]["source_metadata"]["audited_at_utc"].endswith("Z")


def test_exact_coordinate_records_are_flagged_not_merged(tmp_path):
    fwc = write_fc(tmp_path / "fwc.geojson", "fwc", [
        feature(85, -80.0, 25.0, FID=85, Name="East"),
        feature(86, -80.0, 25.0, FID=86, Name="West"),
    ])
    result = build_inventory({"fwc_structures": fwc})
    assert len(result["records"]) == 2
    assert result["summary"]["exact_coordinate_co_location_group_count"] == 1
    assert result["co_location_groups"][0]["record_ids"] == [
        "fwc_structures:85", "fwc_structures:86"
    ]


@pytest.mark.parametrize("geometry", [
    {"type": "Polygon", "coordinates": []},
    {"type": "Point", "coordinates": [181, 25]},
    {"type": "Point", "coordinates": [-80, float("nan")]},
])
def test_invalid_geometry_fails_closed(tmp_path, geometry):
    fwc = write_fc(tmp_path / "fwc.geojson", "fwc", [{
        "type": "Feature", "geometry": geometry,
        "properties": {"FID": 1, "Name": "Invalid"},
    }])
    with pytest.raises(ValueError):
        build_inventory({"fwc_structures": fwc})


def test_missing_source_ids_and_duplicate_source_ids_fail_closed(tmp_path):
    missing = write_fc(tmp_path / "missing.geojson", "fwc", [
        feature(None, FID=None, Name="No ID")
    ])
    with pytest.raises(ValueError, match="missing source identifier"):
        build_inventory({"fwc_structures": missing})

    duplicate = write_fc(tmp_path / "duplicate.geojson", "fwc", [
        feature(1, FID=1, Name="A"), feature(1, FID=1, Name="B")
    ])
    with pytest.raises(ValueError, match="duplicate FID"):
        build_inventory({"fwc_structures": duplicate})


def test_blank_attributes_remain_unknown_and_no_production_promotion(tmp_path):
    fwc = write_fc(tmp_path / "fwc.geojson", "fwc", [
        feature(1, FID=1, Name="Pier", County="", Address="", Managing_E=""),
    ])
    result = build_inventory({"fwc_structures": fwc})
    record = result["records"][0]
    assert record["county_source_value"] is None
    assert record["source_feature"]["properties"]["County"] == ""
    assert "source_county_missing" in record["review_flags"]
    assert record["verification"]["public_access"] == "unknown"
    assert record["verification"]["fishing_permission"] == "unknown_pending_current_authority_check"
    assert record["verification"]["production_eligible"] is False

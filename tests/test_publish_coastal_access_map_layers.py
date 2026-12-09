import json
from pathlib import Path

import pytest

from scripts.publish_coastal_access_map_layers import build, validate_point_collection


def feature(fid, lon, lat, props):
    return {"type": "Feature", "id": fid, "geometry": {"type": "Point", "coordinates": [lon, lat]}, "properties": props}


def write(path, value):
    path.write_text(json.dumps(value), encoding="utf-8")
    return path


def test_validate_point_collection_requires_unique_ids_and_wgs84(tmp_path):
    path = write(tmp_path / "points.geojson", {
        "type": "FeatureCollection",
        "features": [feature(1, -80.1, 26.1, {"OBJECTID": 1, "X": -80.1, "Y": 26.1})]
    })
    result = validate_point_collection(path, "OBJECTID", ("X", "Y"))
    assert len(result["features"]) == 1


def test_validate_point_collection_rejects_coordinate_mismatch(tmp_path):
    path = write(tmp_path / "points.geojson", {
        "type": "FeatureCollection",
        "features": [feature(1, -80.1, 26.1, {"OBJECTID": 1, "X": -80.2, "Y": 26.1})]
    })
    with pytest.raises(ValueError, match="does not match"):
        validate_point_collection(path, "OBJECTID", ("X", "Y"))


def test_build_copies_complete_source_features_and_writes_manifest(tmp_path):
    dep = write(tmp_path / "dep.geojson", {
        "type": "FeatureCollection",
        "features": [feature(7, -80.1, 26.1, {"OBJECTID": 7, "X_LONGITUDE": -80.1, "Y_LATITUDE": 26.1, "FISHING_PIER": " "})]
    })
    fwc = write(tmp_path / "fwc.geojson", {
        "type": "FeatureCollection",
        "features": [feature(9, -80.2, 26.2, {"FID": 9, "LonDD": -80.2, "LatDD": 26.2, "Name": "Example Pier", "Status": "Open"})]
    })
    dep_summary = write(tmp_path / "dep-summary.json", {"status": "complete", "feature_count": 1, "publisher": "DEP", "county_counts": {"Broward": 1}})
    fwc_summary = write(tmp_path / "fwc-summary.json", {"status": "complete", "feature_count": 1, "source": "FWC", "county_counts": {"Broward": 1}})
    out = tmp_path / "out"
    manifest = build(dep, dep_summary, fwc, fwc_summary, out)
    assert json.loads((out / "dep_public_beach_access.geojson").read_text())["features"][0]["properties"]["FISHING_PIER"] == " "
    assert json.loads((out / "fwc_pier_finder_south_florida.geojson").read_text())["features"][0]["properties"]["Name"] == "Example Pier"
    assert manifest["status"] == "research_only"
    assert manifest["layers"]["dep_public_beach_access"]["feature_count"] == 1
    assert manifest["layers"]["fwc_fishing_structures"]["feature_count"] == 1
    assert (out / "coastal_access_map_layers.json").exists()


def test_build_fails_when_source_summary_is_incomplete(tmp_path):
    dep = write(tmp_path / "dep.geojson", {"type": "FeatureCollection", "features": []})
    fwc = write(tmp_path / "fwc.geojson", {"type": "FeatureCollection", "features": []})
    dep_summary = write(tmp_path / "dep-summary.json", {"status": "partial", "feature_count": 0})
    fwc_summary = write(tmp_path / "fwc-summary.json", {"status": "complete", "feature_count": 0})
    with pytest.raises(ValueError, match="complete status"):
        build(dep, dep_summary, fwc, fwc_summary, tmp_path / "out")

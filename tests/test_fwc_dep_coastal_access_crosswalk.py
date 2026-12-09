import json

import pytest

from scripts.crosswalk_fwc_dep_coastal_access import (
    build_report,
    haversine_m,
    point_coordinates,
    summarize_fwc_dep,
)


def feature(fid, name, lon, lat, **properties):
    return {
        "type": "Feature",
        "geometry": {"type": "Point", "coordinates": [lon, lat]},
        "properties": {"FID": fid, "Name": name, **properties},
    }


def test_point_coordinates_rejects_invalid_geojson_point():
    with pytest.raises(ValueError):
        point_coordinates({"geometry": {"type": "Polygon", "coordinates": []}})
    with pytest.raises(ValueError):
        point_coordinates({"geometry": {"type": "Point", "coordinates": [181, 25]}})


def test_haversine_distance_is_zero_for_same_point():
    assert haversine_m((-80.0, 25.0), (-80.0, 25.0)) == 0


def test_fwc_dep_crosswalk_reports_nearest_candidate_and_thresholds():
    fwc = [feature(1, "Pier", -80.0, 25.0)]
    dep = [
        feature(10, "Nearby access", -80.0001, 25.0, OBJECTID=10, ACCESS_NAME="Nearby access", COUNTY="Broward"),
        feature(11, "Far access", -80.1, 25.0, OBJECTID=11, ACCESS_NAME="Far access", COUNTY="Broward"),
    ]
    result = summarize_fwc_dep(fwc, dep)
    assert result["fwc_records_with_nearest_dep_point_within_threshold"]["100"] == 1
    assert result["nearest_dep_candidates"][0]["nearest_dep_objectid"] == 10
    assert result["nearest_dep_candidates"][0]["interpretation"] == "proximity_candidate_only_not_same_site_or_permission_evidence"


def test_coordinate_audit_preserves_attribute_discrepancies_and_colocation(tmp_path):
    from scripts.crosswalk_fwc_dep_coastal_access import coordinate_audit

    fwc = [
        feature(1, "A", -80.0, 25.0, LonDD=-80.0, LatDD=25.0),
        feature(2, "B", -80.0, 25.0, LonDD=-80.1, LatDD=25.0),
    ]
    result = coordinate_audit(fwc)
    assert result["geometry_attribute_discrepancies"][0]["fid"] == 2
    assert result["exact_colocated_coordinate_groups"][0]["fids"] == [1, 2]


def test_monroe_candidate_crosswalk_uses_locator_coordinates(tmp_path):
    from scripts.crosswalk_fwc_dep_coastal_access import summarize_monroe_candidates

    candidate_path = tmp_path / "candidates.json"
    candidate_path.write_text(json.dumps({
        "destinations": [{
            "id": "candidate-1",
            "name": "Candidate Pier",
            "county": "Monroe",
            "source_map_reference_point": {
                "coordinates": [-80.0, 25.0],
                "geometry_status": "source_map_locator_only",
            },
        }]
    }))
    fwc = [feature(9, "Pier", -80.0001, 25.0, County="Monroe")]
    result = summarize_monroe_candidates(fwc, candidate_path)
    assert result["candidate_locators_with_nearest_fwc_record_within_threshold"]["100"] == 1
    assert result["nearest_fwc_candidates"][0]["fwc_fid"] == 9

"""Tests for the research-only coastal access verification matrix."""
import json

from scripts.build_coastal_access_verification_matrix import build_matrix


def feature(fid, name, lon, lat, **properties):
    return {
        "type": "Feature",
        "geometry": {"type": "Point", "coordinates": [lon, lat]},
        "properties": {"FID": fid, "Name": name, **properties},
    }


def test_matrix_keeps_access_permission_and_ecology_separate():
    fwc = [feature(1, "Test Pier", -80.0, 25.0, County="Miami-Dade",
                   Pier_Jetty="Fishing Pier", Managing_E="City", Hours="Dawn to dusk")]
    dep = [feature(10, "Beach Access", -80.0001, 25.0, OBJECTID=10,
                   ACCESS_NAME="Beach Access", COUNTY="Miami-Dade",
                   ACCESS_STATUS="Full Access", FISHING_PIER="Yes")]
    candidates = {"destinations": [{
        "id": "candidate-one", "name": "Candidate One", "county": "Monroe",
        "source_label": "Regional guidance",
    }]}
    crosswalk = {
        "fwc_dep_spatial_crosswalk": {"nearest_dep_candidates": [{
            "fwc_fid": 1, "nearest_dep_objectid": 10, "nearest_dep_name": "Beach Access",
            "nearest_dep_county": "Miami-Dade", "distance_m": 10.0,
        }]},
        "monroe_named_candidate_crosswalk": {"nearest_fwc_candidates": []},
        "fwc_coordinate_audit": {"geometry_attribute_discrepancies": [],
                                  "exact_colocated_coordinate_groups": []},
    }
    result = build_matrix(fwc, dep, candidates, crosswalk)
    site = result["sites"][0]
    assert site["nearest_dep_access_reference"]["distance_m"] == 10.0
    assert site["verification"]["public_access"] == "unknown"
    assert site["verification"]["fishing_permission"] == "unknown_pending_current_authority_check"
    assert site["verification"]["production_eligible"] is False
    assert result["supporting_public_access_references"][0]["fishing_pier_amenity_source_value"] == "Yes"
    assert result["named_destination_candidates"][0]["verification"]["site_specific_species_evidence"] == "not_established_by_regional_guidance"


def test_matrix_flags_coordinate_and_colocation_issues_without_reconciling():
    fwc = [
        feature(85, "East", -80.0, 25.0, County="Monroe"),
        feature(86, "West", -80.0, 25.0, County="Monroe"),
        feature(709, "West Pier", -80.1, 26.0, County="Broward"),
    ]
    crosswalk = {
        "fwc_dep_spatial_crosswalk": {"nearest_dep_candidates": []},
        "monroe_named_candidate_crosswalk": {"nearest_fwc_candidates": []},
        "fwc_coordinate_audit": {
            "geometry_attribute_discrepancies": [{"fid": 709}],
            "exact_colocated_coordinate_groups": [{"fids": [85, 86]}],
        },
    }
    result = build_matrix(fwc, [], {"destinations": []}, crosswalk)
    by_id = {site["id"]: site for site in result["sites"]}
    assert "geometry_vs_londd_latdd_discrepancy" in by_id["fwc-pier-finder:709"]["review_flags"]
    assert "exact_coordinate_shared_with_other_source_record" in by_id["fwc-pier-finder:85"]["review_flags"]
    assert "exact_coordinate_shared_with_other_source_record" in by_id["fwc-pier-finder:86"]["review_flags"]
    assert len(result["sites"]) == 3

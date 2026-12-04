import numpy as np

from pipeline.bonefish_shadow import nearest_regional_context, build_bonefish_shadow_observations


def test_nearest_regional_context_reports_distance_and_resolution_sensitivity():
    lats = np.array([25.0, 25.1, 25.2])
    lons = np.array([-80.2, -80.1, -80.0])
    values = np.arange(9, dtype=float).reshape(3, 3)
    result = nearest_regional_context(
        {"name": "Test Flat", "lat": 25.01, "lon": -80.19},
        values, lats, lons, source={"dataset": "test"},
    )
    assert result["status"] == "regional_context"
    assert result["value"] == 0.0
    assert result["distance_to_site_km"] > 0
    assert result["source"]["dataset"] == "test"
    assert [row["grid_diagonal_multiplier"] for row in result["candidate_window_sensitivity"]] == [0.5, 1.0, 1.5]
    assert all("not necessarily native" in result["aligned_grid_spacing"]["meaning"] for _ in [0])


def test_nearest_regional_context_does_not_convert_missing_cells_to_zero():
    result = nearest_regional_context(
        {"name": "Unknown", "lat": 25.0, "lon": -80.0},
        np.full((2, 2), np.nan), np.array([24.9, 25.1]), np.array([-80.1, -79.9]),
    )
    assert result["status"] == "unknown"
    assert result["value"] is None
    assert result["reason"] == "no_valid_grid_cells"


def test_nearest_regional_context_rejects_malformed_grid():
    result = nearest_regional_context(
        {"name": "Bad", "lat": 25.0, "lon": -80.0},
        np.ones((2, 2)), np.array([25.0]), np.array([-80.0]),
    )
    assert result["status"] == "invalid"
    assert result["reason"] == "grid_shape_mismatch"


def test_bonefish_shadow_keeps_dimensions_unweighted_and_unknowns_explicit():
    diagnostics = {"sites": [{
        "name": "Test Flat", "kind": "flat", "lat": 25.01, "lon": -80.09, "radius_km": 1.5,
        "benthic_habitat": {"status": "mapped", "mapped_coverage": 0.9,
                            "categories": {"seagrass": 0.5, "soft_bottom": 0.4}},
        "layers": {"depth_m": {"status": "unknown", "reason": "no_grid_cell_centers_inside_site_buffer"}},
    }]}
    layers = {
        "lats": np.array([25.0, 25.1]), "lons": np.array([-80.1, -80.0]),
        "sst_c": np.ones((2, 2)) * 27,
        "chlorophyll": np.ones((2, 2)) * 1.2,
        "current_speed": np.ones((2, 2)) * 0.1,
    }
    result = build_bonefish_shadow_observations(diagnostics, layers, {}, generated_utc="2026-12-04T00:00:00Z")
    site = result["sites"][0]
    assert result["species"] == "Albula vulpes"
    assert result["safeguards"]["weighted"] is False
    assert site["dimensions"]["shallow_flat_foraging"]["seagrass_coverage"] == 0.5
    assert site["dimensions"]["channel_or_deeper_refuge"]["status"] == "not_established"
    assert site["dimensions"]["thermal_context"]["status"] == "regional_context_only"
    assert site["dimensions"]["productivity_context"]["status"] == "regional_context_only"
    assert site["dimensions"]["surface_transport_context"]["status"] == "regional_context_only"


def test_unmapped_habitat_remains_unknown_not_absent():
    diagnostics = {"sites": [{
        "name": "Unknown Flat", "kind": "flat", "radius_km": 1.5,
        "benthic_habitat": {"status": "unknown"},
        "layers": {},
    }]}
    result = build_bonefish_shadow_observations(diagnostics, None, {})
    shallow = result["sites"][0]["dimensions"]["shallow_flat_foraging"]
    assert shallow["status"] == "unknown"
    assert shallow["seagrass_coverage"] is None
    assert result["sites"][0]["dimensions"]["thermal_context"]["status"] == "unknown"

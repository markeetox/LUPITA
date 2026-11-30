import numpy as np

from pipeline.site_sampling import sample_site_grid_layer


def _grid():
    lats = np.array([25.0, 25.01, 25.02])
    lons = np.array([-80.02, -80.01, -80.0])
    values = np.array([
        [1.0, 2.0, 3.0],
        [4.0, np.nan, 6.0],
        [7.0, 8.0, 9.0],
    ])
    return values, lats, lons


def test_site_grid_sample_reports_coverage_statistics_and_provenance():
    values, lats, lons = _grid()
    site = {"name": "Test Inlet", "lat": 25.01, "lon": -80.01, "radius_km": 1.7}
    source = {
        "dataset": "example-grid",
        "timestamp": "2026-11-30T00:00:00Z",
        "vertical_layer": "surface",
        "native_resolution_m": 1000,
    }

    result = sample_site_grid_layer(site, values, lats, lons, source=source)

    assert result["status"] == "sampled"
    assert result["total_cells"] == 9
    assert result["valid_cells"] == 8
    assert result["unknown_cells"] == 1
    assert result["valid_coverage"] == round(8 / 9, 4)
    assert result["statistics"]["median"] == 5.0
    assert result["nearest_valid_cell_km"] == 1.009
    assert result["source"] == source
    assert result["aligned_grid_spacing"]["max_axis_spacing_m"] > 1000


def test_missing_layer_is_unknown_and_preserves_reason():
    site = {"name": "No Data Site", "lat": 25.0, "lon": -80.0}

    result = sample_site_grid_layer(site, None, None, None)

    assert result["status"] == "unknown"
    assert result["valid_coverage"] is None
    assert result["reason"] == "layer_or_grid_unavailable"
    assert "not evidence" in result["unknown_semantics"]


def test_no_cells_inside_buffer_does_not_substitute_nearest_cell():
    values = np.ones((2, 2))
    lats = np.array([25.0, 25.1])
    lons = np.array([-80.0, -79.9])
    site = {"name": "Between Cells", "lat": 25.05, "lon": -79.95, "radius_km": 0.1}

    result = sample_site_grid_layer(site, values, lats, lons)

    assert result["status"] == "unknown"
    assert result["total_cells"] == 0
    assert result["valid_cells"] == 0
    assert result["reason"] == "no_grid_cell_centers_inside_site_buffer"


def test_cells_outside_site_buffer_do_not_contribute_to_coverage():
    values = np.ones((3, 3))
    lats = np.array([25.0, 25.01, 25.02])
    lons = np.array([-80.02, -80.01, -80.0])
    site = {"name": "Small Buffer", "lat": 25.01, "lon": -80.01, "radius_km": 0.2}

    result = sample_site_grid_layer(site, values, lats, lons)

    assert result["status"] == "sampled"
    assert result["total_cells"] == 1
    assert result["valid_cells"] == 1
    assert result["valid_coverage"] == 1.0


def test_shape_mismatch_is_invalid_not_silently_resampled():
    site = {"name": "Bad Grid", "lat": 25.0, "lon": -80.0}

    result = sample_site_grid_layer(site, np.ones((2, 2)), np.array([25.0]), np.array([-80.0]))

    assert result["status"] == "invalid"
    assert result["reason"] == "grid_shape_mismatch"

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


def test_grid_sampling_crops_axes_without_changing_buffer_statistics():
    values, lats, lons = _grid()
    site = {"name": "Cropped", "lat": 25.01, "lon": -80.01, "radius_km": 1.7}
    result = sample_site_grid_layer(site, values, lats, lons)
    assert result["status"] == "sampled"
    assert result["total_cells"] == 9
    assert result["valid_cells"] == 8
    assert result["statistics"]["median"] == 5.0


def test_named_site_diagnostics_are_research_only_and_filter_to_south_florida():
    from pipeline.site_sampling import build_named_site_layer_diagnostics

    values, lats, lons = _grid()
    sites = [
        {"name": "Government Cut", "kind": "inlet", "lat": 25.01, "lon": -80.01, "radius_km": 1.7},
        {"name": "Safety Valve Flats", "kind": "flat", "lat": 25.01, "lon": -80.01, "radius_km": 1.7},
        {"name": "West Coast", "kind": "inlet", "lat": 27.0, "lon": -90.0, "radius_km": 1.7},
        {"name": "Bridge", "kind": "channel_bridge", "lat": 25.01, "lon": -80.01, "radius_km": 1.7},
    ]
    layers = {
        "lats": lats, "lons": lons, "sst_c": values,
        "times": {"sst": "2026-12-04T12:00:00Z"},
        "datasets": {"sst": "test-sst"},
    }
    result = build_named_site_layer_diagnostics(
        sites, layers, {"erddap": {"sst": {"stride": {"latitude": 5, "longitude": 5}}}},
        generated_utc="2026-12-04T12:00:00Z",
    )
    assert result["status"] == "complete"
    assert result["site_count"] == 2
    assert {row["name"] for row in result["sites"]} == {"Government Cut", "Safety Valve Flats"}
    assert result["purpose"].startswith("research_only")
    assert "scores" not in result
    assert "weight" not in result
    assert result["sites"][0]["layers"]["sst_c"]["source"]["dataset"] == "test-sst"


def test_chlorophyll_diagnostics_use_primary_grid_before_alignment():
    from pipeline.site_sampling import build_named_site_layer_diagnostics

    site = {"name": "Test Flat", "kind": "flat", "lat": 25.0, "lon": -80.0, "radius_km": 2.0}
    native_lats = np.array([24.99, 25.0, 25.01])
    native_lons = np.array([-80.01, -80.0, -79.99])
    native = np.full((3, 3), 2.0)
    aligned = np.full((2, 2), 99.0)
    layers = {
        "lats": np.array([24.9, 25.1]), "lons": np.array([-80.1, -79.9]),
        "sst_c": aligned, "chlorophyll": aligned, "chl_raw": (native_lats, native_lons, native),
        "chlorophyll_info": {"primary_dataset": "native-chl", "primary_time": "2026-12-04T10:00:00Z"},
        "times": {}, "datasets": {},
    }
    result = build_named_site_layer_diagnostics([site], layers)
    sample = result["sites"][0]["layers"]["chlorophyll"]
    assert sample["source"]["grid_role"] == "primary_source_grid_before_alignment"
    assert sample["source"]["dataset"] == "native-chl"
    assert sample["statistics"]["median"] == 2.0


def test_unavailable_named_site_layers_remain_unknown_not_zero():
    from pipeline.site_sampling import build_named_site_layer_diagnostics

    site = {"name": "No Data Flat", "kind": "flat", "lat": 25.0, "lon": -80.0}
    result = build_named_site_layer_diagnostics([site], {"lats": np.array([25.0]), "lons": np.array([-80.0])})
    for sample in result["sites"][0]["layers"].values():
        assert sample["status"] == "unknown"
        assert sample["statistics"] is None
        assert sample["valid_coverage"] is None


def test_invalid_site_coordinates_return_unknown_diagnostic_status_without_exception():
    values, lats, lons = _grid()
    result = sample_site_grid_layer(
        {"name": "Invalid", "lat": None, "lon": "not-a-coordinate"},
        values, lats, lons,
    )
    assert result["status"] == "invalid"
    assert result["reason"] == "invalid_site_or_grid_coordinates"


def test_named_site_diagnostics_include_existing_fwc_habitat_without_scoring():
    from pipeline.site_sampling import build_named_site_layer_diagnostics

    site = {"name": "Safety Valve Flats", "kind": "flat", "lat": 25.67, "lon": -80.165}
    habitat = {
        "Safety Valve Flats": {
            "status": "mapped", "mapped_coverage": 0.92,
            "categories": {"seagrass": 0.754, "soft_bottom": 0.166},
            "composition": {"seagrass": 0.82, "soft_bottom": 0.18},
            "sample_resolution_m": 250,
        }
    }
    layers = {
        "lats": np.array([25.67]), "lons": np.array([-80.165]),
        "habitat_info": {
            "dataset": "FWC Unified Reef Map", "version": "2.2",
            "release_date": "2025-01", "class_field": "FIRST_ClassLv0",
            "sample_cell_km": 0.25,
        },
        "habitat_polygons": [],
    }
    result = build_named_site_layer_diagnostics([site], layers, site_habitat=habitat)
    row = result["sites"][0]
    assert row["benthic_habitat"]["mapped_coverage"] == 0.92
    assert row["benthic_habitat"]["composition"]["seagrass"] == 0.82
    assert result["benthic_habitat_source"]["dataset"] == "FWC Unified Reef Map"
    assert result["benthic_habitat_source"]["sample_resolution_m"] == 250
    assert "scores" not in row["benthic_habitat"]


def test_unavailable_fwc_habitat_remains_unknown_not_unmapped_absence():
    from pipeline.site_sampling import build_named_site_layer_diagnostics

    site = {"name": "Unknown Flat", "kind": "flat", "lat": 25.0, "lon": -80.0}
    result = build_named_site_layer_diagnostics([site], {"lats": np.array([25.0]), "lons": np.array([-80.0])})
    assert result["sites"][0]["benthic_habitat"]["status"] == "unknown"
    assert result["benthic_habitat_source"]["status"] == "unknown"

"""Research-only Bonefish shadow observations; never used by production scoring."""
from __future__ import annotations

import math

import numpy as np


def _grid_spacing(lats: np.ndarray, lons: np.ndarray, latitude: float) -> dict:
    lat_step = float(np.median(np.abs(np.diff(lats)))) if len(lats) > 1 else None
    lon_step = float(np.median(np.abs(np.diff(lons)))) if len(lons) > 1 else None
    lat_m = lat_step * 111_320.0 if lat_step is not None else None
    lon_m = lon_step * 111_320.0 * math.cos(math.radians(latitude)) if lon_step is not None else None
    axes = [v for v in (lat_m, lon_m) if v is not None]
    diagonal = math.hypot(lat_m, lon_m) if lat_m is not None and lon_m is not None else None
    return {
        "latitude_spacing_m": round(lat_m, 1) if lat_m is not None else None,
        "longitude_spacing_m": round(lon_m, 1) if lon_m is not None else None,
        "max_axis_spacing_m": round(max(axes), 1) if axes else None,
        "cell_diagonal_m": round(diagonal, 1) if diagonal is not None else None,
        "meaning": "Spacing of the supplied/aligned grid, not necessarily native source resolution.",
    }


def nearest_regional_context(site: dict, values, lats, lons, *, source: dict | None = None) -> dict:
    """Return nearest finite grid observation plus transparent resolution-window sensitivity.

    This deliberately does not call the nearest cell a local site measurement. The
    three candidate windows are diagnostics (0.5x, 1x, 1.5x grid-cell diagonal),
    not an adopted inclusion threshold or suitability rule.
    """
    result = {
        "status": "unknown",
        "site": site.get("name") or site.get("id") or "unnamed site",
        "value": None,
        "distance_to_site_km": None,
        "cell_center": None,
        "aligned_grid_spacing": None,
        "candidate_window_sensitivity": [],
        "source": dict(source or {}),
        "semantics": "Nearest valid grid cell is regional context, not a local measurement, interpolation, or evidence of habitat/fish presence.",
    }
    if values is None or lats is None or lons is None:
        result["reason"] = "layer_or_grid_unavailable"
        return result
    data = np.asarray(values, dtype=float)
    lat_axis, lon_axis = np.asarray(lats, dtype=float), np.asarray(lons, dtype=float)
    if data.ndim != 2 or data.shape != (len(lat_axis), len(lon_axis)) or not len(lat_axis) or not len(lon_axis):
        result.update(status="invalid", reason="grid_shape_mismatch")
        return result
    try:
        lat, lon = float(site["lat"]), float(site["lon"])
    except (KeyError, TypeError, ValueError):
        result.update(status="invalid", reason="invalid_site_coordinates")
        return result
    if not math.isfinite(lat) or not math.isfinite(lon):
        result.update(status="invalid", reason="invalid_site_coordinates")
        return result

    result["aligned_grid_spacing"] = _grid_spacing(lat_axis, lon_axis, lat)
    valid = np.isfinite(data)
    if not valid.any():
        result["reason"] = "no_valid_grid_cells"
        return result

    # Equirectangular distance is sufficient for the short South Florida context window.
    yy, xx = np.meshgrid(lat_axis, lon_axis, indexing="ij")
    dy = (yy - lat) * 111.32
    dx = (xx - lon) * 111.32 * math.cos(math.radians(lat))
    distances = np.hypot(dy, dx)
    distances[~valid] = np.inf
    flat_index = int(np.argmin(distances))
    i, j = np.unravel_index(flat_index, data.shape)
    distance_km = float(distances[i, j])
    if not math.isfinite(distance_km):
        result["reason"] = "no_valid_grid_cells"
        return result

    spacing = result["aligned_grid_spacing"]
    diagonal_m = spacing.get("cell_diagonal_m")
    sensitivity = []
    if diagonal_m is not None:
        for multiplier in (0.5, 1.0, 1.5):
            window_m = diagonal_m * multiplier
            sensitivity.append({
                "grid_diagonal_multiplier": multiplier,
                "candidate_window_km": round(window_m / 1000.0, 3),
                "nearest_cell_within_window": distance_km * 1000.0 <= window_m,
                "interpretation": "Sensitivity diagnostic only; no window is selected as a scientific inclusion threshold.",
            })
    result.update(
        status="regional_context",
        value=round(float(data[i, j]), 6),
        distance_to_site_km=round(distance_km, 3),
        cell_center={"lat": round(float(lat_axis[i]), 6), "lon": round(float(lon_axis[j]), 6)},
        candidate_window_sensitivity=sensitivity,
    )
    return result


def _layer_freshness(data_quality: dict, layer: str) -> dict:
    state = (data_quality or {}).get("layers", {}).get(layer, {})
    return {
        "layer_status": state.get("status", "unknown"),
        "freshness": state.get("freshness"),
        "primary_freshness": state.get("primary_freshness"),
        "selected_source": state.get("selected_source"),
        "dataset": state.get("dataset"),
        "time": state.get("time") or state.get("primary_time"),
    }


def build_bonefish_shadow_observations(
    named_site_diagnostics: dict,
    layers: dict | None,
    data_quality: dict | None,
    *,
    generated_utc: str | None = None,
) -> dict:
    """Build raw, unweighted Bonefish observations for the South Florida pilot sites."""
    layers = layers or {}
    data_quality = data_quality or {}
    rows = []
    for site_row in named_site_diagnostics.get("sites", []):
        habitat = site_row.get("benthic_habitat") or {}
        habitat_status = habitat.get("status", "unknown")
        habitat_categories = habitat.get("categories") or {}
        shallow = {
            "status": "descriptive_context" if habitat_status == "mapped" else "unknown",
            "evidence_class": "broad_habitat_association",
            "mapped_coverage": habitat.get("mapped_coverage"),
            "seagrass_coverage": habitat_categories.get("seagrass"),
            "soft_bottom_coverage": habitat_categories.get("soft_bottom"),
            "source_status": habitat_status,
            "limitation": "FWC Level 0 classes do not resolve sand versus mud, seagrass density or patch structure, prey availability, or Bonefish occupancy.",
        }
        local_layers = site_row.get("layers") or {}
        depth = local_layers.get("depth_m") or {}
        channel = {
            "status": "not_established",
            "evidence_class": "telemetry_supported_habitat_dimension",
            "local_depth_observation": depth,
            "reason": "A depth-grid summary alone does not establish a connected channel, refuge, or fish use. ETOPO scale and channel geometry must be demonstrated before this dimension can be interpreted.",
        }
        regional = {}
        if layers.get("sst_c") is not None:
            regional["sst"] = nearest_regional_context(
                site_row, layers.get("sst_c"), layers.get("lats"), layers.get("lons"),
                source={**_layer_freshness(data_quality, "sst"), "source_kind": "satellite_surface_temperature"},
            )
        else:
            regional["sst"] = nearest_regional_context(
                site_row, None, None, None, source=_layer_freshness(data_quality, "sst"))
        chl_raw = layers.get("chl_raw")
        if chl_raw is not None:
            chl_lats, chl_lons, chl_values = chl_raw
        else:
            chl_lats, chl_lons, chl_values = layers.get("lats"), layers.get("lons"), layers.get("chlorophyll")
        regional["chlorophyll"] = nearest_regional_context(
            site_row, chl_values, chl_lats, chl_lons,
            source={**_layer_freshness(data_quality, "chlorophyll"), "source_kind": "satellite_chlorophyll",
                    "grid_role": "primary_source_grid" if chl_raw is not None else "aligned_grid"},
        )
        regional["surface_current_speed"] = nearest_regional_context(
            site_row, layers.get("current_speed"), layers.get("lats"), layers.get("lons"),
            source={**_layer_freshness(data_quality, "currents"), "source_kind": "near_surface_current"},
        )
        rows.append({
            "site": site_row.get("name"),
            "site_kind": site_row.get("kind"),
            "site_radius_km": site_row.get("radius_km"),
            "dimensions": {
                "shallow_flat_foraging": shallow,
                "channel_or_deeper_refuge": channel,
                "spawning_movement": {
                    "status": "life_history_note_only",
                    "evidence_class": "regional_life_history",
                    "reported_season": "November-May",
                    "limitation": "Seasonal life-history context only; no South Florida spawning route, site geometry, or offshore connectivity observation is established by this pilot.",
                },
                "thermal_context": {
                    "status": "regional_context_only" if regional["sst"]["status"] == "regional_context" else "unknown",
                    "observation": regional["sst"],
                    "limitation": "Surface temperature is not a validated South Florida adult preference curve or water-column temperature.",
                },
                "productivity_context": {
                    "status": "regional_context_only" if regional["chlorophyll"]["status"] == "regional_context" else "unknown",
                    "observation": regional["chlorophyll"],
                    "limitation": "Chlorophyll is broad productivity context, not a direct prey measurement.",
                },
                "surface_transport_context": {
                    "status": "regional_context_only" if regional["surface_current_speed"]["status"] == "regional_context" else "unknown",
                    "observation": regional["surface_current_speed"],
                    "limitation": "Surface currents are not bottom currents or direct prey-aggregation observations.",
                },
            },
        })
    return {
        "schema_version": 1,
        "species": "Albula vulpes",
        "model_stage": "research_shadow_observations",
        "status": "complete" if rows else "unavailable",
        "generated_utc": generated_utc,
        "site_count": len(rows),
        "sites": rows,
        "safeguards": {
            "weighted": False,
            "scores": False,
            "probabilities": False,
            "rankings": False,
            "production_consumed": False,
            "missing_data_means_absence": False,
            "interpretation": "Raw evidence-tagged observations only. No suitability, occupancy, feeding, catch, or probability estimate is produced.",
        },
    }

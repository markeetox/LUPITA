"""Non-scoring diagnostics for gridded environmental layers at named sites.

This module deliberately does not produce suitability scores or infer absence from
missing cells. It summarizes the support available inside a site's radius so
model-development and validation workflows can inspect coverage before factors
are designed or activated.
"""
from __future__ import annotations

import math

import numpy as np

from pipeline.habitat import sample_sites as sample_benthic_sites


def _grid_spacing_m(lats: np.ndarray, lons: np.ndarray, latitude: float) -> dict:
    """Return aligned-grid spacing; this is not necessarily native source resolution."""
    lat_step = float(np.median(np.abs(np.diff(lats)))) if len(lats) > 1 else None
    lon_step = float(np.median(np.abs(np.diff(lons)))) if len(lons) > 1 else None
    lat_m = lat_step * 111_320.0 if lat_step is not None else None
    lon_m = lon_step * 111_320.0 * max(0.0, math.cos(math.radians(latitude))) if lon_step is not None else None
    known = [value for value in (lat_m, lon_m) if value is not None]
    return {
        "latitude_spacing_m": round(lat_m, 1) if lat_m is not None else None,
        "longitude_spacing_m": round(lon_m, 1) if lon_m is not None else None,
        "max_axis_spacing_m": round(max(known), 1) if known else None,
        "meaning": "Aligned grid spacing, not necessarily native source resolution."
    }


def sample_site_grid_layer(
    site: dict,
    values: np.ndarray | None,
    lats: np.ndarray | None,
    lons: np.ndarray | None,
    *,
    source: dict | None = None,
    radius_km: float | None = None,
) -> dict:
    """Summarize finite grid cells whose centers fall inside a site's circular buffer.

    No nearest-cell substitution is made. If no grid-cell centers fall inside the
    buffer, or the layer has no valid values there, the result remains unknown.
    """
    source = dict(source or {})
    name = str(site.get("name") or site.get("id") or "unnamed site")
    radius = max(0.0, float(radius_km if radius_km is not None else site.get("radius_km", 1.5)))
    result = {
        "site": name,
        "status": "unknown",
        "radius_km": radius,
        "total_cells": 0,
        "valid_cells": 0,
        "unknown_cells": 0,
        "valid_coverage": None,
        "statistics": None,
        "nearest_valid_cell_km": None,
        "aligned_grid_spacing": None,
        "source": source,
        "unknown_semantics": "Missing or unmapped values are unknown, not evidence of habitat or environmental absence."
    }
    if values is None or lats is None or lons is None:
        result["reason"] = "layer_or_grid_unavailable"
        return result

    data = np.asarray(values, dtype=float)
    lat_axis = np.asarray(lats, dtype=float)
    lon_axis = np.asarray(lons, dtype=float)
    if data.shape != (len(lat_axis), len(lon_axis)) or data.ndim != 2:
        result["status"] = "invalid"
        result["reason"] = "grid_shape_mismatch"
        return result
    if not len(lat_axis) or not len(lon_axis):
        result["status"] = "invalid"
        result["reason"] = "invalid_site_or_grid_coordinates"
        return result

    try:
        lat, lon = float(site["lat"]), float(site["lon"])
    except (KeyError, TypeError, ValueError):
        result["status"] = "invalid"
        result["reason"] = "invalid_site_or_grid_coordinates"
        return result
    if not math.isfinite(lat) or not math.isfinite(lon):
        result["status"] = "invalid"
        result["reason"] = "invalid_site_or_grid_coordinates"
        return result

    cos_lat = max(0.0, math.cos(math.radians(lat)))
    lat_delta = radius / 111.32
    lon_delta = radius / max(1e-9, 111.32 * cos_lat)
    i_idx = np.flatnonzero(np.abs(lat_axis - lat) <= lat_delta)
    j_idx = np.flatnonzero(np.abs(lon_axis - lon) <= lon_delta)
    result["aligned_grid_spacing"] = _grid_spacing_m(lat_axis, lon_axis, lat)
    if not len(i_idx) or not len(j_idx):
        result["reason"] = "no_grid_cell_centers_inside_site_buffer"
        return result

    local_lats, local_lons = lat_axis[i_idx], lon_axis[j_idx]
    local_data = data[np.ix_(i_idx, j_idx)]
    yy, xx = np.meshgrid(local_lats, local_lons, indexing="ij")
    distance = np.sqrt(((yy - lat) * 111.32) ** 2 + ((xx - lon) * 111.32 * cos_lat) ** 2)
    inside = distance <= radius
    total = int(inside.sum())
    valid = inside & np.isfinite(local_data)
    count = int(valid.sum())
    result.update(
        total_cells=total,
        valid_cells=count,
        unknown_cells=total - count,
        valid_coverage=round(count / total, 4) if total else None,
        aligned_grid_spacing=_grid_spacing_m(lat_axis, lon_axis, lat),
    )
    if total == 0:
        result["reason"] = "no_grid_cell_centers_inside_site_buffer"
        return result
    if count == 0:
        result["reason"] = "no_valid_layer_cells_inside_site_buffer"
        return result

    samples = local_data[valid]
    nearest_distance = float(np.min(distance[valid]))
    result.update(
        status="sampled",
        nearest_valid_cell_km=round(nearest_distance, 3),
        statistics={
            "min": round(float(np.min(samples)), 6),
            "p10": round(float(np.percentile(samples, 10)), 6),
            "median": round(float(np.median(samples)), 6),
            "p90": round(float(np.percentile(samples, 90)), 6),
            "max": round(float(np.max(samples)), 6),
        },
    )
    return result

def build_named_site_layer_diagnostics(
    sites: list[dict],
    layers: dict,
    sources: dict | None = None,
    *,
    generated_utc: str | None = None,
    region_bounds: tuple[float, float, float, float] = (24.0, 28.0, -83.0, -79.0),
    site_kinds: tuple[str, ...] = ("inlet", "cut", "flat"),
    site_habitat: dict | None = None,
) -> dict:
    """Build a South Florida site-by-layer coverage inventory without scoring."""
    sources = sources or {}
    erddap = sources.get("erddap", {})
    lats, lons = layers.get("lats"), layers.get("lons")
    times, datasets = layers.get("times") or {}, layers.get("datasets") or {}
    bathy_info = layers.get("bathymetry_info") or {}
    chl_info = layers.get("chlorophyll_info") or {}
    current_info = layers.get("currents_info") or {}

    def meta(dataset, observed_at, source_kind, config=None, **extra):
        config = config or {}
        value = {
            "dataset": dataset,
            "observed_at": observed_at,
            "source_kind": source_kind,
            "configured_stride": config.get("stride"),
            "native_resolution_note": config.get("note"),
        }
        value.update(extra)
        return value

    chl_raw = layers.get("chl_raw")
    if chl_raw is not None:
        chl_lats, chl_lons, chl_values = chl_raw
        chl_grid_role = "primary_source_grid_before_alignment"
    else:
        chl_values, chl_lats, chl_lons = layers.get("chlorophyll"), lats, lons
        chl_grid_role = "aligned_final_grid; may include gap-filled estimates"

    specs = {
        "sst_c": (layers.get("sst_c"), lats, lons,
                  meta(datasets.get("sst") or erddap.get("sst", {}).get("dataset"), times.get("sst"),
                       "satellite_surface_temperature_grid", erddap.get("sst"), grid_role="sst_reference_grid")),
        "sst_gradient": (layers.get("sst_gradient"), lats, lons,
                         meta("derived from SST", times.get("sst"), "derived",
                              erddap.get("sst"), derived_from=["sst_c"])),
        "chlorophyll": (chl_values, chl_lats, chl_lons,
                        meta(chl_info.get("primary_dataset") or datasets.get("chlorophyll") or erddap.get("chlorophyll", {}).get("dataset"),
                             chl_info.get("primary_time") or times.get("chlorophyll"),
                             "satellite_chlorophyll_grid", erddap.get("chlorophyll"),
                             grid_role=chl_grid_role, gapfilled_used=bool(chl_info.get("gapfilled_used")))),
        "chl_gradient": (layers.get("chl_gradient"), lats, lons,
                         meta("derived from aligned chlorophyll", times.get("chlorophyll"), "derived",
                              erddap.get("chlorophyll"), derived_from=["chlorophyll"])),
        "depth_m": (layers.get("depth_m"), lats, lons,
                    meta(bathy_info.get("dataset") or erddap.get("bathymetry", {}).get("dataset"), None,
                         "static_bathymetry", erddap.get("bathymetry"), static=True,
                         source_grid_shape=bathy_info.get("source_grid_shape"),
                         aligned_grid_shape=bathy_info.get("aligned_grid_shape"))),
        "bottom_slope": (layers.get("bottom_slope"), lats, lons,
                         meta("derived from ETOPO bathymetry", None, "derived_static",
                              erddap.get("bathymetry"), static=True, derived_from=["depth_m"])),
        "bottom_curvature": (layers.get("bottom_curvature"), lats, lons,
                             meta("derived from ETOPO bathymetry", None, "derived_static",
                                  erddap.get("bathymetry"), static=True, derived_from=["depth_m"])),
        "current_speed": (layers.get("current_speed"), lats, lons,
                          meta(datasets.get("currents"), times.get("currents"), "modeled_surface_current",
                               erddap.get("currents"), selected_source=current_info.get("selected_source"),
                               blend_mode=current_info.get("blend_mode"),
                               primary=current_info.get("primary"), fallback=current_info.get("fallback"))),
        "current_convergence": (layers.get("current_convergence"), lats, lons,
                                meta("derived from current vectors", times.get("currents"), "derived",
                                     erddap.get("currents"), derived_from=["current_speed"],
                                     selected_source=current_info.get("selected_source"),
                                     blend_mode=current_info.get("blend_mode"))),
    }

    lat_min, lat_max, lon_min, lon_max = region_bounds
    selected_sites = [
        site for site in sites
        if site.get("kind") in site_kinds
        and lat_min <= float(site.get("lat", float("nan"))) <= lat_max
        and lon_min <= float(site.get("lon", float("nan"))) <= lon_max
    ]
    habitat_info = layers.get("habitat_info") or {}
    habitat_available = bool(habitat_info) and site_habitat is not None
    habitat_source = {
        "status": "loaded" if habitat_available else "unknown",
        "dataset": habitat_info.get("dataset"),
        "version": habitat_info.get("version"),
        "release_date": habitat_info.get("release_date"),
        "class_field": habitat_info.get("class_field"),
        "sample_resolution_m": int(float(habitat_info.get("sample_cell_km", 0.25)) * 1000)
            if habitat_available else None,
        "coverage_semantics": "Mapped category cover describes classified map coverage only; unmapped portions are unknown, not habitat absence."
    }
    site_rows = []
    for site in selected_sites:
        row = {
            "name": site.get("name") or site.get("id") or "unnamed site",
            "kind": site.get("kind"),
            "lat": float(site["lat"]),
            "lon": float(site["lon"]),
            "radius_km": float(site.get("radius_km", 1.5)),
            "layers": {},
            "benthic_habitat": (
                (site_habitat or {}).get(str(site.get("id") or site.get("name")), {
                    "status": "unknown",
                    "note": "FWC benthic habitat layer unavailable; habitat remains unknown."
                }) if habitat_available else {
                    "status": "unknown",
                    "note": "FWC benthic habitat layer unavailable; habitat remains unknown."
                }
            ),
        }
        for param, (values, grid_lats, grid_lons, source) in specs.items():
            row["layers"][param] = sample_site_grid_layer(site, values, grid_lats, grid_lons, source=source)
        site_rows.append(row)

    return {
        "status": "complete" if site_rows else "unavailable",
        "purpose": "research_only_site_layer_coverage; no suitability scoring or production eligibility changes",
        "generated_utc": generated_utc,
        "region_bounds": {"lat": [lat_min, lat_max], "lon": [lon_min, lon_max]},
        "site_kinds": list(site_kinds),
        "site_count": len(site_rows),
        "layer_names": list(specs),
        "benthic_habitat_source": habitat_source,
        "sites": site_rows,
        "interpretation": "Coverage and descriptive value distributions only. Grid spacing is not native source resolution. Missing cells and unmapped areas are unknown, not absence. No thresholds, weights, suitability scores, or model rankings are calculated.",
    }

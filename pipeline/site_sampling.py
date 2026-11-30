"""Non-scoring diagnostics for gridded environmental layers at named sites.

This module deliberately does not produce suitability scores or infer absence from
missing cells. It summarizes the support available inside a site's radius so
model-development and validation workflows can inspect coverage before factors
are designed or activated.
"""
from __future__ import annotations

import math

import numpy as np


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
    if not len(lat_axis) or not len(lon_axis) or not np.isfinite(site.get("lat")) or not np.isfinite(site.get("lon")):
        result["status"] = "invalid"
        result["reason"] = "invalid_site_or_grid_coordinates"
        return result

    lat, lon = float(site["lat"]), float(site["lon"])
    cos_lat = max(0.0, math.cos(math.radians(lat)))
    yy, xx = np.meshgrid(lat_axis, lon_axis, indexing="ij")
    distance = np.sqrt(((yy - lat) * 111.32) ** 2 + ((xx - lon) * 111.32 * cos_lat) ** 2)
    inside = distance <= radius
    total = int(inside.sum())
    valid = inside & np.isfinite(data)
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

    samples = data[valid]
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

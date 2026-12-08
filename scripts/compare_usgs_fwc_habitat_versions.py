#!/usr/bin/env python3
"""Research-only comparison of historical USGS HabitatClips and FWC URM v2.2.

Invalid geometries are reported and excluded from the baseline. No repair,
buffering, snapping, class normalization, or production-data writes occur.
Pairwise intersection areas are explicitly not dissolved/unique coverage.
"""
from __future__ import annotations

import argparse
import collections
import json
from pathlib import Path

import geopandas as gpd
import numpy as np
import pandas as pd
import shapely
from shapely import box
from shapely.strtree import STRtree


def _invalid_summary(frame: gpd.GeoDataFrame, class_field: str) -> dict:
    invalid = frame.loc[~frame.geometry.is_valid]
    by_class = collections.Counter(
        str(value) for value in invalid[class_field].fillna("<null>")
    )
    reasons = collections.Counter()
    if len(invalid):
        for reason in shapely.is_valid_reason(invalid.geometry.to_numpy()):
            reasons[str(reason).split("[", 1)[0]] += 1
    return {
        "count": int(len(invalid)),
        "by_class": dict(sorted(by_class.items())),
        "reason_categories": dict(sorted(reasons.items())),
    }


def compare_layers(
    historical: gpd.GeoDataFrame,
    fwc: gpd.GeoDataFrame,
    historical_class_field: str = "ClassLv2",
    fwc_class_field: str = "FIRST_ClassLv2",
) -> dict:
    if historical.crs is None or fwc.crs is None:
        raise ValueError("Both input layers must declare a CRS.")
    if historical_class_field not in historical or fwc_class_field not in fwc:
        raise ValueError("Required class field is missing.")
    if "block" not in historical:
        raise ValueError("Historical input must preserve its USGS block identifier.")
    if historical.geometry.is_empty.any() or fwc.geometry.is_empty.any():
        raise ValueError("Empty geometries must be handled before comparison.")

    target_crs = historical.crs
    fwc_projected = fwc.to_crs(target_crs)

    # The five USGS block extents define the actual comparison footprint.
    block_boxes = [box(*part.total_bounds) for _, part in historical.groupby("block")]
    candidate_mask = np.zeros(len(fwc_projected), dtype=bool)
    for extent in block_boxes:
        candidate_mask |= fwc_projected.geometry.intersects(extent).to_numpy()
    fwc_candidates = fwc_projected.loc[candidate_mask].copy()

    historical_invalid = _invalid_summary(historical, historical_class_field)
    fwc_invalid_all = _invalid_summary(fwc_projected, fwc_class_field)
    fwc_invalid_candidates = _invalid_summary(fwc_candidates, fwc_class_field)

    hist_valid = historical.loc[historical.geometry.is_valid].copy()
    fwc_valid = fwc_candidates.loc[fwc_candidates.geometry.is_valid].copy()

    fwc_geometries = np.asarray(fwc_valid.geometry.to_numpy(), dtype=object)
    tree = STRtree(fwc_geometries)
    pairs: list[tuple[int, int]] = []
    hist_geometries = np.asarray(hist_valid.geometry.to_numpy(), dtype=object)
    for hist_position, geometry in enumerate(hist_geometries):
        for fwc_position in tree.query(geometry, predicate="intersects"):
            pairs.append((hist_position, int(fwc_position)))

    pair_areas: list[float] = []
    chunk_size = 400
    for start in range(0, len(pairs), chunk_size):
        chunk = pairs[start : start + chunk_size]
        left = np.asarray([hist_geometries[i] for i, _ in chunk], dtype=object)
        right = np.asarray([fwc_geometries[j] for _, j in chunk], dtype=object)
        intersections = shapely.intersection(left, right)
        pair_areas.extend(float(value) for value in shapely.area(intersections))

    matrix_area = collections.defaultdict(float)
    matrix_pairs = collections.Counter()
    hist_area = collections.defaultdict(float)
    hist_records = collections.Counter()
    for _, row in hist_valid.iterrows():
        label = str(row[historical_class_field])
        hist_area[label] += float(row.geometry.area)
        hist_records[label] += 1

    positive_pairs = 0
    for (hist_position, fwc_position), area in zip(pairs, pair_areas):
        if area <= 0:
            continue
        positive_pairs += 1
        hist_label = str(hist_valid.iloc[hist_position][historical_class_field])
        fwc_label = str(fwc_valid.iloc[fwc_position][fwc_class_field])
        matrix_area[(hist_label, fwc_label)] += area
        matrix_pairs[(hist_label, fwc_label)] += 1

    classes = sorted(set(hist_area) | {key[0] for key in matrix_area})
    class_rows = []
    for label in classes:
        overlap = sum(area for (hist_label, _), area in matrix_area.items() if hist_label == label)
        source_area = hist_area.get(label, 0.0)
        class_rows.append({
            "historical_class": label,
            "valid_historical_records": int(hist_records[label]),
            "valid_historical_area_km2": source_area / 1_000_000,
            "pairwise_intersection_area_km2": overlap / 1_000_000,
            "pairwise_intersection_pct_of_historical_area": (
                100 * overlap / source_area if source_area else None
            ),
            "positive_intersection_pairs": int(sum(
                count for (hist_label, _), count in matrix_pairs.items()
                if hist_label == label
            )),
        })

    crosswalk = [
        {
            "historical_class": hist_label,
            "fwc_v22_class": fwc_label,
            "pairwise_intersection_area_km2": area / 1_000_000,
            "positive_intersection_pairs": int(matrix_pairs[(hist_label, fwc_label)]),
            "exact_label_match": hist_label == fwc_label,
        }
        for (hist_label, fwc_label), area in sorted(
            matrix_area.items(), key=lambda item: (item[0][0], -item[1])
        )
    ]

    # Bounded sensitivity only: repair the small, explicitly inventoried invalid
    # set, preserve each repair outcome, and compare against the same valid layer.
    max_invalid_per_source = 256
    if historical_invalid["count"] > max_invalid_per_source or fwc_invalid_candidates["count"] > max_invalid_per_source:
        raise ValueError("Invalid-geometry count exceeds the bounded repair-sensitivity cap.")

    def repair_invalid(frame: gpd.GeoDataFrame, class_field: str, source_name: str):
        repaired_rows = []
        repaired_geometries = []
        failed = []
        for row_index, row in frame.iterrows():
            geometry = row.geometry
            if geometry.is_valid:
                repaired_geometries.append(geometry)
                continue
            repaired = shapely.make_valid(geometry)
            is_valid = bool(shapely.is_valid(repaired))
            is_empty = bool(shapely.is_empty(repaired))
            record = {
                "source": source_name,
                "source_row_index": int(row_index),
                "class": str(row[class_field]),
                "original_validity_reason": str(shapely.is_valid_reason(geometry)),
                "original_geometry_type": geometry.geom_type,
                "repaired_geometry_type": repaired.geom_type,
                "repaired_valid": is_valid,
                "repaired_empty": is_empty,
                "original_area_km2": float(shapely.area(geometry)) / 1_000_000,
                "repaired_area_km2": float(shapely.area(repaired)) / 1_000_000,
                "area_delta_km2": float(shapely.area(repaired) - shapely.area(geometry)) / 1_000_000,
                "area_delta_pct_of_original": (
                    100.0 * float(shapely.area(repaired) - shapely.area(geometry)) / float(shapely.area(geometry))
                    if float(shapely.area(geometry)) != 0 else None
                ),
            }
            repaired_rows.append(record)
            if is_valid and not is_empty and repaired.geom_type in ("Polygon", "MultiPolygon", "GeometryCollection"):
                repaired_geometries.append(repaired)
            else:
                failed.append(record)
        return repaired_geometries, repaired_rows, failed

    hist_repaired_geometries, hist_repair_rows, hist_repair_failed = repair_invalid(
        historical, historical_class_field, "historical_usgs"
    )
    fwc_repaired_geometries, fwc_repair_rows, fwc_repair_failed = repair_invalid(
        fwc_candidates, fwc_class_field, "fwc_v22"
    )

    # Build one combined repaired set per side; valid geometries are retained
    # unchanged, while invalid geometries are replaced only in this diagnostic.
    hist_sensitivity_geometries = hist_repaired_geometries
    fwc_sensitivity_geometries = fwc_repaired_geometries
    sensitivity_pair_count = 0
    sensitivity_positive_pairs = 0
    sensitivity_pairwise_area = 0.0
    if hist_sensitivity_geometries and fwc_sensitivity_geometries:
        sensitivity_tree = STRtree(np.asarray(fwc_sensitivity_geometries, dtype=object))
        for hist_geometry in hist_sensitivity_geometries:
            matches = sensitivity_tree.query(hist_geometry, predicate="intersects")
            if len(matches):
                left = np.asarray([hist_geometry] * len(matches), dtype=object)
                right = np.asarray([fwc_sensitivity_geometries[int(index)] for index in matches], dtype=object)
                areas = shapely.area(shapely.intersection(left, right))
                sensitivity_pair_count += len(matches)
                sensitivity_positive_pairs += int(np.count_nonzero(areas > 0))
                sensitivity_pairwise_area += float(np.sum(areas))

    repair_sensitivity = {
        "status": "complete_with_failures" if hist_repair_failed or fwc_repair_failed else "complete",
        "method": "shapely.make_valid; diagnostic copy only; source geometries unchanged",
        "max_invalid_features_per_source": max_invalid_per_source,
        "historical_invalid_repair_count": len(hist_repair_rows),
        "fwc_invalid_candidate_repair_count": len(fwc_repair_rows),
        "historical_repair_failures": hist_repair_failed,
        "fwc_repair_failures": fwc_repair_failed,
        "historical_repairs": hist_repair_rows,
        "fwc_repairs": fwc_repair_rows,
        "repaired_overlay": {
            "historical_features_including_successful_repairs": len(hist_sensitivity_geometries),
            "fwc_candidates_including_successful_repairs": len(fwc_sensitivity_geometries),
            "intersection_pairs": int(sensitivity_pair_count),
            "positive_area_intersection_pairs": int(sensitivity_positive_pairs),
            "pairwise_intersection_area_km2": sensitivity_pairwise_area / 1_000_000,
            "delta_from_unrepaired_valid_baseline_km2": (
                sensitivity_pairwise_area / 1_000_000 - sum(pair_areas) / 1_000_000
            ),
            "area_accounting_note": (
                "Sensitivity overlay is a pairwise sum, not dissolved unique coverage. "
                "It is not a corrected truth layer and is never written to production."
            ),
        },
    }

    return {
        "status": "complete",
        "purpose": "research-only spatial comparison; no production use",
        "historical_source": "USGS HabitatClips; FWC Unified Reef Map v2.0 lineage",
        "comparison_source": "FWC Unified Reef Map v2.2 Level 1",
        "historical_crs": str(historical.crs),
        "fwc_source_crs": str(fwc.crs),
        "analysis_crs": str(target_crs),
        "crs_transform_applied": str(fwc.crs) != str(target_crs),
        "block_count": len(block_boxes),
        "historical_record_count": int(len(historical)),
        "historical_valid_count": int(len(hist_valid)),
        "historical_invalid": historical_invalid,
        "fwc_feature_count": int(len(fwc_projected)),
        "fwc_invalid_all": fwc_invalid_all,
        "fwc_features_intersecting_block_extent_union": int(len(fwc_candidates)),
        "fwc_invalid_in_block_extent_union": fwc_invalid_candidates,
        "fwc_valid_candidates": int(len(fwc_valid)),
        "candidate_intersection_pairs": int(len(pairs)),
        "positive_area_intersection_pairs": int(positive_pairs),
        "pairwise_intersection_area_km2": sum(pair_areas) / 1_000_000,
        "area_accounting_note": (
            "Intersection areas are summed per historical-feature/FWC-feature pair. "
            "They are not dissolved unique coverage and may double-count where FWC "
            "features overlap. Invalid geometries are excluded; no repair was applied."
        ),
        "class_summary": class_rows,
        "class_crosswalk": crosswalk,
        "geometry_repair_sensitivity": repair_sensitivity,
        "interpretation_limits": [
            "Historical records are multipart class-dissolved aggregates, not independent patches.",
            "FWC mapped classes are not evidence of fish occupancy, aggregation, or movement.",
            "Class labels are preserved verbatim; exact-label equality is not a semantic crosswalk.",
            "No suitability, probability, ranking, network edge, or production input is created.",
            "Geometry repair sensitivity and dissolved unique-area accounting remain separate follow-up gates.",
        ],
    }


def load_historical(directory: Path) -> gpd.GeoDataFrame:
    frames = []
    for path in sorted(directory.glob("Block*_HabMapClip.shp")):
        frame = gpd.read_file(path)
        frame["block"] = path.name.split("_", 1)[0]
        frames.append(frame)
    if len(frames) != 5:
        raise ValueError(f"Expected five USGS block shapefiles; found {len(frames)}.")
    return gpd.GeoDataFrame(
        pd.concat(frames, ignore_index=True), crs=frames[0].crs
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--habitat-clips-dir", type=Path, required=True)
    parser.add_argument("--fwc-v22", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()

    historical = load_historical(args.habitat_clips_dir)
    fwc = gpd.read_file(args.fwc_v22)
    result = compare_layers(historical, fwc)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    (args.output_dir / "habitat-v20-v22-comparison.json").write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    print(json.dumps({
        "status": result["status"],
        "historical_records": result["historical_record_count"],
        "historical_invalid": result["historical_invalid"]["count"],
        "fwc_features_in_block_extent_union": result["fwc_features_intersecting_block_extent_union"],
        "fwc_invalid_in_block_extent_union": result["fwc_invalid_in_block_extent_union"]["count"],
        "positive_area_intersection_pairs": result["positive_area_intersection_pairs"],
        "output": str(args.output_dir / "habitat-v20-v22-comparison.json"),
    }, indent=2))


if __name__ == "__main__":
    main()

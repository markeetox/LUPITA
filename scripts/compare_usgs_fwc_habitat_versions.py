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



def _seagrass_source_lineage_diagnostics(
    historical: gpd.GeoDataFrame,
    fwc_candidates: gpd.GeoDataFrame,
    source_footprints: gpd.GeoDataFrame | None = None,
    historical_class_field: str = "ClassLv2",
    fwc_class_field: str = "FIRST_ClassLv2",
) -> dict:
    """Trace the historical continuous-seagrass class to FWC source lineage.

    Invalid FWC geometries are repaired only in temporary diagnostic copies.
    The valid-only baseline and all production data remain unchanged.
    """
    historical_target = historical.loc[
        (historical[historical_class_field] == "Seagrass Continuous")
        & historical.geometry.is_valid
    ]
    if historical_target.empty:
        return {
            "status": "historical_target_class_unavailable",
            "historical_class": "Seagrass Continuous",
            "fwc_class": "Seagrass (Continuous)",
            "source_rows": [],
            "source_footprints": [],
        }

    historical_union = shapely.union_all(
        np.asarray(historical_target.geometry.to_numpy(), dtype=object)
    )
    historical_area = float(shapely.area(historical_union))
    target = fwc_candidates.loc[
        fwc_candidates[fwc_class_field] == "Seagrass (Continuous)"
    ].copy()
    valid = target.loc[target.geometry.is_valid].copy()
    invalid = target.loc[~target.geometry.is_valid].copy()

    source_names = sorted({
        str(value) if pd.notna(value) else "<null>"
        for value in target.get("FIRST_Source", pd.Series(index=target.index, dtype=object))
    })
    source_rows = []
    for source in source_names:
        valid_source = valid.loc[
            valid.get("FIRST_Source", pd.Series(index=valid.index, dtype=object)).fillna("<null>").astype(str) == source
        ]
        invalid_source = invalid.loc[
            invalid.get("FIRST_Source", pd.Series(index=invalid.index, dtype=object)).fillna("<null>").astype(str) == source
        ]

        valid_matches = []
        if len(valid_source):
            geometries = np.asarray(valid_source.geometry.to_numpy(), dtype=object)
            tree = STRtree(geometries)
            positions = tree.query(historical_union, predicate="intersects")
            if len(positions):
                valid_matches = [
                    valid_source.iloc[int(position)].geometry
                    for position in positions
                ]
        valid_union = (
            shapely.union_all(np.asarray(valid_matches, dtype=object))
            if valid_matches else shapely.GeometryCollection()
        )

        repaired_invalid_geometries = []
        invalid_feature_rows = []
        for row_index, row in invalid_source.iterrows():
            repaired = shapely.make_valid(row.geometry)
            repaired_valid = bool(shapely.is_valid(repaired))
            repaired_empty = bool(shapely.is_empty(repaired))
            overlaps_target = (
                repaired_valid and not repaired_empty
                and bool(repaired.intersects(historical_union))
            )
            overlap_area = (
                float(shapely.area(shapely.intersection(repaired, historical_union)))
                if overlaps_target else 0.0
            )
            if overlaps_target:
                repaired_invalid_geometries.append(repaired)

            fields = {
                key: (int(row[key]) if key == "OBJECTID" and pd.notna(row.get(key)) else (
                    str(row[key]) if pd.notna(row.get(key)) else None
                ))
                for key in (
                    "OBJECTID", "FIRST_Source", "FIRST_ClassLv0",
                    "FIRST_ClassLv1", "FIRST_ClassLv2", "FIRST_ClassLv3",
                    "FIRST_ClassLv4",
                )
                if key in row.index
            }
            invalid_feature_rows.append({
                "source_row_index": int(row_index),
                **fields,
                "original_validity_reason": str(shapely.is_valid_reason(row.geometry)),
                "original_geometry_type": row.geometry.geom_type,
                "repaired_geometry_type": repaired.geom_type,
                "repaired_valid": repaired_valid,
                "repaired_empty": repaired_empty,
                "original_area_km2": float(shapely.area(row.geometry)) / 1_000_000,
                "repaired_area_km2": float(shapely.area(repaired)) / 1_000_000,
                "area_delta_km2": float(shapely.area(repaired) - shapely.area(row.geometry)) / 1_000_000,
                "repaired_overlap_with_historical_class_km2": overlap_area / 1_000_000,
                "overlap_is_individually_reported_not_additive": True,
            })

        invalid_union = (
            shapely.union_all(np.asarray(repaired_invalid_geometries, dtype=object))
            if repaired_invalid_geometries else shapely.GeometryCollection()
        )
        combined_geometries = valid_matches + repaired_invalid_geometries
        combined_union = (
            shapely.union_all(np.asarray(combined_geometries, dtype=object))
            if combined_geometries else shapely.GeometryCollection()
        )
        valid_overlap = float(shapely.area(shapely.intersection(historical_union, valid_union)))
        invalid_overlap = float(shapely.area(shapely.intersection(historical_union, invalid_union)))
        combined_overlap = float(shapely.area(shapely.intersection(historical_union, combined_union)))
        if valid_overlap > 0 or invalid_overlap > 0 or len(invalid_feature_rows):
            source_rows.append({
                "fwc_source": source,
                "fwc_class": "Seagrass (Continuous)",
                "candidate_feature_count": int(len(valid_source) + len(invalid_source)),
                "valid_candidate_feature_count": int(len(valid_source)),
                "invalid_candidate_feature_count": int(len(invalid_source)),
                "valid_features_intersecting_historical_class": int(len(valid_matches)),
                "valid_unique_overlap_km2": valid_overlap / 1_000_000,
                "repaired_invalid_unique_overlap_km2": invalid_overlap / 1_000_000,
                "combined_unique_overlap_after_diagnostic_repair_km2": combined_overlap / 1_000_000,
                "combined_overlap_pct_of_historical_class": (
                    100.0 * combined_overlap / historical_area if historical_area else None
                ),
                "invalid_features": invalid_feature_rows,
            })

    footprint_rows = []
    if source_footprints is not None:
        if source_footprints.crs is None:
            raise ValueError("Source-footprint input must declare a CRS.")
        footprints_projected = source_footprints.to_crs(historical.crs)
        for _, row in footprints_projected.iterrows():
            geometry = row.geometry
            geometry_valid = bool(shapely.is_valid(geometry))
            if not geometry_valid:
                footprint_overlap = 0.0
            else:
                footprint_overlap = float(
                    shapely.area(shapely.intersection(historical_union, geometry))
                )
            footprint_rows.append({
                "source_footprint_objectid": (
                    int(row["OBJECTID"]) if "OBJECTID" in row and pd.notna(row["OBJECTID"]) else None
                ),
                "footprint_source": str(row["Source"]) if "Source" in row and pd.notna(row["Source"]) else None,
                "date_range": str(row["Date_Range"]) if "Date_Range" in row and pd.notna(row["Date_Range"]) else None,
                "minimum_mapping_unit": str(row["MinMapUnit"]) if "MinMapUnit" in row and pd.notna(row["MinMapUnit"]) else None,
                "legend": str(row["Legend"]) if "Legend" in row and pd.notna(row["Legend"]) else None,
                "geometry_valid": geometry_valid,
                "historical_class_overlap_km2": footprint_overlap / 1_000_000,
                "overlap_pct_of_historical_class": (
                    100.0 * footprint_overlap / historical_area if historical_area else None
                ),
            })

    return {
        "status": "complete",
        "purpose": "research-only source-lineage diagnostic for the historical Seagrass Continuous class",
        "historical_class": "Seagrass Continuous",
        "fwc_class": "Seagrass (Continuous)",
        "historical_valid_unique_area_km2": historical_area / 1_000_000,
        "fwc_candidate_count_in_comparison_envelope": int(len(target)),
        "fwc_valid_candidate_count": int(len(valid)),
        "fwc_invalid_candidate_count": int(len(invalid)),
        "source_rows": source_rows,
        "source_footprints": footprint_rows,
        "interpretation_limits": [
            "FWC source labels and footprint source labels are preserved verbatim; spatial correspondence does not create an automatic name alias.",
            "Source Date_Range is source-map lineage metadata, not a claim that the 2025 v2.2 release represents a new 2025 survey.",
            "Repaired geometry is a temporary sensitivity copy only; the valid-only baseline remains unchanged.",
            "Per-feature invalid overlap areas are not additive where repaired features overlap.",
            "Mapped habitat and source lineage do not establish current habitat condition, fish occupancy, Permit use, or ecological change.",
        ],
    }



def _historical_invalid_lineage_diagnostics(
    historical: gpd.GeoDataFrame,
    fwc_candidates: gpd.GeoDataFrame,
    source_footprints: gpd.GeoDataFrame | None = None,
    historical_class_field: str = "ClassLv2",
    fwc_class_field: str = "FIRST_ClassLv2",
) -> dict:
    """Trace each repaired invalid historical record against FWC v2.2 classes.

    The historical geometry is repaired only in a temporary diagnostic copy.
    FWC candidates are retained if valid or successfully repaired. FWC overlaps
    are dissolved within each original class before area is measured.
    """
    invalid = historical.loc[~historical.geometry.is_valid]
    fwc_geometries = []
    fwc_classes = []
    fwc_sources = []
    fwc_is_repaired = []
    for _, row in fwc_candidates.iterrows():
        geometry = row.geometry
        repaired_flag = not bool(shapely.is_valid(geometry))
        if repaired_flag:
            geometry = shapely.make_valid(geometry)
        if not shapely.is_valid(geometry) or shapely.is_empty(geometry):
            continue
        if geometry.geom_type not in ("Polygon", "MultiPolygon", "GeometryCollection"):
            continue
        fwc_geometries.append(geometry)
        fwc_classes.append(
            str(row[fwc_class_field]) if pd.notna(row[fwc_class_field]) else "<null>"
        )
        fwc_sources.append(
            str(row["FIRST_Source"]) if "FIRST_Source" in row and pd.notna(row["FIRST_Source"]) else "<null>"
        )
        fwc_is_repaired.append(repaired_flag)

    tree = STRtree(np.asarray(fwc_geometries, dtype=object)) if fwc_geometries else None
    footprint_rows = []
    if source_footprints is not None:
        if source_footprints.crs is None:
            raise ValueError("Source-footprint input must declare a CRS.")
        footprints = source_footprints.to_crs(historical.crs)
        for _, row in footprints.iterrows():
            footprint_rows.append({
                "objectid": int(row["OBJECTID"]) if "OBJECTID" in row and pd.notna(row["OBJECTID"]) else None,
                "source": str(row["Source"]) if "Source" in row and pd.notna(row["Source"]) else "<null>",
                "date_range": str(row["Date_Range"]) if "Date_Range" in row and pd.notna(row["Date_Range"]) else None,
                "minimum_mapping_unit": str(row["MinMapUnit"]) if "MinMapUnit" in row and pd.notna(row["MinMapUnit"]) else None,
                "legend": str(row["Legend"]) if "Legend" in row and pd.notna(row["Legend"]) else None,
                "geometry": row.geometry,
                "valid": bool(shapely.is_valid(row.geometry)),
            })

    records = []
    for row_index, row in invalid.iterrows():
        original = row.geometry
        repaired = shapely.make_valid(original)
        repaired_valid = bool(shapely.is_valid(repaired))
        repaired_empty = bool(shapely.is_empty(repaired))
        class_overlaps = []
        intersecting_fwc_feature_count = 0
        if tree is not None and repaired_valid and not repaired_empty:
            positions = [int(value) for value in tree.query(repaired, predicate="intersects")]
            intersecting_fwc_feature_count = len(positions)
            by_class = collections.defaultdict(lambda: {"valid": [], "repaired": [], "feature_count": 0})
            by_source_class = collections.defaultdict(lambda: {"valid": [], "repaired": [], "feature_count": 0})
            for position in positions:
                bucket = "repaired" if fwc_is_repaired[position] else "valid"
                by_class[fwc_classes[position]][bucket].append(fwc_geometries[position])
                by_class[fwc_classes[position]]["feature_count"] += 1
                source_class_key = (fwc_sources[position], fwc_classes[position])
                by_source_class[source_class_key][bucket].append(fwc_geometries[position])
                by_source_class[source_class_key]["feature_count"] += 1
            for fwc_class, groups in sorted(by_class.items()):
                valid_union = (
                    shapely.union_all(np.asarray(groups["valid"], dtype=object))
                    if groups["valid"] else shapely.GeometryCollection()
                )
                repaired_union = (
                    shapely.union_all(np.asarray(groups["repaired"], dtype=object))
                    if groups["repaired"] else shapely.GeometryCollection()
                )
                combined_union = shapely.union_all(np.asarray(
                    groups["valid"] + groups["repaired"], dtype=object
                ))
                valid_overlap = float(shapely.area(shapely.intersection(repaired, valid_union)))
                repaired_overlap = float(shapely.area(shapely.intersection(repaired, repaired_union)))
                combined_overlap = float(shapely.area(shapely.intersection(repaired, combined_union)))
                if combined_overlap > 0:
                    class_overlaps.append({
                        "fwc_v22_class": fwc_class,
                        "intersecting_feature_count": int(groups["feature_count"]),
                        "valid_fwc_unique_overlap_km2": valid_overlap / 1_000_000,
                        "repaired_invalid_fwc_unique_overlap_km2": repaired_overlap / 1_000_000,
                        "combined_fwc_unique_overlap_km2": combined_overlap / 1_000_000,
                    })

            source_class_overlaps = []
            for (fwc_source, fwc_class), groups in sorted(by_source_class.items()):
                valid_union = (
                    shapely.union_all(np.asarray(groups["valid"], dtype=object))
                    if groups["valid"] else shapely.GeometryCollection()
                )
                repaired_union = (
                    shapely.union_all(np.asarray(groups["repaired"], dtype=object))
                    if groups["repaired"] else shapely.GeometryCollection()
                )
                combined_union = shapely.union_all(np.asarray(
                    groups["valid"] + groups["repaired"], dtype=object
                ))
                valid_overlap = float(shapely.area(shapely.intersection(repaired, valid_union)))
                repaired_overlap = float(shapely.area(shapely.intersection(repaired, repaired_union)))
                combined_overlap = float(shapely.area(shapely.intersection(repaired, combined_union)))
                if combined_overlap > 0:
                    source_class_overlaps.append({
                        "fwc_v22_source": fwc_source,
                        "fwc_v22_class": fwc_class,
                        "intersecting_feature_count": int(groups["feature_count"]),
                        "valid_fwc_unique_overlap_km2": valid_overlap / 1_000_000,
                        "repaired_invalid_fwc_unique_overlap_km2": repaired_overlap / 1_000_000,
                        "combined_fwc_unique_overlap_km2": combined_overlap / 1_000_000,
                    })
        all_fwc_union = (
            shapely.union_all(np.asarray(fwc_geometries, dtype=object)[
                tree.query(repaired, predicate="intersects")
            ]) if tree is not None and repaired_valid and not repaired_empty
            and len(tree.query(repaired, predicate="intersects"))
            else shapely.GeometryCollection()
        )
        all_fwc_overlap = float(shapely.area(shapely.intersection(repaired, all_fwc_union)))
        footprint_overlaps = []
        for footprint in footprint_rows:
            if not footprint["valid"] or not repaired_valid or repaired_empty:
                overlap_area = 0.0
            else:
                overlap_area = float(shapely.area(shapely.intersection(repaired, footprint["geometry"])))
            if overlap_area > 0:
                footprint_overlaps.append({
                    "source_footprint_objectid": footprint["objectid"],
                    "footprint_source": footprint["source"],
                    "source_date_range": footprint["date_range"],
                    "minimum_mapping_unit": footprint["minimum_mapping_unit"],
                    "source_legend": footprint["legend"],
                    "overlap_km2": overlap_area / 1_000_000,
                    "overlap_pct_of_repaired_historical_feature": (
                        100.0 * overlap_area / float(shapely.area(repaired))
                        if float(shapely.area(repaired)) else None
                    ),
                })
        original_area = float(shapely.area(original))
        repaired_area = float(shapely.area(repaired))
        records.append({
            "source_row_index": int(row_index),
            "block": str(row["block"]) if "block" in row else None,
            "historical_class": str(row[historical_class_field]),
            "original_validity_reason": str(shapely.is_valid_reason(original)),
            "original_geometry_type": original.geom_type,
            "repaired_geometry_type": repaired.geom_type,
            "repaired_valid": repaired_valid,
            "repaired_empty": repaired_empty,
            "original_area_km2": original_area / 1_000_000,
            "repaired_area_km2": repaired_area / 1_000_000,
            "area_delta_km2": (repaired_area - original_area) / 1_000_000,
            "intersecting_fwc_feature_count": intersecting_fwc_feature_count,
            "fwc_unique_overlap_all_classes_km2": all_fwc_overlap / 1_000_000,
            "fwc_class_overlaps": class_overlaps,
            "fwc_source_class_overlaps": source_class_overlaps if tree is not None and repaired_valid and not repaired_empty else [],
            "source_footprint_overlaps": footprint_overlaps,
            "interpretation_note": (
                "Per-class overlap is dissolved within each FWC class but may overlap "
                "between different FWC classes. Source footprints describe map lineage, "
                "not habitat occupancy or current condition."
            ),
        })

    by_class = collections.defaultdict(lambda: {"count": 0, "original_area_km2": 0.0,
                                                  "repaired_area_km2": 0.0,
                                                  "fwc_unique_overlap_km2_sum_per_feature": 0.0})
    for record in records:
        item = by_class[record["historical_class"]]
        item["count"] += 1
        item["original_area_km2"] += record["original_area_km2"]
        item["repaired_area_km2"] += record["repaired_area_km2"]
        item["fwc_unique_overlap_km2_sum_per_feature"] += record["fwc_unique_overlap_all_classes_km2"]
    return {
        "status": "complete",
        "purpose": "research-only lineage and overlay diagnostic for invalid historical USGS records",
        "historical_invalid_record_count": len(records),
        "records_by_historical_class": [
            {"historical_class": label, **values}
            for label, values in sorted(by_class.items())
        ],
        "invalid_historical_records": records,
        "accounting_limits": [
            "Only invalid historical records are included; the valid-only baseline is unchanged.",
            "Each historical repair is an independent diagnostic. Summing per-feature overlaps may double-count spatial overlap between historical class records.",
            "FWC overlap is dissolved within each original FWC class; different FWC classes may overlap and their areas are not additive.",
            "FWC invalid candidates are included only after successful temporary make_valid repair; source geometries remain unchanged.",
            "Source-footprint overlap is map-lineage context, not proof of current habitat condition or fish use.",
        ],
    }


def compare_layers(
    historical: gpd.GeoDataFrame,
    fwc: gpd.GeoDataFrame,
    historical_class_field: str = "ClassLv2",
    fwc_class_field: str = "FIRST_ClassLv2",
    source_footprints: gpd.GeoDataFrame | None = None,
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

    def repair_area_summary(rows):
        absolute_deltas = [abs(item["area_delta_km2"]) for item in rows]
        percent_deltas = [
            abs(item["area_delta_pct_of_original"])
            for item in rows
            if item["area_delta_pct_of_original"] is not None
        ]
        return {
            "feature_count": len(rows),
            "net_area_delta_km2": sum(item["area_delta_km2"] for item in rows),
            "max_absolute_feature_area_delta_km2": max(absolute_deltas, default=0.0),
            "max_absolute_feature_area_delta_pct": max(percent_deltas, default=0.0),
        }

    repair_sensitivity = {
        "status": "complete_with_failures" if hist_repair_failed or fwc_repair_failed else "complete",
        "method": "shapely.make_valid; diagnostic copy only; source geometries unchanged",
        "max_invalid_features_per_source": max_invalid_per_source,
        "historical_invalid_repair_count": len(hist_repair_rows),
        "fwc_invalid_candidate_repair_count": len(fwc_repair_rows),
        "historical_repair_failures": hist_repair_failed,
        "fwc_repair_failures": fwc_repair_failed,
        "historical_area_change_summary": repair_area_summary(hist_repair_rows),
        "fwc_area_change_summary": repair_area_summary(fwc_repair_rows),
        "historical_repairs": hist_repair_rows,
        "fwc_repairs": fwc_repair_rows,
        "repaired_overlay": {
            "historical_features_including_successful_repairs": len(hist_sensitivity_geometries),
            "fwc_candidates_including_successful_repairs": len(fwc_sensitivity_geometries),
            "intersection_pairs": int(sensitivity_pair_count),
            "positive_area_intersection_pairs": int(sensitivity_positive_pairs),
            "pairwise_intersection_area_km2": sensitivity_pairwise_area / 1_000_000,
            "delta_from_valid_only_baseline_km2": (
                sensitivity_pairwise_area / 1_000_000 - sum(pair_areas) / 1_000_000
            ),
            "area_accounting_note": (
                "Sensitivity overlay is a pairwise sum, not dissolved unique coverage. "
                "Its delta includes previously excluded invalid features now admitted after make_valid; "
                "it does not represent area growth from repair alone. Consult per-feature area deltas. "
                "It is not a corrected truth layer and is never written to production."
            ),
        },
    }

    historical_invalid_lineage = _historical_invalid_lineage_diagnostics(
        historical,
        fwc_candidates,
        source_footprints=source_footprints,
        historical_class_field=historical_class_field,
        fwc_class_field=fwc_class_field,
    )

    source_lineage_diagnostics = _seagrass_source_lineage_diagnostics(
        historical,
        fwc_candidates,
        source_footprints=source_footprints,
        historical_class_field=historical_class_field,
        fwc_class_field=fwc_class_field,
    )

    # Dissolved unique-area accounting is a separate diagnostic from the
    # pairwise overlay above. FWC candidates are clipped to the same union of
    # USGS block bounding boxes before their unique mapped coverage is measured.
    block_extent_union = shapely.union_all(np.asarray(block_boxes, dtype=object))

    def dissolve_by_class(frame: gpd.GeoDataFrame, class_field: str):
        dissolved = {}
        for label, group in frame.groupby(class_field, dropna=False, sort=True):
            geometries = np.asarray(group.geometry.to_numpy(), dtype=object)
            unioned = shapely.union_all(geometries)
            dissolved[str(label) if pd.notna(label) else "<null>"] = unioned
        return dissolved

    historical_by_class_union = dissolve_by_class(hist_valid, historical_class_field)

    fwc_clipped_geometries = shapely.intersection(
        np.asarray(fwc_valid.geometry.to_numpy(), dtype=object),
        block_extent_union,
    )
    fwc_clipped_frame = fwc_valid.copy()
    fwc_clipped_frame.geometry = gpd.GeoSeries(
        fwc_clipped_geometries, index=fwc_valid.index, crs=target_crs
    )
    fwc_clipped_frame = fwc_clipped_frame.loc[
        (~fwc_clipped_frame.geometry.is_empty)
        & (fwc_clipped_frame.geometry.area > 0)
        & fwc_clipped_frame.geometry.is_valid
    ].copy()
    fwc_by_class_union = dissolve_by_class(fwc_clipped_frame, fwc_class_field)

    historical_union = shapely.union_all(
        np.asarray(list(historical_by_class_union.values()), dtype=object)
    ) if historical_by_class_union else shapely.GeometryCollection()
    fwc_union = shapely.union_all(
        np.asarray(list(fwc_by_class_union.values()), dtype=object)
    ) if fwc_by_class_union else shapely.GeometryCollection()
    unique_common_union = shapely.intersection(historical_union, fwc_union)

    historical_unique_class_rows = []
    for label, geometry in sorted(historical_by_class_union.items()):
        overlap = shapely.intersection(geometry, fwc_union)
        source_area = float(shapely.area(geometry))
        overlap_area = float(shapely.area(overlap))
        historical_unique_class_rows.append({
            "historical_class": label,
            "unique_dissolved_area_km2": source_area / 1_000_000,
            "unique_overlap_with_all_fwc_classes_km2": overlap_area / 1_000_000,
            "overlap_pct_of_unique_historical_class_area": (
                100.0 * overlap_area / source_area if source_area else None
            ),
            "union_geometry_type": geometry.geom_type,
            "union_valid": bool(shapely.is_valid(geometry)),
        })

    fwc_unique_class_rows = []
    for label, geometry in sorted(fwc_by_class_union.items()):
        overlap = shapely.intersection(geometry, historical_union)
        source_area = float(shapely.area(geometry))
        overlap_area = float(shapely.area(overlap))
        fwc_unique_class_rows.append({
            "fwc_v22_class": label,
            "unique_dissolved_area_within_block_extent_union_km2": source_area / 1_000_000,
            "unique_overlap_with_all_historical_classes_km2": overlap_area / 1_000_000,
            "overlap_pct_of_unique_fwc_class_area": (
                100.0 * overlap_area / source_area if source_area else None
            ),
            "union_geometry_type": geometry.geom_type,
            "union_valid": bool(shapely.is_valid(geometry)),
        })

    unique_class_pair_rows = []
    for hist_label, hist_geometry in sorted(historical_by_class_union.items()):
        for fwc_label, fwc_geometry in sorted(fwc_by_class_union.items()):
            overlap = shapely.intersection(hist_geometry, fwc_geometry)
            overlap_area = float(shapely.area(overlap))
            if overlap_area > 0:
                unique_class_pair_rows.append({
                    "historical_class": hist_label,
                    "fwc_v22_class": fwc_label,
                    "unique_pair_intersection_area_km2": overlap_area / 1_000_000,
                    "intersection_geometry_type": overlap.geom_type,
                    "intersection_valid": bool(shapely.is_valid(overlap)),
                })

    unique_area_accounting = {
        "status": "complete",
        "method": (
            "Shapely union_all by original class, then global unions; FWC valid "
            "candidate geometries clipped to the union of the five USGS block "
            "bounding boxes before class dissolution."
        ),
        "historical_valid_unique_union_area_km2": float(shapely.area(historical_union)) / 1_000_000,
        "fwc_valid_unique_union_area_within_block_extent_union_km2": float(shapely.area(fwc_union)) / 1_000_000,
        "unique_common_overlap_area_km2": float(shapely.area(unique_common_union)) / 1_000_000,
        "historical_union_geometry_type": historical_union.geom_type,
        "historical_union_valid": bool(shapely.is_valid(historical_union)),
        "fwc_union_geometry_type": fwc_union.geom_type,
        "fwc_union_valid": bool(shapely.is_valid(fwc_union)),
        "common_union_geometry_type": unique_common_union.geom_type,
        "common_union_valid": bool(shapely.is_valid(unique_common_union)),
        "fwc_clipped_feature_count_with_positive_valid_area": int(len(fwc_clipped_frame)),
        "historical_unique_area_by_class": historical_unique_class_rows,
        "fwc_unique_area_by_class": fwc_unique_class_rows,
        "unique_class_pair_intersections": unique_class_pair_rows,
        "accounting_limits": [
            "Global unique common overlap is dissolved once and is the non-double-counted overlap measure.",
            "Class-specific rows are unique within each class, but different classes may overlap spatially; do not sum class rows as a global unique total.",
            "Class-pair intersections are unique within each dissolved class pair, but may overlap across different class pairs; do not sum them as a global unique total.",
            "FWC unique area is clipped to the union of USGS block bounding boxes, a broad comparison envelope rather than an exact lidar footprint polygon.",
            "Invalid source geometries remain excluded; geometry-repair sensitivity is reported separately."
        ],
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
        "seagrass_source_lineage": source_lineage_diagnostics,
        "historical_invalid_lineage": historical_invalid_lineage,
        "unique_area_accounting": unique_area_accounting,
        "interpretation_limits": [
            "Historical records are multipart class-dissolved aggregates, not independent patches.",
            "FWC mapped classes are not evidence of fish occupancy, aggregation, or movement.",
            "Class labels are preserved verbatim; exact-label equality is not a semantic crosswalk.",
            "No suitability, probability, ranking, network edge, or production input is created.",
            "Geometry repair sensitivity and dissolved unique-area accounting are reported as separate diagnostics.",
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
    parser.add_argument("--source-footprints", type=Path)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()

    historical = load_historical(args.habitat_clips_dir)
    fwc = gpd.read_file(args.fwc_v22)
    source_footprints = (
        gpd.read_file(args.source_footprints)
        if args.source_footprints is not None else None
    )
    result = compare_layers(historical, fwc, source_footprints=source_footprints)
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

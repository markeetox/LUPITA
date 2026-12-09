"""Research-only spatial crosswalk for FWC fishing structures and DEP beach access points."""
from __future__ import annotations

import argparse
import json
import math
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

THRESHOLDS_M = (25, 50, 100, 250, 500, 1000)


def point_coordinates(feature: dict[str, Any]) -> tuple[float, float]:
    geometry = feature.get("geometry") or {}
    coordinates = geometry.get("coordinates")
    if geometry.get("type") != "Point" or not isinstance(coordinates, list) or len(coordinates) < 2:
        raise ValueError("Expected GeoJSON Point geometry with longitude/latitude")
    lon, lat = coordinates[:2]
    if (not isinstance(lon, (int, float)) or isinstance(lon, bool)
            or not isinstance(lat, (int, float)) or isinstance(lat, bool)
            or not math.isfinite(lon) or not math.isfinite(lat)
            or not -180 <= lon <= 180 or not -90 <= lat <= 90):
        raise ValueError(f"Invalid WGS84 coordinates: {coordinates!r}")
    return float(lon), float(lat)


def haversine_m(a: tuple[float, float], b: tuple[float, float]) -> float:
    radius_m = 6_371_000
    lon1, lat1 = map(math.radians, a)
    lon2, lat2 = map(math.radians, b)
    h = (math.sin((lat2 - lat1) / 2) ** 2
         + math.cos(lat1) * math.cos(lat2) * math.sin((lon2 - lon1) / 2) ** 2)
    return 2 * radius_m * math.asin(math.sqrt(min(1.0, h)))


def load_feature_collection(path: Path) -> list[dict[str, Any]]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if payload.get("type") != "FeatureCollection" or not isinstance(payload.get("features"), list):
        raise ValueError(f"{path} is not a GeoJSON FeatureCollection")
    for feature in payload["features"]:
        point_coordinates(feature)
    return payload["features"]


def nearest_record(point: tuple[float, float], records: list[dict[str, Any]]) -> tuple[float, dict[str, Any]] | None:
    if not records:
        return None
    return min(
        ((haversine_m(point, point_coordinates(record)), record) for record in records),
        key=lambda item: item[0],
    )


def summarize_fwc_dep(fwc: list[dict[str, Any]], dep: list[dict[str, Any]]) -> dict[str, Any]:
    matches = []
    distances = []
    for feature in fwc:
        nearest = nearest_record(point_coordinates(feature), dep)
        if nearest is None:
            continue
        distance, record = nearest
        distances.append(distance)
        props = feature.get("properties") or {}
        dep_props = record.get("properties") or {}
        matches.append({
            "fwc_fid": props.get("FID"),
            "fwc_name": props.get("Name"),
            "fwc_county": props.get("County"),
            "nearest_dep_objectid": dep_props.get("OBJECTID"),
            "nearest_dep_name": dep_props.get("ACCESS_NAME"),
            "nearest_dep_county": dep_props.get("COUNTY"),
            "distance_m": round(distance, 2),
            "interpretation": "proximity_candidate_only_not_same_site_or_permission_evidence",
        })
    return {
        "fwc_feature_count": len(fwc),
        "dep_feature_count": len(dep),
        "fwc_records_with_nearest_dep_point_within_threshold": {
            str(threshold): sum(distance < threshold for distance in distances)
            for threshold in THRESHOLDS_M
        },
        "nearest_dep_candidates": sorted(matches, key=lambda item: item["distance_m"]),
    }


def summarize_monroe_candidates(fwc: list[dict[str, Any]], candidates_path: Path) -> dict[str, Any]:
    candidates = json.loads(candidates_path.read_text(encoding="utf-8")).get("destinations", [])
    monroe = [feature for feature in fwc
              if str((feature.get("properties") or {}).get("County", "")).casefold() == "monroe"]
    matches = []
    for candidate in candidates:
        locator = candidate.get("source_map_reference_point") or {}
        coords = locator.get("coordinates")
        if candidate.get("county") != "Monroe" or not isinstance(coords, list) or len(coords) < 2:
            continue
        point = (float(coords[0]), float(coords[1]))
        nearest = nearest_record(point, monroe)
        if nearest is None:
            continue
        distance, feature = nearest
        props = feature.get("properties") or {}
        matches.append({
            "candidate_id": candidate.get("id"),
            "candidate_name": candidate.get("name"),
            "fwc_fid": props.get("FID"),
            "fwc_name": props.get("Name"),
            "distance_m": round(distance, 2),
            "candidate_geometry_status": locator.get("geometry_status"),
            "interpretation": "locator_proximity_candidate_only_not_identity_or_position_validation",
        })
    return {
        "candidate_locator_count": len(matches),
        "monroe_fwc_feature_count": len(monroe),
        "candidate_locators_with_nearest_fwc_record_within_threshold": {
            str(threshold): sum(item["distance_m"] < threshold for item in matches)
            for threshold in THRESHOLDS_M
        },
        "nearest_fwc_candidates": sorted(matches, key=lambda item: item["distance_m"]),
    }


def coordinate_audit(fwc: list[dict[str, Any]]) -> dict[str, Any]:
    by_coordinate: dict[tuple[float, float], list[Any]] = defaultdict(list)
    discrepancies = []
    for feature in fwc:
        props = feature.get("properties") or {}
        lon, lat = point_coordinates(feature)
        by_coordinate[(lon, lat)].append(props.get("FID"))
        attr_lon, attr_lat = props.get("LonDD"), props.get("LatDD")
        if attr_lon is None or attr_lat is None:
            continue
        try:
            attr_pair = (float(attr_lon), float(attr_lat))
        except (TypeError, ValueError):
            discrepancies.append({"fid": props.get("FID"), "name": props.get("Name"),
                                  "geometry_coordinates": [lon, lat],
                                  "attribute_coordinates": [attr_lon, attr_lat]})
            continue
        if abs(lon - attr_pair[0]) > 1e-6 or abs(lat - attr_pair[1]) > 1e-6:
            discrepancies.append({"fid": props.get("FID"), "name": props.get("Name"),
                                  "geometry_coordinates": [lon, lat],
                                  "attribute_coordinates": list(attr_pair)})
    colocated = [
        {"coordinates": list(coords), "fids": fids}
        for coords, fids in by_coordinate.items() if len(fids) > 1
    ]
    return {
        "geometry_attribute_discrepancies": discrepancies,
        "exact_colocated_coordinate_groups": colocated,
    }


def build_report(fwc: list[dict[str, Any]], dep: list[dict[str, Any]],
                 candidates_path: Path) -> dict[str, Any]:
    return {
        "status": "complete",
        "audited_at_utc": datetime.now(timezone.utc).isoformat(),
        "research_only": True,
        "source_artifacts": {
            "fwc": "fwc-pier-finder-south-florida.geojson",
            "dep": "dep_public_beach_access.geojson",
            "fwc_named_candidates": str(candidates_path),
        },
        "fwc_dep_spatial_crosswalk": summarize_fwc_dep(fwc, dep),
        "monroe_named_candidate_crosswalk": summarize_monroe_candidates(fwc, candidates_path),
        "fwc_coordinate_audit": coordinate_audit(fwc),
        "interpretation_limits": [
            "Nearest-point distances are screening candidates, not proof of same-site identity.",
            "Source points and Map It locator points are not surveyed structure footprints or exact casting positions.",
            "DEP public beach access does not establish fishing permission.",
            "Do not merge, move, delete, or promote records based on proximity alone.",
            "This report contains no fish-presence, species, catch-rate, habitat-suitability, or prediction claims.",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--fwc", default="artifacts/fwc-pier-finder-audit/fwc-pier-finder-south-florida.geojson")
    parser.add_argument("--dep", default="artifacts/coastal-access-research/dep_public_beach_access.geojson")
    parser.add_argument("--candidates", default="data/spatial/research/coastal_fishing/fwc_south_florida_destination_candidates.json")
    parser.add_argument("--output-dir", default="artifacts/coastal-access-research")
    args = parser.parse_args()
    try:
        fwc = load_feature_collection(Path(args.fwc))
        dep = load_feature_collection(Path(args.dep))
        report = build_report(fwc, dep, Path(args.candidates))
    except Exception as exc:
        parser.exit(1, f"Coastal access crosswalk failed: {type(exc).__name__}: {exc}\n")
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "fwc-dep-coastal-access-crosswalk.json"
    output_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    counts = report["fwc_dep_spatial_crosswalk"]["fwc_records_with_nearest_dep_point_within_threshold"]
    print(f"Coastal access crosswalk complete: {len(fwc)} FWC, {len(dep)} DEP; "
          f"{counts['500']} FWC points within 500 m of a DEP point; research_only=true")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

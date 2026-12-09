"""Prepare source-preserving coastal access GeoJSON exports for the map.

Inputs are the live, audited DEP and FWC research extracts produced by the
manual coastal-access workflow. This script copies the complete source feature
collections and writes a manifest. It does not geocode, merge, or promote data.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def read_json(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"Expected JSON object: {path}")
    return value


def validate_point_collection(path: Path, id_field: str, coordinate_fields: tuple[str, str] | None = None) -> dict[str, Any]:
    data = read_json(path)
    if data.get("type") != "FeatureCollection":
        raise ValueError(f"{path.name} is not a GeoJSON FeatureCollection")
    features = data.get("features")
    if not isinstance(features, list) or not features:
        raise ValueError(f"{path.name} has no features")
    ids = []
    for index, feature in enumerate(features):
        if not isinstance(feature, dict) or feature.get("type") != "Feature":
            raise ValueError(f"{path.name} feature {index} is invalid")
        geometry = feature.get("geometry") or {}
        if geometry.get("type") != "Point":
            raise ValueError(f"{path.name} feature {index} is not a Point")
        coords = geometry.get("coordinates")
        if not isinstance(coords, list) or len(coords) < 2:
            raise ValueError(f"{path.name} feature {index} has invalid coordinates")
        lon, lat = float(coords[0]), float(coords[1])
        if not (-180 <= lon <= 180 and -90 <= lat <= 90):
            raise ValueError(f"{path.name} feature {index} is outside WGS84 bounds")
        props = feature.get("properties")
        if not isinstance(props, dict):
            raise ValueError(f"{path.name} feature {index} has no properties")
        source_id = feature.get("id") if id_field == "__feature_id__" else props.get(id_field)
        if source_id is None:
            raise ValueError(f"{path.name} feature {index} is missing {id_field}")
        ids.append(str(source_id))
        if coordinate_fields:
            x_key, y_key = coordinate_fields
            if props.get(x_key) is None or props.get(y_key) is None:
                raise ValueError(f"{path.name} feature {index} is missing source coordinates")
            if abs(lon - float(props[x_key])) > 1e-5 or abs(lat - float(props[y_key])) > 1e-5:
                raise ValueError(f"{path.name} feature {index} geometry does not match source coordinate attributes")
    if len(ids) != len(set(ids)):
        raise ValueError(f"{path.name} contains duplicate source IDs")
    return data


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def build(dep_path: Path, dep_summary_path: Path, fwc_path: Path, fwc_summary_path: Path, output_dir: Path) -> dict[str, Any]:
    dep_summary = read_json(dep_summary_path)
    fwc_summary = read_json(fwc_summary_path)
    if dep_summary.get("status") != "complete" or fwc_summary.get("status") != "complete":
        raise ValueError("Both DEP and FWC source summaries must report complete status")

    dep = validate_point_collection(dep_path, "OBJECTID", ("X_LONGITUDE", "Y_LATITUDE"))
    fwc = validate_point_collection(fwc_path, "FID", ("LonDD", "LatDD"))
    if len(dep["features"]) != int(dep_summary.get("feature_count", -1)):
        raise ValueError("DEP GeoJSON feature count does not match its source summary")
    if len(fwc["features"]) != int(fwc_summary.get("feature_count", -1)):
        raise ValueError("FWC GeoJSON feature count does not match its source summary")

    output_dir.mkdir(parents=True, exist_ok=True)
    dep_out = output_dir / "dep_public_beach_access.geojson"
    fwc_out = output_dir / "fwc_pier_finder_south_florida.geojson"
    shutil.copyfile(dep_path, dep_out)
    shutil.copyfile(fwc_path, fwc_out)

    manifest = {
        "schema_version": 1,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "status": "research_only",
        "region": "South Florida",
        "layers": {
            "dep_public_beach_access": {
                "file": dep_out.name,
                "publisher": dep_summary.get("publisher"),
                "source_url": dep_summary.get("source_url"),
                "feature_count": len(dep["features"]),
                "county_counts": dep_summary.get("county_counts", {}),
                "source_summary_generated_at_utc": dep_summary.get("generated_at_utc"),
                "sha256": sha256(dep_out),
                "map_label": "DEP public coastal access references",
                "interpretation": "Public access references only. They are not exact casting positions, fishing permissions, or fish observations. FISHING_PIER is an amenity attribute, not a legal determination."
            },
            "fwc_fishing_structures": {
                "file": fwc_out.name,
                "publisher": fwc_summary.get("source"),
                "source_url": fwc_summary.get("layer_url"),
                "feature_count": len(fwc["features"]),
                "county_counts": fwc_summary.get("county_counts", {}),
                "source_summary_generated_at_utc": fwc_summary.get("audited_at_utc"),
                "sha256": sha256(fwc_out),
                "map_label": "FWC listed fishing structures",
                "interpretation": "Source-listed fishing structures only. Coordinates are source points, not surveyed structure footprints. Source Status and access attributes may be stale; verify current permission and conditions with the managing authority. Not fish observations."
            }
        },
        "global_limitations": [
            "Both layers are research-only and production_eligible=false.",
            "The two layers answer different access questions and must remain visually and semantically distinct.",
            "Neither layer contains fish-presence observations, catch reports, abundance estimates, or prediction scores.",
            "Do not infer fishing permission from public beach access or from a source status field alone.",
            "Original source feature properties and source identifiers are preserved in both GeoJSON files.",
            "No cross-source records are merged and no coordinates are modified."
        ]
    }
    manifest_path = output_dir / "coastal_access_map_layers.json"
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return manifest


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dep-path", required=True)
    parser.add_argument("--dep-summary", required=True)
    parser.add_argument("--fwc-path", required=True)
    parser.add_argument("--fwc-summary", required=True)
    parser.add_argument("--output-dir", default="artifacts/coastal-access-map-layers")
    args = parser.parse_args()
    manifest = build(Path(args.dep_path), Path(args.dep_summary), Path(args.fwc_path), Path(args.fwc_summary), Path(args.output_dir))
    print("Prepared research map layers: " + ", ".join(f"{key}={value['feature_count']}" for key, value in manifest["layers"].items()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

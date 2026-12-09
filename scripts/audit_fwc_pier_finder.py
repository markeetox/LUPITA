"""Discover the official FWC Fishing Pier Finder ArcGIS data sources.

Research-only: this audits the Web AppBuilder item, linked web map, operational
layer URLs and layer schemas. It does not download fishing locations or promote
any records into production.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit, urlunsplit

import requests

ITEM_ID = "bd38784e43d74550b682e448ef1f7a71"
PORTALS = (
    "https://myfwc.maps.arcgis.com/sharing/rest",
    "https://www.arcgis.com/sharing/rest",
)
TIMEOUT = (15, 60)
ARCGIS_SERVICE_PATTERN = re.compile(r"^https?://[^\s]+/(?:FeatureServer|MapServer)(?:/\d+)?$", re.I)


def _get_json(session: requests.Session, url: str, params: dict[str, Any] | None = None) -> dict:
    last_error: Exception | None = None
    for attempt in range(3):
        try:
            response = session.get(url, params=params or {"f": "json"}, timeout=TIMEOUT)
            if response.status_code in {429, 500, 502, 503, 504} and attempt < 2:
                time.sleep(2 ** attempt)
                continue
            response.raise_for_status()
            payload = response.json()
            if not isinstance(payload, dict):
                raise RuntimeError(f"Expected JSON object from {url}")
            if payload.get("error"):
                raise RuntimeError(f"ArcGIS REST error from {url}: {payload['error']}")
            return payload
        except Exception as exc:
            last_error = exc
            if attempt < 2:
                time.sleep(2 ** attempt)
    raise RuntimeError(f"Unable to retrieve ArcGIS JSON from {url}: {last_error}") from last_error


def _portal_url(portal: str, item_id: str, suffix: str = "") -> str:
    return f"{portal}/content/items/{item_id}{suffix}"


def extract_webmap_item_id(app_data: dict[str, Any], app_metadata: dict[str, Any] | None = None) -> str | None:
    """Find the Web Map item ID in common Web AppBuilder config locations."""
    candidates: list[str] = []

    def walk(value: Any, key: str = "") -> None:
        if isinstance(value, dict):
            for child_key, child_value in value.items():
                normalized = child_key.lower().replace("_", "").replace("-", "")
                if normalized in {"itemid", "webmapid", "mapitemid"} and isinstance(child_value, str):
                    if re.fullmatch(r"[0-9a-f]{32}", child_value, re.I):
                        candidates.append(child_value)
                walk(child_value, child_key)
        elif isinstance(value, list):
            for child in value:
                walk(child, key)

    walk(app_data)
    if app_metadata:
        walk(app_metadata.get("properties", {}))
    return candidates[0] if candidates else None


def collect_operational_layers(webmap_data: dict[str, Any]) -> list[dict[str, Any]]:
    """Collect service-backed operational layers, preserving map layer metadata."""
    found: list[dict[str, Any]] = []

    def walk(value: Any) -> None:
        if isinstance(value, dict):
            url = value.get("url")
            if isinstance(url, str) and ARCGIS_SERVICE_PATTERN.match(url.rstrip("/")):
                found.append({
                    "title": value.get("title"),
                    "id": value.get("id"),
                    "layer_type": value.get("layerType"),
                    "url": url.rstrip("/"),
                    "item_id": value.get("itemId"),
                    "visibility": value.get("visibility"),
                    "opacity": value.get("opacity"),
                })
            for child in value.values():
                walk(child)
        elif isinstance(value, list):
            for child in value:
                walk(child)

    walk(webmap_data.get("operationalLayers", []))
    walk(webmap_data.get("tables", []))
    unique: dict[str, dict[str, Any]] = {}
    for layer in found:
        unique[layer["url"]] = layer
    return list(unique.values())


def _layer_metadata(session: requests.Session, layer: dict[str, Any]) -> dict[str, Any]:
    try:
        payload = _get_json(session, layer["url"], {"f": "json"})
        return {
            **layer,
            "metadata_status": "retrieved",
            "name": payload.get("name"),
            "type": payload.get("type"),
            "geometry_type": payload.get("geometryType"),
            "object_id_field": payload.get("objectIdField"),
            "display_field": payload.get("displayField"),
            "max_record_count": payload.get("maxRecordCount"),
            "fields": [
                {"name": field.get("name"), "type": field.get("type"), "alias": field.get("alias")}
                for field in payload.get("fields", [])
            ],
            "extent": payload.get("extent"),
            "service_item_id": payload.get("serviceItemId"),
            "description": payload.get("description"),
        }
    except Exception as exc:
        return {**layer, "metadata_status": "failed", "metadata_error": f"{type(exc).__name__}: {exc}"}


def audit(session: requests.Session) -> dict[str, Any]:
    attempts: list[dict[str, Any]] = []
    app_metadata = None
    app_data = None
    selected_portal = None
    for portal in PORTALS:
        try:
            app_metadata = _get_json(session, _portal_url(portal, ITEM_ID))
            app_data = _get_json(session, _portal_url(portal, ITEM_ID, "/data"))
            selected_portal = portal
            break
        except Exception as exc:
            attempts.append({"portal": portal, "error": f"{type(exc).__name__}: {exc}"})
    if app_metadata is None or app_data is None or selected_portal is None:
        return {
            "status": "source_unavailable",
            "app_item_id": ITEM_ID,
            "portal_attempts": attempts,
            "operational_layers": [],
            "interpretation_limits": [
                "A failed metadata request is an acquisition limitation, not evidence that the FWC application has no data service.",
                "No feature records, coordinates, fishing permission or fish-presence claims are inferred.",
            ],
        }

    webmap_id = extract_webmap_item_id(app_data, app_metadata)
    webmap_metadata = None
    webmap_data = None
    layers: list[dict[str, Any]] = []
    if webmap_id:
        try:
            webmap_metadata = _get_json(session, _portal_url(selected_portal, webmap_id))
            webmap_data = _get_json(session, _portal_url(selected_portal, webmap_id, "/data"))
            layers = collect_operational_layers(webmap_data)
            layers = [_layer_metadata(session, layer) for layer in layers]
        except Exception as exc:
            attempts.append({"webmap_item_id": webmap_id, "error": f"{type(exc).__name__}: {exc}"})

    retrieved = sum(layer.get("metadata_status") == "retrieved" for layer in layers)
    status = "complete" if webmap_id and layers and retrieved == len(layers) else (
        "partial" if webmap_id or app_metadata else "unresolved"
    )
    return {
        "status": status,
        "audited_at_utc": datetime.now(timezone.utc).isoformat(),
        "publisher": "Florida Fish and Wildlife Conservation Commission",
        "app_item_id": ITEM_ID,
        "app_title": app_metadata.get("title"),
        "app_type": app_metadata.get("type"),
        "app_modified_utc": app_metadata.get("modified"),
        "portal_used": selected_portal,
        "app_item_metadata": app_metadata,
        "webmap_item_id": webmap_id,
        "webmap_title": webmap_metadata.get("title") if webmap_metadata else None,
        "webmap_modified_utc": webmap_metadata.get("modified") if webmap_metadata else None,
        "operational_layer_count": len(layers),
        "operational_layers": layers,
        "portal_attempts_or_errors": attempts,
        "feature_records_downloaded": False,
        "production_input": False,
        "interpretation_limits": [
            "FWC describes this application as a public fishing-structure finder; the audit only resolves the app's linked map and service schemas.",
            "Operational layer presence does not establish current access, operating hours, fees, safety or legal restrictions at an individual site.",
            "A listed fishing structure does not establish target-species presence, abundance, catch probability or current conditions.",
            "Keep source IDs, original attributes, geometry provenance and source modification metadata when a later extraction is approved.",
            "No feature records, coordinates, fishing permissions or fish-presence claims are inferred by this audit.",
        ],
    }


def run(output_dir: Path) -> dict[str, Any]:
    output_dir.mkdir(parents=True, exist_ok=True)
    session = requests.Session()
    session.headers.update({"User-Agent": "LUPITA-FWC-Pier-Finder-audit/1.0"})
    report = audit(session)
    (output_dir / "fwc-pier-finder-service-audit.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", default="artifacts/fwc-pier-finder-audit")
    args = parser.parse_args()
    try:
        report = run(Path(args.output_dir))
    except Exception as exc:
        print(f"FWC Pier Finder audit failed: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1
    print(
        f"FWC Pier Finder audit status={report['status']}; "
        f"webmap={report.get('webmap_item_id') or 'unresolved'}; "
        f"operational_layers={report.get('operational_layer_count', 0)}; "
        "no feature records downloaded"
    )
    # A source_unavailable result is still a useful diagnostic artifact.
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

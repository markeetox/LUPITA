"""Research-only South Florida extraction from the official FWC Fishing Pier Finder."""
from __future__ import annotations
import argparse, json, math, re, sys, time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
import requests

LAYER_URL = "https://services2.arcgis.com/z6TmTIyYXEYhuNM0/arcgis/rest/services/Fishing_Piers_Jetties_and_Bridges_Public/FeatureServer/0"
TARGET = {"broward","collier","lee","martin","miamidade","dade","monroe","palmbeach","stlucie","saintlucie"}
PAGE_SIZE = 2000

def normalize_county(value: str) -> str:
    return re.sub(r"[^a-z]", "", value.lower())

def select_south_florida_counties(values: list[str]) -> list[str]:
    return sorted({v for v in values if normalize_county(v) in TARGET}, key=str.casefold)

def build_county_where(counties: list[str]) -> str:
    if not counties: raise ValueError("No South Florida county values found; refusing unbounded extraction")
    return "County IN (" + ", ".join("'" + v.replace("'", "''") + "'" for v in counties) + ")"

def to_geojson_geometry(geometry: dict[str, Any] | None) -> dict[str, Any]:
    """Convert an ArcGIS point geometry to a valid GeoJSON Point."""
    if not isinstance(geometry, dict):
        raise ValueError("Missing ArcGIS point geometry")
    x, y = geometry.get("x"), geometry.get("y")
    if (not isinstance(x, (int, float)) or isinstance(x, bool)
            or not isinstance(y, (int, float)) or isinstance(y, bool)
            or not math.isfinite(x) or not math.isfinite(y)
            or not -180 <= x <= 180 or not -90 <= y <= 90):
        raise ValueError(f"Invalid WGS84 point coordinates: {geometry!r}")
    return {"type": "Point", "coordinates": [x, y]}


def get_json(session: requests.Session, url: str, params: dict[str, Any]) -> dict:
    error = None
    for attempt in range(3):
        try:
            response = session.get(url, params=params, timeout=(15,60))
            if response.status_code in {429,500,502,503,504} and attempt < 2:
                time.sleep(2**attempt); continue
            response.raise_for_status()
            payload = response.json()
            if payload.get("error"): raise RuntimeError(payload["error"])
            return payload
        except Exception as exc:
            error = exc
            if attempt < 2: time.sleep(2**attempt)
    raise RuntimeError(f"ArcGIS query failed: {error}") from error

def extract(session: requests.Session):
    meta = get_json(session,LAYER_URL,{"f":"json"})
    distinct = get_json(session,LAYER_URL+"/query",{
        "f":"json","where":"1=1","outFields":"County","returnDistinctValues":"true",
        "returnGeometry":"false","orderByFields":"County"})
    values = sorted({str(x.get("attributes",{}).get("County")).strip()
        for x in distinct.get("features",[]) if x.get("attributes",{}).get("County") not in (None,"")},key=str.casefold)
    counties = select_south_florida_counties(values)
    where = build_county_where(counties)
    features=[]; offset=0
    while True:
        page=get_json(session,LAYER_URL+"/query",{
            "f":"json","where":where,"outFields":"*","returnGeometry":"true","outSR":"4326",
            "resultOffset":offset,"resultRecordCount":PAGE_SIZE,
            "orderByFields":meta.get("objectIdField","FID")})
        batch=page.get("features",[]); features.extend(batch)
        if not batch or len(batch)<PAGE_SIZE: break
        # Continue after a full page even if the service omits exceededTransferLimit.
        # A final empty page is safer than silently truncating at an exact page boundary.
        offset += len(batch)
    object_id_field = meta.get("objectIdField", "FID")
    source_ids = [f.get("attributes", {}).get(object_id_field) for f in features]
    if any(value is None for value in source_ids) or len(set(source_ids)) != len(source_ids):
        raise ValueError("FWC extraction contains missing or duplicate source object IDs")
    geojson_features = []
    for feature in features:
        attrs = feature.get("attributes", {})
        geojson_features.append({"type": "Feature", "id": attrs.get(object_id_field),
            "geometry": to_geojson_geometry(feature.get("geometry")), "properties": attrs})
    county_counts=Counter(str(f.get("attributes",{}).get("County") or "Unknown") for f in features)
    type_counts=Counter(str(f.get("attributes",{}).get("Pier_Jetty") or "Unknown") for f in features)
    report={
      "status":"complete","audited_at_utc":datetime.now(timezone.utc).isoformat(),
      "source":"Florida Fish and Wildlife Conservation Commission, Florida Fishing Pier Finder",
      "app_item_id":"bd38784e43d74550b682e448ef1f7a71","webmap_item_id":"8460570c0aa04dfb85e31499e2fd0626",
      "layer_url":LAYER_URL,"service_item_id":meta.get("serviceItemId"),"source_layer_name":meta.get("name"),
      "source_object_id_field":meta.get("objectIdField"),"source_max_record_count":meta.get("maxRecordCount"),
      "source_extent":meta.get("extent"),"county_values_discovered":values,
      "south_florida_counties_selected":counties,"county_where_clause":where,
      "feature_count":len(features),"county_counts":dict(sorted(county_counts.items())),
      "source_object_ids_unique":True,"geojson_geometry_validation":"all features converted to valid WGS84 GeoJSON Point coordinates",
      "structure_type_counts":dict(sorted(type_counts.items())),
      "feature_records_downloaded":True,"production_input":False,
      "interpretation_limits":[
        "Research-only copy of public FWC layer records; not a production access inventory.",
        "County selection normalizes case and punctuation against the South Florida target set; original source county values are preserved.",
        "Point coordinates are source feature locations, not surveyed structure footprints or exact casting positions.",
        "Hours, condition, fees, accessibility and feature verification may be stale; verify with managing entity.",
        "Listed structures do not establish current public access, fishing permission, species presence, abundance or catch probability.",
        "Blank or unknown attributes remain unknown, not No.",
        "No species profiles, model scores, predictions, NOAA settings or data-branch exports are changed."]}
    geo={"type":"FeatureCollection","name":"fwc_pier_finder_south_florida_research","source":report,
      "features":geojson_features}
    return report,geo

def main():
    p=argparse.ArgumentParser(); p.add_argument("--output-dir",default="artifacts/fwc-pier-finder-audit"); args=p.parse_args()
    out=Path(args.output_dir); out.mkdir(parents=True,exist_ok=True)
    s=requests.Session(); s.headers["User-Agent"]="LUPITA-FWC-Pier-Finder-research/1.0"
    try: report,geo=extract(s)
    except Exception as exc: print(f"FWC South Florida extraction failed: {type(exc).__name__}: {exc}",file=sys.stderr); return 1
    (out/"fwc-pier-finder-south-florida-summary.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    (out/"fwc-pier-finder-south-florida.geojson").write_text(json.dumps(geo,ensure_ascii=False)+"\n",encoding="utf-8")
    print(f"FWC South Florida research extraction: {report['feature_count']} features; {len(report['south_florida_counties_selected'])} counties; production_input=false")
    return 0
if __name__=="__main__": raise SystemExit(main())

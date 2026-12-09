import json
from pathlib import Path

from scripts.audit_fwc_pier_finder import (
    ITEM_ID,
    collect_operational_layers,
    extract_webmap_item_id,
)


ROOT = Path(__file__).parents[1]


def test_known_fwc_application_item_id_is_pinned():
    assert ITEM_ID == "bd38784e43d74550b682e448ef1f7a71"


def test_extracts_webmap_item_id_from_web_appbuilder_map_config():
    app_data = {"map": {"itemId": "a" * 32}, "widgetPool": {}}
    assert extract_webmap_item_id(app_data) == "a" * 32


def test_extracts_webmap_item_id_from_alternate_config_key():
    app_data = {"webMapId": "b" * 32}
    assert extract_webmap_item_id(app_data) == "b" * 32


def test_ignores_non_item_id_strings():
    assert extract_webmap_item_id({"map": {"itemId": "not-an-item-id"}}) is None


def test_collects_feature_and_map_server_layers_from_nested_webmap():
    webmap = {
        "operationalLayers": [
            {"id": "pier", "title": "Fishing Structures", "url": "https://example.org/arcgis/rest/services/Piers/FeatureServer/0"},
            {"id": "group", "layers": [
                {"id": "inlets", "title": "Inlets", "url": "https://example.org/arcgis/rest/services/Inlets/MapServer/2"}
            ]},
        ],
        "tables": [
            {"id": "table", "title": "Lookup", "url": "https://example.org/arcgis/rest/services/Lookup/FeatureServer/0"}
        ],
    }
    layers = collect_operational_layers(webmap)
    assert {layer["url"] for layer in layers} == {
        "https://example.org/arcgis/rest/services/Piers/FeatureServer/0",
        "https://example.org/arcgis/rest/services/Inlets/MapServer/2",
        "https://example.org/arcgis/rest/services/Lookup/FeatureServer/0",
    }


def test_deduplicates_operational_service_urls():
    webmap = {"operationalLayers": [
        {"url": "https://example.org/arcgis/rest/services/Piers/FeatureServer/0", "title": "Piers"},
        {"url": "https://example.org/arcgis/rest/services/Piers/FeatureServer/0", "title": "Duplicate"},
    ]}
    layers = collect_operational_layers(webmap)
    assert len(layers) == 1


def test_research_plan_keeps_fwc_service_discovery_as_a_gate():
    path = ROOT / "docs/coastal-fishing-access-research-plan-2026-12.md"
    content = path.read_text(encoding="utf-8")
    assert "FWC Pier Finder" in content
    assert "underlying operational" in content.lower() or "operational layer" in content.lower()

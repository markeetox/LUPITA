from __future__ import annotations

import json

import pytest

from scripts import audit_wpb_water_resources as audit


class FakeResponse:
    status_code = 200

    def __init__(self, payload):
        self.payload = payload

    def raise_for_status(self):
        return None

    def json(self):
        return self.payload


class FakeSession:
    def __init__(self, payloads):
        self.payloads = list(payloads)
        self.headers = {}

    def get(self, url, params, timeout):
        return FakeResponse(self.payloads.pop(0))


def metadata():
    return {
        "name": "Water Resources",
        "displayField": "name",
        "geometryType": "esriGeometryPoint",
        "extent": {"spatialReference": {"wkid": 2881, "latestWkid": 2881}},
        "maxRecordCount": 2000,
        "advancedQueryCapabilities": {"supportsPagination": True, "supportsStatistics": True},
        "fields": [{"name": name} for name in audit.EXPECTED_FIELDS],
        "drawingInfo": {"renderer": {"field1": "type", "uniqueValueInfos": [
            {"value": "Fishing Site", "label": "Fishing Site"},
            {"value": "Boat Launch", "label": "Boat Launch"},
            {"value": "Marina", "label": "Marina"},
        ]}},
    }


def test_wpb_diagnostic_confirms_metadata_count_and_sample(tmp_path, monkeypatch):
    monkeypatch.setattr(audit, "SAMPLE_SIZE", 2)
    session = FakeSession([
        metadata(),
        {"count": 3},
        {"features": [
            {"attributes": {"OBJECTID": 1, "name": "Park A", "type": "Fishing Site", "fishing": "Yes"}},
            {"attributes": {"OBJECTID": 2, "name": "Ramp B", "type": "Boat Launch", "fishing": "No"}},
        ]},
    ])

    report = audit.run(tmp_path, session)

    assert report["public_query_access"] is True
    assert report["unfiltered_count"] == 3
    assert report["geometry_type"] == "esriGeometryPoint"
    assert report["source_spatial_reference"]["wkid"] == 2881
    assert report["renderer_type_field"] == "type"
    assert len(report["sample_records"]) == 2
    assert report["full_extraction_performed"] is False
    saved = json.loads((tmp_path / "wpb-water-resources-access-diagnostic.json").read_text())
    assert saved["production_input"] is False


def test_wpb_diagnostic_rejects_wrong_spatial_reference(tmp_path):
    bad = metadata()
    bad["extent"]["spatialReference"]["wkid"] = 4326
    with pytest.raises(RuntimeError, match="Unexpected West Palm Beach source WKID"):
        audit.run(tmp_path, FakeSession([bad]))


def test_wpb_diagnostic_rejects_incomplete_sample(tmp_path, monkeypatch):
    monkeypatch.setattr(audit, "SAMPLE_SIZE", 2)
    session = FakeSession([metadata(), {"count": 3}, {"features": [
        {"attributes": {"OBJECTID": 1, "name": "Park A"}}
    ]}])
    with pytest.raises(RuntimeError, match="sample incomplete"):
        audit.run(tmp_path, session)

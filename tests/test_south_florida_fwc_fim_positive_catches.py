import json
from pathlib import Path

import pytest

from scripts.extract_south_florida_fwc_fim_positive_catches import (
    REGION,
    fetch_features,
    query_params,
    run,
    validate_feature,
)


def feature(oid, lon, lat, common="Snook", scientific="Centropomus undecimalis", sampling=1700000000000):
    return {
        "attributes": {
            "OBJECTID": oid, "Reference": f"REF-{oid}", "Sampling_Date": sampling,
            "Latitude": lat, "Longitude": lon, "Gear": 300, "Scientificname": scientific,
            "Commonname": common, "TotalNum": 2, "avg_size": 40, "min_size": 35, "max_size": 45
        },
        "geometry": {"x": lon, "y": lat}
    }


class FakeResponse:
    def __init__(self, payload):
        self.payload = payload
        self.status_code = 200

    def raise_for_status(self):
        return None

    def json(self):
        return self.payload


class FakeSession:
    def __init__(self, payloads):
        self.payloads = list(payloads)
        self.headers = {}
        self.calls = []

    def get(self, url, params=None, timeout=None):
        self.calls.append((url, params, timeout))
        if not self.payloads:
            raise AssertionError("Unexpected extra request")
        return FakeResponse(self.payloads.pop(0))


def metadata_payload():
    return {
        "name": "Inshore Saltwater FIM Stratified-Random Sampling",
        "geometryType": "esriGeometryPoint",
        "objectIdField": "OBJECTID",
        "maxRecordCount": 2,
        "spatialReference": {"wkid": 4326},
        "fields": [{"name": name} for name in [
            "OBJECTID", "Scientificname", "Commonname", "Reference", "Sampling_Date",
            "Latitude", "Longitude", "Gear", "TotalNum"
        ]]
    }


def test_query_params_are_bounded_to_south_florida_envelope():
    params = query_params()
    assert params["where"] == "1=1"
    assert params["geometry"] == "-82.0,24.4,-79.7,27.3"
    assert params["geometryType"] == "esriGeometryEnvelope"
    assert params["inSR"] == 4326


def test_validate_feature_requires_source_id_and_valid_point():
    validate_feature(feature(1, -80.2, 26.1))
    invalid = feature(2, -80.2, 26.1)
    invalid["geometry"]["x"] = -70
    with pytest.raises(ValueError, match="outside the requested envelope"):
        validate_feature(invalid)


def test_fetch_features_pages_and_matches_service_count():
    session = FakeSession([
        {"count": 3},
        {"features": [feature(1, -80.2, 26.1), feature(2, -80.3, 26.2)]},
        {"features": [feature(3, -80.4, 26.3)]},
    ])
    rows, expected, pages = fetch_features(
        session, "https://example.test/MapServer/0", metadata_payload()
    )
    assert len(rows) == expected == 3
    assert pages == 2
    assert [row["attributes"]["OBJECTID"] for row in rows] == [1, 2, 3]
    assert session.calls[1][1]["resultOffset"] == 0
    assert session.calls[2][1]["resultOffset"] == 2


def test_fetch_features_rejects_duplicate_objectids():
    session = FakeSession([
        {"count": 2},
        {"features": [feature(1, -80.2, 26.1), feature(1, -80.3, 26.2)]},
    ])
    with pytest.raises(RuntimeError, match="repeated OBJECTID"):
        fetch_features(session, "https://example.test/MapServer/0", metadata_payload())


def test_fetch_features_rejects_count_mismatch():
    session = FakeSession([
        {"count": 2},
        {"features": [feature(1, -80.2, 26.1)]},
    ])
    with pytest.raises(RuntimeError, match="count mismatch"):
        fetch_features(session, "https://example.test/MapServer/0", metadata_payload())


def test_run_writes_source_preserving_geojson_and_research_summary(tmp_path):
    service = {"layers": [{"id": 0}]}
    layer = metadata_payload()
    session = FakeSession([
        service,
        layer,
        {"count": 1},
        {"features": [feature(7, -80.2, 26.1)]},
    ])
    summary = run(tmp_path, session=session)
    geo = json.loads((tmp_path / "fwc_fim_south_florida_positive_catches.geojson").read_text())
    assert summary["retrieved_feature_count"] == 1
    assert summary["species_record_counts"] == {"Centropomus undecimalis": 1}
    assert summary["absence_inference_permitted"] is False
    assert summary["production_eligible"] is False
    assert geo["features"][0]["properties"]["Reference"] == "REF-7"
    assert geo["features"][0]["properties"]["TotalNum"] == 2
    assert geo["features"][0]["geometry"]["coordinates"] == [-80.2, 26.1]

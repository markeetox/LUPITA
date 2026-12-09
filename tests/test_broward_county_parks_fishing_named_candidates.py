import json
from collections import Counter
from pathlib import Path


DATA_PATH = Path(__file__).resolve().parents[1] / "data/spatial/research/coastal_fishing/broward_county_parks_fishing_named_candidates.json"


def load_dataset():
    return json.loads(DATA_PATH.read_text(encoding="utf-8"))


def test_broward_access_entry_count_and_modes_match_dataset():
    data = load_dataset()
    assert len(data["records"]) == data["counts"]["total_access_entries"] == 28
    assert Counter(record["access_mode"] for record in data["records"]) == data["counts"]["by_access_mode"]


def test_broward_source_entry_ids_are_unique():
    data = load_dataset()
    ids = [record["source_entry_id"] for record in data["records"]]
    assert len(ids) == len(set(ids))
    assert all(item.startswith("broward-") for item in ids)


def test_broward_candidates_remain_nonspatial_and_production_ineligible():
    data = load_dataset()
    assert data["status"] == "research_only"
    assert all(record["geometry"] is None for record in data["records"])
    assert all(record["exact_access_point_known"] is False for record in data["records"])
    assert all(record["access_segment_geometry_known"] is False for record in data["records"])
    assert all(record["production_eligible"] is False for record in data["records"])


def test_broward_access_modes_remain_separate():
    data = load_dataset()
    west_lake = [record for record in data["records"] if record["canonical_name_candidate"] == "West Lake Park"]
    assert {record["access_mode"] for record in west_lake} == {"boat", "bridge", "boardwalk_pier", "shoreline_trail"}
    assert len(west_lake) == 4
    quiet_waters = [record for record in data["records"] if record["canonical_name_candidate"] == "Quiet Waters Park"]
    assert {record["access_mode"] for record in quiet_waters} == {"shoreline", "rental_boat"}


def test_broward_explicit_restrictions_and_species_context_are_preserved():
    data = load_dataset()
    by_id = {record["source_entry_id"]: record for record in data["records"]}
    assert "Ski Rixen USA lake" in by_id["broward-006"]["source_restrictions"]
    assert "one pole per person" in by_id["broward-001"]["source_restrictions"].lower()
    assert "electric-powered or self-propelled" in by_id["broward-025"]["source_restrictions"]
    assert "snook" in by_id["broward-025"]["species_context"]
    assert "peacock bass" in by_id["broward-021"]["species_context"]


def test_unspecified_environment_is_not_inferred():
    data = load_dataset()
    assert any(record["environment"] == "unspecified_in_source" for record in data["records"])
    assert all(record["environment"] in {"freshwater", "saltwater", "saltwater_or_brackish_unspecified", "unspecified_in_source"} for record in data["records"])

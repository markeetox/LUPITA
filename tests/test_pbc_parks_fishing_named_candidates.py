import json
from pathlib import Path


DATA_PATH = Path(__file__).resolve().parents[1] / "data/spatial/research/coastal_fishing/pbc_parks_fishing_named_candidates.json"


def load_dataset():
    return json.loads(DATA_PATH.read_text(encoding="utf-8"))


def test_pbc_candidate_counts_match_source_categories():
    data = load_dataset()
    assert data["counts"] == {
        "freshwater_shore": 15,
        "freshwater_pier": 4,
        "saltwater_shore": 19,
        "saltwater_pier_jetty": 9,
        "total_category_entries": 47,
    }
    assert len(data["records"]) == 47


def test_pbc_candidate_ids_are_unique_and_category_membership_is_preserved():
    data = load_dataset()
    ids = [record["source_entry_id"] for record in data["records"]]
    assert len(ids) == len(set(ids))
    assert {record["source_category"] for record in data["records"]} == {
        "freshwater_shore",
        "freshwater_pier",
        "saltwater_shore",
        "saltwater_pier_jetty",
    }


def test_pbc_candidates_remain_non_spatial_and_production_ineligible():
    data = load_dataset()
    assert data["status"] == "research_only"
    assert all(record["geometry"] is None for record in data["records"])
    assert all(record["exact_access_point_known"] is False for record in data["records"])
    assert all(record["production_eligible"] is False for record in data["records"])


def test_repeated_park_names_are_retained_as_distinct_category_entries():
    data = load_dataset()
    matching = [
        record for record in data["records"]
        if record["canonical_name_candidate"] == "John Prince Memorial Park"
    ]
    assert {record["source_category"] for record in matching} == {
        "freshwater_shore",
        "freshwater_pier",
    }
    assert len(matching) == 2


def test_saltwater_shore_restriction_is_explicitly_preserved():
    data = load_dataset()
    records = [record for record in data["records"] if record["source_category"] == "saltwater_shore"]
    assert len(records) == 19
    assert all("OUTSIDE designated guarded swimming areas" in record["license_note"] for record in records)

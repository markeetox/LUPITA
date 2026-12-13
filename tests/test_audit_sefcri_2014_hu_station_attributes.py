import csv
import json

from scripts.audit_sefcri_2014_hu_station_attributes import build_diagnostic, write_outputs


AR_HEADERS = [
    "PRIMARY_SAMPLE_UNIT", "YEAR", "MONTH", "DAY", "STATION_NR",
    "LAT_DEGREES", "LON_DEGREES", "DEPTH", "UNDERWATER_VISIBILITY",
    "MAPGRID_NR", "HABITAT_CD", "RUGOSITY_CD", "SUBREGION_NR", "STRAT", "REGION",
]
BOAT_HEADERS = [
    "siteid", "STATION_NR", "YEAR", "MONTH", "DAY", "REPLICATE_CD",
    "lat", "lon", "MAPGRID_NR", "MAP_HABITAT_CD", "MAP_DEPTH",
    "SUBREGION_NR", "RUGOSITY_CD", "groundtruth", "LOG_COMMENTS",
]


def write_csv(path, headers, rows):
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=headers)
        writer.writeheader()
        writer.writerows(rows)


def sample(psu, station, depth, habitat="RGSH", rugosity="0", strat="NEAR0"):
    return {
        "PRIMARY_SAMPLE_UNIT": psu, "YEAR": "2014", "MONTH": "6", "DAY": "12",
        "STATION_NR": str(station), "LAT_DEGREES": "26.1", "LON_DEGREES": "-80.1",
        "DEPTH": str(depth), "UNDERWATER_VISIBILITY": "8.0", "MAPGRID_NR": "123",
        "HABITAT_CD": habitat, "RUGOSITY_CD": rugosity, "SUBREGION_NR": "1",
        "STRAT": strat, "REGION": "SEFCRI",
    }


def boat(station, replicate):
    return {
        "siteid": "3001", "STATION_NR": str(station), "YEAR": "2014",
        "MONTH": "6", "DAY": "12", "REPLICATE_CD": replicate,
        "lat": "26.1", "lon": "-80.1", "MAPGRID_NR": "123",
        "MAP_HABITAT_CD": "RGSH", "MAP_DEPTH": "-8", "SUBREGION_NR": "1",
        "RUGOSITY_CD": "0", "groundtruth": "1", "LOG_COMMENTS": "",
    }


def test_builds_literal_paired_comparison_and_replicate_inventory(tmp_path):
    ar = tmp_path / "ar.csv"
    bl = tmp_path / "boat.csv"
    write_csv(ar, AR_HEADERS, [sample("3001H", 2, 8), sample("3001U", 1, 7)])
    write_csv(bl, BOAT_HEADERS, [boat(1, "A"), boat(1, "B"), boat(2, "A"), boat(2, "B")])

    rows, summary = build_diagnostic(ar, bl)

    assert len(rows) == 1
    assert rows[0]["H_PRIMARY_SAMPLE_UNIT_literal"] == "3001H"
    assert rows[0]["U_PRIMARY_SAMPLE_UNIT_literal"] == "3001U"
    assert rows[0]["H_STATION_NR"] == "2"
    assert rows[0]["U_STATION_NR"] == "1"
    assert rows[0]["H_boatlog_replicates"] == "A+B"
    assert rows[0]["U_boatlog_replicates"] == "A+B"
    assert summary["station_mapping_patterns"] == {"H=2,U=1": 1}
    assert summary["boatlog_candidate_matches_for_paired_station_rows"] == 2
    assert summary["guardrails"]["H_U_semantics_established"] is False


def test_keeps_reverse_station_pattern_and_does_not_relabel_suffixes(tmp_path):
    ar = tmp_path / "ar.csv"
    bl = tmp_path / "boat.csv"
    write_csv(ar, AR_HEADERS, [sample("3001H", 1, 7), sample("3001U", 2, 8)])
    write_csv(bl, BOAT_HEADERS, [boat(1, "A"), boat(1, "B"), boat(2, "A"), boat(2, "B")])

    rows, summary = build_diagnostic(ar, bl)

    assert rows[0]["H_STATION_NR"] == "1"
    assert rows[0]["U_STATION_NR"] == "2"
    assert summary["station_mapping_patterns"] == {"H=1,U=2": 1}
    assert rows[0]["H_PRIMARY_SAMPLE_UNIT_literal"] == "3001H"


def test_repeated_species_rows_collapse_when_station_attributes_match(tmp_path):
    ar = tmp_path / "ar.csv"
    bl = tmp_path / "boat.csv"
    one = sample("3001H", 2, 8)
    write_csv(ar, AR_HEADERS, [one, one, sample("3001U", 1, 7)])
    write_csv(bl, BOAT_HEADERS, [boat(1, "A"), boat(2, "A")])

    rows, summary = build_diagnostic(ar, bl)

    assert len(rows) == 1
    assert summary["inconsistent_or_ambiguous_station_records"] == []


def test_flags_conflicting_station_attributes_instead_of_silently_collapsing(tmp_path):
    ar = tmp_path / "ar.csv"
    bl = tmp_path / "boat.csv"
    h1, h2 = sample("3001H", 2, 8), sample("3001H", 2, 9)
    write_csv(ar, AR_HEADERS, [h1, h2, sample("3001U", 1, 7)])
    write_csv(bl, BOAT_HEADERS, [boat(1, "A"), boat(2, "A")])

    rows, summary = build_diagnostic(ar, bl)

    assert rows == []
    assert summary["inconsistent_or_ambiguous_station_records"][0]["psu"] == "3001H"


def test_writes_csv_and_json_outputs(tmp_path):
    ar = tmp_path / "ar.csv"
    bl = tmp_path / "boat.csv"
    write_csv(ar, AR_HEADERS, [sample("3001H", 2, 8), sample("3001U", 1, 7)])
    write_csv(bl, BOAT_HEADERS, [boat(1, "A"), boat(2, "A")])
    rows, summary = build_diagnostic(ar, bl)

    write_outputs(rows, summary, tmp_path / "out")

    assert (tmp_path / "out/sefcri_2014_hu_station_attribute_comparison.csv").is_file()
    saved = json.loads((tmp_path / "out/sefcri_2014_hu_station_attribute_summary.json").read_text())
    assert saved["paired_numeric_stems"] == 1


def test_missing_depth_and_visibility_remain_unknown_in_pair_summaries(tmp_path):
    ar = tmp_path / "ar.csv"
    bl = tmp_path / "boat.csv"
    h, u = sample("3001H", 2, 8), sample("3001U", 1, 7)
    h["DEPTH"] = ""
    u["UNDERWATER_VISIBILITY"] = ""
    write_csv(ar, AR_HEADERS, [h, u])
    write_csv(bl, BOAT_HEADERS, [boat(1, "A"), boat(2, "A")])

    rows, summary = build_diagnostic(ar, bl)

    assert len(rows) == 1
    assert summary["attribute_comparisons"]["H_minus_U_depth"]["n"] == 0
    assert summary["attribute_comparisons"]["H_minus_U_underwater_visibility"]["n"] == 0
    assert "H_deeper" not in summary["attribute_comparisons"]

import csv

from scripts.validate_white_grunt_parent_rvc import analyze_parent, compare, identifier_field, norm_code, ssu_key


def test_normalizes_species_and_region_codes():
    assert norm_code("HAE PLUM") == "HAEPLUM"
    assert norm_code("SECFRI") == "SECFRI"


def test_parent_file_distinguishes_explicit_zero_from_missing_species_row(tmp_path):
    path = tmp_path / "parent.csv"
    fields = [
        "PRIMARY_SAMPLE_UNIT", "STATION_NR", "Year", "Month", "DAY",
        "SPECIES_CD", "NUM", "REGION",
    ]
    rows = [
        ["100", "1", "2016", "6", "1", "HAE PLUM", "0", "SECFRI"],
        ["100", "1", "2016", "6", "1", "SNAP PER", "2", "SECFRI"],
        ["101", "1", "2016", "6", "2", "SNAP PER", "3", "SECFRI"],
        ["102", "1", "2016", "6", "3", "HAE PLUM", "1.5", "SECFRI"],
    ]
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        writer.writerows(rows)

    result = analyze_parent(2016, path)

    assert result["parent_ssu_universe_count"] == 3
    assert result["target_species_ssu_count"] == 2
    assert result["target_positive_ssu_count"] == 1
    assert result["target_explicit_zero_ssu_count"] == 1
    assert result["target_absent_row_ssu_count"] == 1


def test_compare_only_validates_zero_when_parent_has_explicit_target_zero():
    universe = {
        (2016, 6, 1, 100, 1, "SEFCRI"),
        (2016, 6, 2, 101, 1, "SEFCRI"),
    }
    parent = {
        "year": 2016,
        "universe": universe,
        "positive": set(),
        "explicit_zero": {(2016, 6, 1, 100, 1, "SEFCRI")},
        "target_rows": {(2016, 6, 1, 100, 1, "SEFCRI"): [0.0]},
    }
    erddap = {
        (2016, 6, 1, 100, 1, "SEFCRI"): 0.0,
        (2016, 6, 2, 101, 1, "SEFCRI"): 0.0,
    }

    result = compare(parent, erddap)

    assert result["candidate_zero_ssus_in_parent_universe"] == 2
    assert result["candidate_zero_ssus_with_explicit_parent_zero"] == 1
    assert result["candidate_zero_ssus_in_universe_but_no_target_zero"] == 1
    assert result["zero_validation_status"] == "partial_or_unresolved"


def test_compare_marks_complete_explicit_zero_match_as_supported():
    key = (2016, 6, 1, 100, 1, "SEFCRI")
    parent = {
        "year": 2016,
        "universe": {key},
        "positive": set(),
        "explicit_zero": {key},
        "target_rows": {key: [0.0]},
    }

    result = compare(parent, {key: 0.0})

    assert result["zero_validation_status"] == "explicit_zero_supported_for_matched_ssus"



def test_sampling_unit_identifiers_preserve_alphanumeric_codes():
    row = {
        "Year": "2016", "Month": "6", "DAY": "1",
        "PRIMARY_SAMPLE_UNIT": "3001U", "STATION_NR": "02A",
        "REGION": "SEFCRI",
    }
    assert identifier_field(row, "PRIMARY_SAMPLE_UNIT") == "3001U"
    assert ssu_key(row) == (2016, 6, 1, "3001U", "02A", "SEFCRI")

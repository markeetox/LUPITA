import pytest

from scripts.audit_white_grunt_rvc import build_query_url, parse_erddap_csv, summarize_rows


def test_build_query_url_encodes_species_region_and_year_constraints():
    url = build_query_url(
        scientific_name="Haemulon plumierii",
        region="SEFCRI",
        start_year=2014,
        end_year=2024,
        columns=["SCIENTIFIC_NAME", "NUM"],
    )

    assert url.startswith("https://www.ncei.noaa.gov/erddap/tabledap/")
    assert "SCIENTIFIC_NAME" in url
    assert "Haemulon%20plumierii" in url
    assert 'REGION=%22SEFCRI%22' in url
    assert "YEAR%3E=2014" in url
    assert "YEAR%3C=2024" in url



def test_parse_erddap_csv_skips_units_row_before_dict_reader_data():
    payload = (
        "SCIENTIFIC_NAME,NUM,length_fish\n"
        "unitless,count,cm\n"
        '"Haemulon plumierii",3,18.5\n'
        '"Haemulon plumierii",0,-9\n'
    )

    rows = parse_erddap_csv(payload)

    assert len(rows) == 2
    assert rows[0] == {
        "SCIENTIFIC_NAME": "Haemulon plumierii",
        "NUM": "3",
        "length_fish": "18.5",
    }
    assert rows[1]["NUM"] == "0"


def test_parse_erddap_csv_rejects_malformed_units_row():
    payload = "SCIENTIFIC_NAME,NUM\nunitless\n"

    with pytest.raises(ValueError, match="units row has 1 columns"):
        parse_erddap_csv(payload)

def test_build_query_url_rejects_invalid_year_range():
    with pytest.raises(ValueError):
        build_query_url(start_year=2025, end_year=2024)


def test_summary_aggregates_station_counts_and_keeps_zero_semantics_cautious():
    rows = [
        {
            "PRIMARY_SAMPLE_UNIT": "A", "STATION_NR": "1", "Date_UTC": "2021-06-01",
            "REGION": "SEFCRI", "NUM": "2.5", "YEAR": "2021", "sample_year": "2020", "DEPTH": "8.0",
            "latitude": "26.0", "longitude": "-80.1", "SCIENTIFIC_NAME": "Haemulon plumierii",
            "SPECIES_CD": "HAEPLUM", "HABITAT_TYPE": "Reef", "length_fish": "10",
        },
        {
            "PRIMARY_SAMPLE_UNIT": "A", "STATION_NR": "1", "Date_UTC": "2021-06-01",
            "REGION": "SEFCRI", "NUM": "1.25", "YEAR": "2021", "sample_year": "2021", "DEPTH": "8.0",
            "latitude": "26.0", "longitude": "-80.1", "SCIENTIFIC_NAME": "Haemulon plumierii",
            "SPECIES_CD": "HAEPLUM", "HABITAT_TYPE": "Reef", "length_fish": "-9",
        },
        {
            "PRIMARY_SAMPLE_UNIT": "B", "STATION_NR": "1", "Date_UTC": "2021-06-02",
            "REGION": "SEFCRI", "NUM": "0", "YEAR": "2021", "sample_year": "0", "DEPTH": "9.0",
            "latitude": "26.1", "longitude": "-80.2", "SCIENTIFIC_NAME": "Haemulon plumierii",
            "SPECIES_CD": "HAEPLUM", "HABITAT_TYPE": "Hardbottom", "length_fish": "12",
        },
    ]

    summary = summarize_rows(rows)

    assert summary["row_count"] == 3
    assert summary["ssu_count"] == 2
    assert summary["positive_ssu_count"] == 1
    assert summary["zero_only_ssu_count"] == 1
    assert summary["sum_num"] == 3.75
    assert summary["num_fractional_row_count"] == 2
    assert summary["sample_year_zero_row_count"] == 1
    assert summary["sample_year_mismatch_row_count"] == 1
    assert summary["num_zero_row_count"] == 1
    assert summary["years"] == [2021]
    assert summary["species_codes"] == ["HAEPLUM"]
    assert summary["length_missing_sentinel_count"] == 1
    assert summary["length_fish_range"] == {"min": 10.0, "max": 12.0}
    assert "Verify the ERDDAP station universe" in summary["ssu_zero_semantics"]


def test_summary_does_not_convert_missing_rows_into_absence():
    with pytest.raises(ValueError, match="No rows returned"):
        summarize_rows([])


def test_summary_requires_station_identifiers():
    rows = [{"NUM": "1", "SCIENTIFIC_NAME": "Haemulon plumierii"}]
    with pytest.raises(ValueError, match="station identifier"):
        summarize_rows(rows)

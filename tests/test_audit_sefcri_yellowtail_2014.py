import csv
import json
from pathlib import Path

import pytest

from scripts.audit_sefcri_yellowtail_2014 import (
    audit_csv,
    load_yellowtail_codes,
    run,
)


COLUMNS = [
    "PRIMARY_SAMPLE_UNIT", "Year", "Month", "DAY", "STATION_NR",
    "LAT_DEGREES", "LON_DEGREES", "DEPTH", "UNDERWATER_VISIBILITY",
    "HABITAT_CD", "RUGOSITY_CD", "SUBREGION_NR", "SPECIES_NR",
    "SPECIES_CD", "LEN", "NUM", "TIME_SEEN", "MPA_NR", "PROT",
    "STRAT", "REGION",
]


def write_csv(path: Path, rows):
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(rows)


def row(psu, station, species_nr, species_code, num, lat=26.1, lon=-80.2, length=20):
    return {
        "PRIMARY_SAMPLE_UNIT": str(psu), "Year": "2014", "Month": "6", "DAY": "12",
        "STATION_NR": str(station), "LAT_DEGREES": str(lat), "LON_DEGREES": str(lon),
        "DEPTH": "12.5", "UNDERWATER_VISIBILITY": "8", "HABITAT_CD": "A",
        "RUGOSITY_CD": "1", "SUBREGION_NR": "1", "SPECIES_NR": str(species_nr),
        "SPECIES_CD": species_code, "LEN": str(length), "NUM": str(num),
        "TIME_SEEN": "1", "MPA_NR": "0", "PROT": "0", "STRAT": "A",
        "REGION": "SEFCRI",
    }


def write_dictionary(path: Path):
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=["SPECIES_NR", "Species_Code", "Scientific_name", "Common_name"],
        )
        writer.writeheader()
        writer.writerow({
            "SPECIES_NR": "123", "Species_Code": "OCY_CHR",
            "Scientific_name": "Ocyurus chrysurus", "Common_name": "Yellowtail Snapper",
        })
        writer.writerow({
            "SPECIES_NR": "456", "Species_Code": "CEN_UND",
            "Scientific_name": "Centropomus undecimalis", "Common_name": "Common Snook",
        })




def test_species_dictionary_accepts_noaa_published_species_cd_header(tmp_path):
    path = tmp_path / "noaa_species.csv"
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=["SPECIES_NR", "SPECIES_CD", "SCIENTIFIC_NAME", "COMMON_NAME"],
        )
        writer.writeheader()
        writer.writerow({
            "SPECIES_NR": "133", "SPECIES_CD": "OCY CHRY",
            "SCIENTIFIC_NAME": "Ocyurus chrysurus",
            "COMMON_NAME": "yellowtail snapper",
        })
    result = load_yellowtail_codes(path)
    assert result["species_code"] == "OCY CHRY"
    assert result["species_nr"] == "133"

def test_species_dictionary_resolves_yellowtail_code(tmp_path):
    path = tmp_path / "species.csv"
    write_dictionary(path)
    result = load_yellowtail_codes(path)
    assert result["species_code"] == "OCY_CHR"
    assert result["species_nr"] == "123"



def test_audit_accepts_noaa_uppercase_year_and_month_headers(tmp_path):
    source = tmp_path / "noaa_uppercase.csv"
    columns = [name.upper() for name in COLUMNS]
    with source.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns)
        writer.writeheader()
        source_row = row(1, 1, 133, "OCY CHRY", 2)
        writer.writerow({key.upper(): value for key, value in source_row.items()})
    dictionary = {
        "species_code": "OCY CHRY", "species_nr": "133",
        "scientific_name": "Ocyurus chrysurus",
        "common_name": "yellowtail snapper", "dictionary_matches": [],
    }
    summary = audit_csv(source, dictionary, tmp_path / "out")
    assert summary["counts"]["source_rows"] == 1
    assert summary["counts"]["yellowtail_positive_rows"] == 1

def test_audit_separates_positive_zero_and_missing_species_rows(tmp_path):
    source = tmp_path / "source.csv"
    output = tmp_path / "out"
    write_csv(source, [
        row(1, 1, 123, "OCY_CHR", 2),
        row(1, 2, 123, "OCY_CHR", 0),
        row(1, 3, 456, "CEN_UND", 1),
        row(1, 4, 123, "OCY_CHR", ""),
        row(1, 5, 123, "OCY_CHR", "."),
    ])
    dictionary = {
        "species_code": "OCY_CHR", "species_nr": "123",
        "scientific_name": "Ocyurus chrysurus",
        "common_name": "Yellowtail Snapper", "dictionary_matches": [],
    }
    summary = audit_csv(source, dictionary, output)
    counts = summary["counts"]
    assert counts["source_rows"] == 5
    assert counts["unique_primary_sampling_units"] == 1
    assert counts["unique_secondary_sampling_units"] == 5
    assert counts["yellowtail_positive_rows"] == 1
    assert counts["yellowtail_explicit_zero_rows"] == 1
    assert counts["yellowtail_unknown_count_rows"] == 2
    assert counts["secondary_sampling_units_with_unknown_yellowtail_count"] == 2
    assert counts["secondary_sampling_units_with_no_yellowtail_record"] == 1
    assert summary["interpretation"]["no_yellowtail_record_is_absence"] is False
    assert summary["interpretation"]["zero_rows_are_source_generated_analysis_ready_values"] is True
    assert summary["interpretation"]["zero_only_secondary_sampling_units_are_validated_non_detections"] is False
    statuses = list(csv.DictReader((output / "yellowtail_2014_sefcri_sample_status.csv").open()))
    assert {item["yellowtail_sample_status"] for item in statuses} == {
        "positive_observation", "explicit_zero_record",
        "yellowtail_record_count_unknown", "no_yellowtail_record",
    }


def test_audit_counts_primary_secondary_and_mixed_zero_positive_units(tmp_path):
    source = tmp_path / "source.csv"
    write_csv(source, [
        row(1, 1, 123, "OCY_CHR", 1),
        row(1, 1, 123, "OCY_CHR", 0),
        row(1, 2, 123, "OCY_CHR", 0),
        row(2, 1, 123, "OCY_CHR", 2),
    ])
    dictionary = {
        "species_code": "OCY_CHR", "species_nr": "123",
        "scientific_name": "Ocyurus chrysurus",
        "common_name": "Yellowtail Snapper", "dictionary_matches": [],
    }
    summary = audit_csv(source, dictionary, tmp_path / "out")
    counts = summary["counts"]
    assert counts["unique_primary_sampling_units"] == 2
    assert counts["unique_secondary_sampling_units"] == 3
    assert counts["yellowtail_secondary_sampling_units_positive"] == 2
    assert counts["yellowtail_secondary_sampling_units_zero_only"] == 1
    assert counts["secondary_sampling_units_with_positive_and_zero_rows"] == 1
    assert counts["zero_rows_in_positive_secondary_sampling_units"] == 1


def test_audit_accepts_observed_northern_sefcri_coordinate(tmp_path):
    source = tmp_path / "source.csv"
    write_csv(source, [row(1, 1, 123, "OCY_CHR", 1, lat=27.18972, lon=-80.04268)])
    dictionary = {
        "species_code": "OCY_CHR", "species_nr": "123",
        "scientific_name": "Ocyurus chrysurus",
        "common_name": "Yellowtail Snapper", "dictionary_matches": [],
    }
    summary = audit_csv(source, dictionary, tmp_path / "out")
    assert summary["counts"]["yellowtail_positive_rows"] == 1


def test_audit_rejects_coordinates_outside_accession_bounds(tmp_path):
    source = tmp_path / "source.csv"
    write_csv(source, [row(1, 1, 123, "OCY_CHR", 1, lat=28.0)])
    dictionary = {
        "species_code": "OCY_CHR", "species_nr": "123",
        "scientific_name": "Ocyurus chrysurus",
        "common_name": "Yellowtail Snapper", "dictionary_matches": [],
    }
    with pytest.raises(ValueError, match="outside NCEI accession bounds"):
        audit_csv(source, dictionary, tmp_path / "out")


def test_audit_rejects_species_code_number_disagreement(tmp_path):
    source = tmp_path / "source.csv"
    write_csv(source, [row(1, 1, 123, "CEN_UND", 1)])
    dictionary = {
        "species_code": "OCY_CHR", "species_nr": "123",
        "scientific_name": "Ocyurus chrysurus",
        "common_name": "Yellowtail Snapper", "dictionary_matches": [],
    }
    with pytest.raises(ValueError, match="code/number disagreement"):
        audit_csv(source, dictionary, tmp_path / "out")


def test_audit_rejects_inconsistent_sample_context(tmp_path):
    source = tmp_path / "source.csv"
    first = row(1, 1, 123, "OCY_CHR", 1)
    second = row(1, 1, 456, "CEN_UND", 1, lon=-80.5)
    write_csv(source, [first, second])
    dictionary = {
        "species_code": "OCY_CHR", "species_nr": "123",
        "scientific_name": "Ocyurus chrysurus",
        "common_name": "Yellowtail Snapper", "dictionary_matches": [],
    }
    with pytest.raises(ValueError, match="Inconsistent sample context"):
        audit_csv(source, dictionary, tmp_path / "out")


def test_audit_rejects_missing_required_columns(tmp_path):
    source = tmp_path / "source.csv"
    source.write_text("Year,NUM\n2014,1\n", encoding="utf-8")
    dictionary = {
        "species_code": "OCY_CHR", "species_nr": "123",
        "scientific_name": "Ocyurus chrysurus",
        "common_name": "Yellowtail Snapper", "dictionary_matches": [],
    }
    with pytest.raises(ValueError, match="missing required columns"):
        audit_csv(source, dictionary, tmp_path / "out")


def test_species_dictionary_reports_actual_headers_when_schema_differs(tmp_path):
    path = tmp_path / "species.csv"
    path.write_text(
        "\n".join([
            "SPECIES_NR;Species_Code;Scientific_name;Common_name",
            "123;OCY_CHR;Ocyurus chrysurus;Yellowtail Snapper",
        ]) + "\n",
        encoding="utf-8",
    )
    result = load_yellowtail_codes(path)
    assert result["species_code"] == "OCY_CHR"



def test_run_reuses_existing_verified_source_files(tmp_path, monkeypatch):
    output = tmp_path / "audit"
    source = output / "source"
    source.mkdir(parents=True)
    write_csv(source / "sefcri2014_dat2.csv", [
        row(1, 1, 123, "OCY_CHR", 2),
    ])
    write_dictionary(source / "CodeDictionary_Sept2018_SPECIES.csv")

    def fail_download(*args, **kwargs):
        raise AssertionError("Existing source files should be reused without network access")

    monkeypatch.setattr("scripts.audit_sefcri_yellowtail_2014.download_file", fail_download)
    summary = run(output)

    assert summary["counts"]["yellowtail_positive_rows"] == 1
    assert summary["source"]["csv_download"]["status"] == "reused_existing_file"
    assert summary["source"]["species_dictionary_download"]["status"] == "reused_existing_file"
    manifest = json.loads((output / "source-download-manifest.json").read_text())
    assert manifest["csv_download"]["sha256"] == summary["source"]["source_csv_sha256"]

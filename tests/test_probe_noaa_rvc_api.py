import io
import zipfile

from scripts.probe_noaa_rvc_api import inspect_zip, run


def make_zip():
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as archive:
        archive.writestr(
            "samples.csv",
            "PRIMARY_SAMPLE_UNIT,STATION_NR,YEAR,MONTH,DAY,SPECIES_CD,NUM,REGION,sample_year\n"
            "PSU1,1,2014,5,10,HAEPLUM,0,SEFCRI,2014\n"
            "PSU1,1,2014,5,10,SERVO,2,SEFCRI,2014\n"
            "PSU2,1,2014,5,11,HAE PLUM,0.5,SEFCRI,2013\n"
            "PSU3,1,2014,5,12,SERVO,2,SEFCRI,2014\n"
        )
    return buffer.getvalue()


def test_inspect_zip_reports_schema_and_ssu_zero_coverage(tmp_path):
    report = inspect_zip(make_zip(), 2014, tmp_path)
    item = report["csv_files"][0]
    assert item["row_count"] == 4
    assert item["key_fields_present"]["PRIMARYSAMPLEUNIT"]
    assert item["white_grunt_code_row_count"] == 2
    assert item["white_grunt_NUM_value_counts"] == {"0": 1, "0.5": 1}
    assert item["ssu_summary"]["parent_ssu_universe_count"] == 3
    assert item["ssu_summary"]["target_species_ssu_count"] == 2
    assert item["ssu_summary"]["target_species_ssu_coverage_pct"] == 66.667
    assert item["ssu_summary"]["target_positive_ssu_count"] == 1
    assert item["ssu_summary"]["target_explicit_zero_only_ssu_count"] == 1
    assert item["ssu_summary"]["target_missing_row_ssu_count"] == 1
    assert item["sample_year_quality"]["field_present"] is True
    assert item["sample_year_quality"]["mismatch_with_YEAR_row_count"] == 1
    assert (tmp_path / "noaa_rvc_sefcri_2014_samples.zip").exists()


def test_invalid_target_num_is_unknown_not_zero(tmp_path):
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as archive:
        archive.writestr(
            "samples.csv",
            "PRIMARY_SAMPLE_UNIT,STATION_NR,YEAR,MONTH,DAY,SPECIES_CD,NUM,REGION\n"
            "PSU1,1,2014,5,10,HAEPLUM,NA,SEFCRI\n"
        )
    item = inspect_zip(buffer.getvalue(), 2014, tmp_path)["csv_files"][0]
    assert item["ssu_summary"]["target_unknown_num_ssu_count"] == 1
    assert item["ssu_summary"]["target_explicit_zero_only_ssu_count"] == 0


def test_run_records_each_year_failure_without_raising(tmp_path):
    calls = []

    def fail(url):
        calls.append(url)
        raise TimeoutError("fixture timeout")

    report = run(tmp_path, years=(2014, 2016), downloader=fail)
    assert len(calls) == 2
    assert [row["status"] for row in report["results"]] == ["failed", "failed"]
    assert all("region=SEFCRI" in url for url in calls)
    assert all("//samples/" not in url for url in calls)

import csv
from scripts.audit_sefcri_2014_denominator import audit_denominators

def write_csv(path, headers, rows):
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=headers)
        writer.writeheader(); writer.writerows(rows)

def test_reconciles_site_and_station_denominators_without_normalizing_psus(tmp_path):
    analysis, boatlog = tmp_path / "analysis.csv", tmp_path / "boatlog.csv"
    write_csv(analysis, ["REGION","PRIMARY_SAMPLE_UNIT","YEAR","MONTH","DAY","STATION_NR"], [
        {"REGION":"SEFCRI","PRIMARY_SAMPLE_UNIT":"3001U","YEAR":"2014","MONTH":"6","DAY":"1","STATION_NR":"1"},
        {"REGION":"SEFCRI","PRIMARY_SAMPLE_UNIT":"3001U","YEAR":"2014","MONTH":"6","DAY":"1","STATION_NR":"1"},
        {"REGION":"SEFCRI","PRIMARY_SAMPLE_UNIT":"3001U","YEAR":"2014","MONTH":"6","DAY":"1","STATION_NR":"2"},
        {"REGION":"SEFCRI","PRIMARY_SAMPLE_UNIT":"3002H","YEAR":"2014","MONTH":"6","DAY":"2","STATION_NR":"1"},
        {"REGION":"SEFCRI","PRIMARY_SAMPLE_UNIT":"3002U","YEAR":"2014","MONTH":"6","DAY":"2","STATION_NR":"2"},
        {"REGION":"DRTO","PRIMARY_SAMPLE_UNIT":"9001U","YEAR":"2014","MONTH":"6","DAY":"1","STATION_NR":"1"},
    ])
    write_csv(boatlog, ["siteid","YEAR","MONTH","DAY","STATION_NR","REPLICATE_CD"], [
        {"siteid":"3001","YEAR":"2014","MONTH":"6","DAY":"1","STATION_NR":"1","REPLICATE_CD":"A"},
        {"siteid":"3001","YEAR":"2014","MONTH":"6","DAY":"1","STATION_NR":"1","REPLICATE_CD":"B"},
        {"siteid":"3001","YEAR":"2014","MONTH":"6","DAY":"1","STATION_NR":"2","REPLICATE_CD":"A"},
        {"siteid":"3002","YEAR":"2014","MONTH":"6","DAY":"2","STATION_NR":"1","REPLICATE_CD":"A"},
        {"siteid":"3002","YEAR":"2014","MONTH":"6","DAY":"2","STATION_NR":"2","REPLICATE_CD":"A"},
        {"siteid":"3003","YEAR":"2014","MONTH":"6","DAY":"3","STATION_NR":"1","REPLICATE_CD":"A"},
    ])
    summary, site_rows = audit_denominators(analysis, boatlog)
    assert summary["analysis_ready"]["literal_primary_sample_unit_count"] == 3
    assert summary["analysis_ready"]["numeric_stem_candidate_count"] == 2
    assert summary["analysis_ready"]["distinct_psu_station_date_keys"] == 4
    assert summary["analysis_ready"]["candidate_key_collisions_across_literal_psus"] == []
    assert summary["candidate_join"]["matched_analysis_ready_keys"] == 4
    assert summary["candidate_join"]["boatlog_siteids_without_analysis_ready_stem"] == ["3003"]
    assert summary["candidate_join"]["boatlog_keys_without_analysis_ready_match"] == 1
    assert summary["interpretation_limits"]["H_U_suffix_semantics_established"] is False
    assert {row["candidate_siteid"] for row in site_rows} == {"3001","3002","3003"}
    assert any(row["literal_primary_sample_units"] == "3002H;3002U" for row in site_rows)

def test_rejects_unexpected_primary_sample_unit(tmp_path):
    analysis, boatlog = tmp_path / "analysis.csv", tmp_path / "boatlog.csv"
    write_csv(analysis, ["REGION","PRIMARY_SAMPLE_UNIT","YEAR","MONTH","DAY","STATION_NR"],
        [{"REGION":"SEFCRI","PRIMARY_SAMPLE_UNIT":"3001","YEAR":"2014","MONTH":"6","DAY":"1","STATION_NR":"1"}])
    write_csv(boatlog, ["siteid","YEAR","MONTH","DAY","STATION_NR","REPLICATE_CD"], [])
    try: audit_denominators(analysis, boatlog)
    except ValueError as exc: assert "Unexpected literal PRIMARY_SAMPLE_UNIT" in str(exc)
    else: raise AssertionError("unexpected PSU format should fail closed")

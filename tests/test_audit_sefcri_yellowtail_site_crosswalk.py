import csv
import json
from pathlib import Path

import pytest

from scripts.audit_sefcri_yellowtail_site_crosswalk import (
    acquire_boatlog_sources,
    build_session,
    boatlog_identity_diagnostics,
    build_boatlog_source_diagnostics,
    candidate_crosswalk,
    compare_boatlog_versions,
    load_boatlog,
    load_target_samples,
    parse_psu_stem,
    parse_sampling_points,
)


def test_psu_stem_parser_is_explicitly_limited_to_h_u_suffixes():
    assert parse_psu_stem("3001U") == "3001"
    assert parse_psu_stem("3001H") == "3001"
    assert parse_psu_stem("3001") is None
    assert parse_psu_stem("AB3001U") is None


def test_sampling_points_preserve_no_id_limitation(tmp_path):
    path = tmp_path / "points.txt"
    path.write_text("-80.1 26.1\n-80.1 26.1\n-70.0 30.0\nnot a point\n", encoding="utf-8")
    result = parse_sampling_points(path)
    assert result["nonblank_lines_parsed"] == 3
    assert result["unique_coordinate_pairs"] == 2
    assert result["duplicate_coordinate_rows"] == 1
    assert result["south_florida_bounds_matches"] == 2
    assert result["invalid_or_noncoordinate_line_count"] == 1
    assert "No PSU/site ID" in result["note"]


def test_candidate_crosswalk_requires_stem_station_and_date():
    targets = [{
        "psu": "3001U", "psu_stem_candidate": "3001", "station_nr": "2",
        "sample_date": "2014-06-12", "lat": 26.1, "lon": -80.1,
    }, {
        "psu": "3002H", "psu_stem_candidate": "3002", "station_nr": "2",
        "sample_date": "2014-06-12", "lat": 26.2, "lon": -80.2,
    }]
    boatlog = [{
        "siteid": "3001", "station_nr": "2", "sample_date": "2014-06-12",
        "lat": 26.10001, "lon": -80.10001,
    }]
    result = candidate_crosswalk(targets, boatlog)
    assert result["target_rows_with_H_or_U_numeric_stem"] == 2
    assert result["target_rows_matching_candidate_boatlog_key"] == 1
    assert result["target_rows_not_matching_candidate_boatlog_key"] == 1
    assert result["distinct_matched_literal_psus"] == 1
    assert result["interpretation"].startswith("Exploratory key test only")


def test_boatlog_schema_requires_site_station_and_fieldid(tmp_path):
    path = tmp_path / "boatlog.csv"
    path.write_text("fieldid,siteid,STATION_NR,Year,Month,Day,lat,lon\nA,3001,2,2014,6,12,26.1,-80.1\n", encoding="utf-8")
    _, rows = load_boatlog(path)
    assert rows[0]["siteid"] == "3001"
    assert rows[0]["station_nr"] == "2"
    assert rows[0]["sample_date"] == "2014-06-12"


def test_boatlog_schema_mismatch_is_actionable(tmp_path):
    path = tmp_path / "boatlog.csv"
    path.write_text("siteid,lat,lon\n3001,26.1,-80.1\n", encoding="utf-8")
    with pytest.raises(ValueError, match="schema missing fields"):
        load_boatlog(path)


def test_boatlog_preserves_four_digit_siteid_leading_zero(tmp_path):
    path = tmp_path / "boatlog.csv"
    path.write_text("fieldid,siteid,STATION_NR,Year,Month,Day,lat,lon\n00011,0011,2,2014,6,12,26.1,-80.1\n", encoding="utf-8")
    _, rows = load_boatlog(path)
    assert rows[0]["siteid"] == "0011"


def test_noaa_download_session_retries_transient_failures():
    session = build_session()
    try:
        retry = session.get_adapter("https://").max_retries
        assert retry.total == 6
        assert retry.connect == 6
        assert retry.read == 4
        assert retry.status == 5
        assert 503 in retry.status_forcelist
    finally:
        session.close()


def test_target_samples_accept_uppercase_status_csv_headers(tmp_path):
    path = tmp_path / "sample_status.csv"
    path.write_text(
        "PRIMARY_SAMPLE_UNIT,YEAR,MONTH,DAY,STATION_NR,LAT_DEGREES,LON_DEGREES\n"
        "3001U,2014,6,12,2,26.1,-80.1\n",
        encoding="utf-8",
    )
    rows = load_target_samples(path)
    assert rows == [{
        "psu": "3001U",
        "psu_stem_candidate": "3001",
        "station_nr": "2",
        "sample_date": "2014-06-12",
        "lat": 26.1,
        "lon": -80.1,
    }]


def test_candidate_crosswalk_reports_all_replicates_not_only_nearest():
    targets = [{
        "psu": "3001U", "psu_stem_candidate": "3001", "station_nr": "2",
        "sample_date": "2014-06-12", "lat": 26.1, "lon": -80.1,
    }]
    boatlog = [{
        "siteid": "3001", "station_nr": "2", "sample_date": "2014-06-12",
        "lat": 26.1, "lon": -80.1, "replicate_cd": "A",
    }, {
        "siteid": "3001", "station_nr": "2", "sample_date": "2014-06-12",
        "lat": 26.10001, "lon": -80.10001, "replicate_cd": "B",
    }]
    result = candidate_crosswalk(targets, boatlog)
    assert result["candidate_key_cardinality_by_target_rows"] == {"2": 1}
    assert result["candidate_boatlog_rows_examined"] == 2
    assert result["candidate_replicate_code_counts"] == {"A": 1, "B": 1}
    assert result["target_rows_with_all_candidate_coordinates_exact"] == 0
    assert result["candidate_coordinate_delta_degrees"]["exact_match_candidate_rows"] == 1
    assert result["candidate_coordinate_delta_degrees"]["candidate_rows"] == 2


def test_candidate_crosswalk_reports_paired_h_u_pattern_without_assigning_meaning():
    targets = [{
        "psu": "3001H", "psu_stem_candidate": "3001", "station_nr": "2",
        "sample_date": "2014-06-12", "lat": 26.1, "lon": -80.1,
    }, {
        "psu": "3001U", "psu_stem_candidate": "3001", "station_nr": "1",
        "sample_date": "2014-06-12", "lat": 26.2, "lon": -80.2,
    }]
    result = candidate_crosswalk(targets, [])
    pattern = result["psu_suffix_pattern"]
    assert pattern["distinct_numeric_stems"] == 1
    assert pattern["stems_with_both_H_and_U"] == 1
    assert pattern["paired_stems_with_one_record_each"] == 1
    assert pattern["paired_stems_with_same_sample_date"] == 1
    assert pattern["paired_stems_with_distinct_station_numbers"] == 1
    assert pattern["station_number_pair_patterns"] == {"H=2,U=1": 1}
    assert "not established" in pattern["interpretation"]



def test_candidate_crosswalk_reports_boatlog_keys_without_target_ssus():
    targets = [{
        "psu": "3001U", "psu_stem_candidate": "3001", "station_nr": "2",
        "sample_date": "2014-06-12", "lat": 26.1, "lon": -80.1,
    }]
    boatlog = [{
        "siteid": "3001", "station_nr": "2", "sample_date": "2014-06-12",
        "lat": 26.1, "lon": -80.1, "replicate_cd": "A",
    }, {
        "siteid": "3002", "station_nr": "1", "sample_date": "2014-06-13",
        "lat": 26.2, "lon": -80.2, "replicate_cd": "A",
    }]
    result = candidate_crosswalk(targets, boatlog)
    assert result["boatlog_keys_without_target_ssu"]["count"] == 1
    assert result["boatlog_keys_without_target_ssu"]["examples"] == [{
        "siteid": "3002", "station_nr": "1", "sample_date": "2014-06-13",
    }]
    assert result["boatlog_siteids_without_target_stem"] == {
        "count": 1, "siteids": ["3002"],
    }


def test_boatlog_identity_diagnostics_checks_site_station_replicate_components():
    rows = [{
        "fieldid": "30012A", "siteid": "3001", "station_nr": "2", "replicate_cd": "A",
    }, {
        "fieldid": "30012B", "siteid": "3001", "station_nr": "2", "replicate_cd": "B",
    }]
    result = boatlog_identity_diagnostics(rows)
    assert result["fieldid_length_distribution"] == {"6": 2}
    assert result["fieldid_rows_matching_site_station_replicate_components"] == 2
    assert result["fieldid_rows_checked"] == 2
    assert result["replicate_code_counts"] == {"A": 1, "B": 1}


def test_intermediate_final_boatlog_comparison_reports_exact_fieldid_and_field_changes(tmp_path):
    intermediate = tmp_path / "intermediate.csv"
    final = tmp_path / "final.csv"
    intermediate.write_text(
        "fieldid,date,lat,lon,comments\n"
        "30012A,2014-06-12,26.1,-80.1,original\n"
        "30022A,2014-06-13,26.2,-80.2,kept\n",
        encoding="utf-8",
    )
    final.write_text(
        "fieldid,date,lat,lon,comments,siteid,STATION_NR,REPLICATE_CD\n"
        "30012A,2014-06-12,26.1,-80.1,corrected,3001,2,A\n"
        "30032A,2014-06-14,26.3,-80.3,new,3003,2,A\n",
        encoding="utf-8",
    )
    result = compare_boatlog_versions(intermediate, final)
    assert result["intermediate"]["rows"] == 2
    assert result["final"]["rows"] == 2
    assert result["common_columns"] == ["comments", "date", "fieldid", "lat", "lon"]
    comparison = result["fieldid_comparison"]
    assert comparison["shared_distinct_fieldids"] == 1
    assert comparison["intermediate_only_distinct_fieldids"] == 1
    assert comparison["final_only_distinct_fieldids"] == 1
    assert comparison["changed_common_field_counts"] == {"comments": 1}
    assert comparison["shared_unique_fieldids_with_any_common_field_difference"] == 1
    assert comparison["changed_field_examples"] == [
        {"fieldid": "30012A", "changed_common_fields": ["comments"]}
    ]


def test_intermediate_final_boatlog_comparison_falls_back_to_schema_inventory(tmp_path):
    intermediate = tmp_path / "intermediate.csv"
    final = tmp_path / "final.csv"
    intermediate.write_text("date,lat,lon\n2014-06-12,26.1,-80.1\n", encoding="utf-8")
    final.write_text("siteid,STATION_NR,date,lat,lon\n3001,2,2014-06-12,26.1,-80.1\n", encoding="utf-8")
    result = compare_boatlog_versions(intermediate, final)
    assert result["fieldid_comparison"]["performed"] is False
    assert result["intermediate"]["rows"] == 1
    assert result["final"]["rows"] == 1



def test_boatlog_source_diagnostics_do_not_require_species_audit_directory(tmp_path):
    source_dir = tmp_path / "source"
    source_dir.mkdir()
    with (source_dir / "boatlog.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["fieldid", "siteid", "STATION_NR", "Year", "Month", "Day", "lat", "lon", "REPLICATE_CD"])
        writer.writerow(["30012A", "3001", "2", "2014", "6", "12", "26.1", "-80.1", "A"])
    with (source_dir / "intermediate_boatlog.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["fieldid", "date", "lat", "lon"])
        writer.writerow(["30012A", "2014-06-12", "26.1", "-80.1"])
    result = build_boatlog_source_diagnostics(source_dir, {"boatlog": {"status": "downloaded"}})
    assert result["boatlog"]["rows"] == 1
    assert result["intermediate_vs_final_boatlog"]["fieldid_comparison"]["performed"] is True
    assert result["guardrails"]["analysis_ready_species_csv_required"] is False
    assert result["guardrails"]["candidate_crosswalk_performed"] is False


def test_boatlog_source_diagnostics_remains_useful_when_final_source_missing(tmp_path):
    source_dir = tmp_path / "source"
    source_dir.mkdir()
    (source_dir / "intermediate_boatlog.csv").write_text(
        "fieldid,date,lat,lon\n30012A,2014-06-12,26.1,-80.1\n",
        encoding="utf-8",
    )
    result = build_boatlog_source_diagnostics(source_dir, {"boatlog": {"status": "failed"}})
    assert result["boatlog"] is None
    assert result["intermediate_vs_final_boatlog"] is None
    assert result["source_acquisition"]["boatlog"]["status"] == "failed"
    assert result["guardrails"]["production_eligible"] is False



def test_boatlog_acquisition_checkpoints_each_source_and_records_status(tmp_path, monkeypatch):
    import scripts.audit_sefcri_yellowtail_site_crosswalk as audit_module

    calls = []

    def fake_download(url, path, session=None, timeout=(30, 240)):
        if calls:
            checkpoint = json.loads(
                (tmp_path / "boatlog_source_acquisition.json").read_text(encoding="utf-8")
            )
            first_key = next(iter(audit_module.SOURCES))
            assert checkpoint["source_acquisition"][first_key]["status"] == "downloaded"
        calls.append((url, timeout))
        return {"url": url, "bytes": 12, "sha256": f"hash-{len(calls)}", "content_type": "text/csv"}

    monkeypatch.setattr(audit_module, "download", fake_download)
    report = acquire_boatlog_sources(tmp_path)

    assert len(calls) == len(audit_module.SOURCES)
    assert all(timeout == (20, 90) for _, timeout in calls)
    assert report["acquisition_complete"] is True
    assert report["acquisition_progress"] == {
        "sources_total": len(audit_module.SOURCES),
        "sources_finished": len(audit_module.SOURCES),
        "sources_succeeded": len(audit_module.SOURCES),
    }
    saved = json.loads((tmp_path / "boatlog_source_acquisition.json").read_text(encoding="utf-8"))
    assert saved["source_acquisition"] == report["source_acquisition"]


def test_boatlog_acquisition_preserves_partial_success_after_source_failure(tmp_path, monkeypatch):
    import scripts.audit_sefcri_yellowtail_site_crosswalk as audit_module

    calls = []

    def fake_download(url, path, session=None, timeout=(30, 240)):
        calls.append(url)
        if len(calls) == 2:
            raise TimeoutError("simulated NOAA timeout")
        return {"url": url, "bytes": 8, "sha256": f"hash-{len(calls)}", "content_type": "text/csv"}

    monkeypatch.setattr(audit_module, "download", fake_download)
    monkeypatch.setattr(
        audit_module, "recover_intermediate_boatlog_from_archive",
        lambda path: (_ for _ in ()).throw(RuntimeError("simulated archive fallback failure")),
    )
    report = acquire_boatlog_sources(tmp_path)

    statuses = [item["status"] for item in report["source_acquisition"].values()]
    assert statuses[0] == "downloaded"
    assert statuses[1] == "failed"
    assert statuses[2:] == ["downloaded"] * (len(statuses) - 2)
    assert report["acquisition_complete"] is False
    assert report["acquisition_progress"]["sources_finished"] == len(statuses)
    assert report["acquisition_progress"]["sources_succeeded"] == len(statuses) - 1
    assert (tmp_path / "boatlog_source_acquisition.json").is_file()


def test_intermediate_boatlog_uses_archive_fallback_after_direct_timeout(tmp_path, monkeypatch):
    import scripts.audit_sefcri_yellowtail_site_crosswalk as audit_module

    calls = []

    def fake_download(url, path, session=None, timeout=(30, 240)):
        calls.append(url)
        if "boatlog_corrected.csv" in url:
            raise TimeoutError("simulated slow NOAA individual-file endpoint")
        return {"url": url, "bytes": 8, "sha256": f"hash-{len(calls)}", "content_type": "text/csv"}

    def fake_archive_recovery(path):
        path.write_text(
            "fieldid,date\\n30012A,2014-06-12\\n", encoding="utf-8"
        )
        return {
            "bytes": path.stat().st_size,
            "sha256": "archive-member-hash",
            "archive_url": "https://example.test/archive.tar.gz",
            "archive_bytes": 1234,
            "archive_sha256": "archive-hash",
            "archive_member": "RAW_Data/SEFCRI/SEFCRI_boat_logs-boatlog_corrected.csv",
            "content_type": "extracted NOAA archive member",
        }

    monkeypatch.setattr(audit_module, "download", fake_download)
    monkeypatch.setattr(audit_module, "recover_intermediate_boatlog_from_archive", fake_archive_recovery)
    report = acquire_boatlog_sources(tmp_path)

    intermediate = report["source_acquisition"]["intermediate_boatlog"]
    assert intermediate["status"] == "recovered_from_archive"
    assert intermediate["archive_sha256"] == "archive-hash"
    assert intermediate["sha256"] == "archive-member-hash"
    assert (tmp_path / "source" / "intermediate_boatlog.csv").is_file()
    assert report["acquisition_complete"] is True
    assert report["acquisition_progress"]["sources_succeeded"] == len(audit_module.SOURCES)


def test_archive_recovery_extracts_only_expected_intermediate_member(tmp_path, monkeypatch):
    import hashlib
    import io
    import tarfile
    import scripts.audit_sefcri_yellowtail_site_crosswalk as audit_module

    csv_bytes = b"fieldid,date\\n30012A,2014-06-12\\n"
    archive_buffer = io.BytesIO()
    with tarfile.open(fileobj=archive_buffer, mode="w:gz") as archive:
        member = tarfile.TarInfo(
            "0156445.3.3/RAW_Data/SEFCRI/SEFCRI_boat_logs-boatlog_corrected.csv"
        )
        member.size = len(csv_bytes)
        archive.addfile(member, io.BytesIO(csv_bytes))
    archive_bytes = archive_buffer.getvalue()

    class FakeResponse:
        headers = {"Content-Length": str(len(archive_bytes))}

        def raise_for_status(self):
            return None

        def iter_content(self, chunk_size):
            yield archive_bytes

        def close(self):
            return None

    class FakeSession:
        def get(self, *args, **kwargs):
            assert kwargs["timeout"] == (30, 300)
            assert kwargs["stream"] is True
            return FakeResponse()

        def close(self):
            return None

    monkeypatch.setattr(audit_module, "build_session", lambda: FakeSession())
    destination = tmp_path / "intermediate_boatlog.csv"
    result = audit_module.recover_intermediate_boatlog_from_archive(destination)

    assert destination.read_bytes() == csv_bytes
    assert result["sha256"] == hashlib.sha256(csv_bytes).hexdigest()
    assert result["archive_sha256"] == hashlib.sha256(archive_bytes).hexdigest()
    assert result["archive_bytes"] == len(archive_bytes)
    assert result["archive_member"].endswith(
        "RAW_Data/SEFCRI/SEFCRI_boat_logs-boatlog_corrected.csv"
    )
    assert not (tmp_path / "0156445.3.3-intermediate-fallback.tar.gz").exists()

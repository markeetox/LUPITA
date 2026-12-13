import io
import json
import tarfile
from pathlib import Path

import pytest

from scripts.audit_sefcri_2016_process_archive import (
    ARCHIVE_URL, classify_member, download_archive, inventory_and_extract, run, safe_relative_path,
)


def _add_file(tar, name, content):
    data = content.encode("utf-8")
    info = tarfile.TarInfo(name)
    info.size = len(data)
    tar.addfile(info, io.BytesIO(data))


def test_default_archive_url_targets_the_versioned_tarball():
    assert ARCHIVE_URL.endswith("/download/169400.2.2.tar.gz")
    assert "/accession/download/" not in ARCHIVE_URL

def test_classify_member_selects_sefcri_raw_and_fish_dictionary_sources():
    assert classify_member("DataArchivePackage/DataArchivePackage/RAW_Data/SEFCRI/sample.csv") == "sefcri_raw_data"
    assert classify_member("data/0-data/SEFCRI_Fish_Samples.xlsx") == "original_sefcri_or_fish_source"
    assert classify_member("Data_Documentation/Data_Dictionaries/RawDataDictionary_Fish-Sample.csv") == "data_documentation"
    assert classify_member("Data_Sets/Raw_Data/SEFCRI/verify_4_psu_sefcri2016-verify_4_psu_corrected.csv") == "sefcri_raw_data"
    assert classify_member("DataArchivePackage/DataArchivePackage/RAW_Data/DRTO/sample.csv") is None
    assert classify_member("DataArchivePackage/DataArchivePackage/AnalysisReadyDatasets/SEFCRI_2016_AnalysisReady.csv") is None


def test_safe_relative_path_rejects_traversal_and_absolute_paths():
    with pytest.raises(ValueError, match="Unsafe"):
        safe_relative_path("../escape.csv")
    with pytest.raises(ValueError, match="Unsafe"):
        safe_relative_path("/tmp/escape.csv")


def test_inventory_extracts_only_relevant_files_and_hashes_them(tmp_path):
    archive_path = tmp_path / "test.tar.gz"
    with tarfile.open(archive_path, "w:gz") as tar:
        _add_file(tar, "pkg/DataArchivePackage/DataArchivePackage/RAW_Data/SEFCRI/sample.csv", "id,value\n1,2\n")
        _add_file(tar, "pkg/DataArchivePackage/DataArchivePackage/RAW_Data/DRTO/sample.csv", "not extracted\n")
        _add_file(tar, "pkg/DataArchivePackage/DataArchivePackage/AnalysisReadyDatasets/SEFCRI_2016_AnalysisReady.csv", "not extracted\n")
        _add_file(tar, "pkg/Data_Documentation/RawDataDictionary_Fish-Sample.csv", "field,description\n")
        _add_file(tar, "pkg/data/0-data/SEFCRI_Fish_Samples.xlsx", "excel placeholder\n")
    result = inventory_and_extract(archive_path, tmp_path / "out")
    assert result["archive_member_count"] == 5
    assert result["relevant_member_count"] == 3
    assert result["extracted_file_count"] == 3
    extracted = tmp_path / "out/extracted/pkg/DataArchivePackage/DataArchivePackage/RAW_Data/SEFCRI/sample.csv"
    assert extracted.read_text() == "id,value\n1,2\n"
    assert all(len(item["sha256"]) == 64 for item in result["extracted_files"])
    assert result["extracted_bytes"] > 0


def test_inventory_does_not_extract_symlinks(tmp_path):
    archive_path = tmp_path / "test.tar.gz"
    with tarfile.open(archive_path, "w:gz") as tar:
        info = tarfile.TarInfo("pkg/RAW_Data/SEFCRI/link.csv")
        info.type = tarfile.SYMTYPE
        info.linkname = "../../outside.csv"
        tar.addfile(info)
    result = inventory_and_extract(archive_path, tmp_path / "out")
    assert result["extracted_file_count"] == 0
    assert result["unsafe_members_skipped"] == ["pkg/RAW_Data/SEFCRI/link.csv"]



def test_run_writes_failure_manifest_and_reraises_download_error(tmp_path, monkeypatch):
    import scripts.audit_sefcri_2016_process_archive as audit

    def fail_download(url, destination):
        raise RuntimeError("simulated NOAA HTTP 502 proxy failure")

    monkeypatch.setattr(audit, "download_archive", fail_download)
    with pytest.raises(RuntimeError, match="HTTP 502"):
        run(tmp_path / "failed-run", "https://example.invalid/archive")

    manifest_path = tmp_path / "failed-run/raw_archive_acquisition_failure.json"
    assert manifest_path.exists()
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    assert manifest["status"] == "download_failed"
    assert manifest["source_url"] == "https://example.invalid/archive"
    assert manifest["failure"]["exception_type"] == "RuntimeError"
    assert "HTTP 502" in manifest["failure"]["message"]
    assert manifest["archive_downloaded"] is False
    assert manifest["scientific_results_available"] is False
    assert manifest["guardrails"]["production_eligible"] is False
    assert not (tmp_path / "failed-run/raw_archive_inventory.json").exists()


def test_download_rejects_html_and_preserves_bounded_response_diagnostics(tmp_path):
    class FakeResponse:
        status_code = 200
        url = "https://www.ncei.noaa.gov/archive/accession/0169400/"
        headers = {"Content-Type": "text/html; charset=utf-8", "Content-Length": "48"}

        def raise_for_status(self):
            return None

        def iter_content(self, chunk_size):
            yield b'<html><head><title>OAS: Download accessions</title></head><body><a href="/archive/accession/0169400/">directory view</a></body></html>'

        def close(self):
            return None

    class FakeSession:
        def get(self, url, stream, timeout):
            return FakeResponse()

    from scripts.audit_sefcri_2016_process_archive import ArchiveResponseError

    with pytest.raises(ArchiveResponseError, match="not a readable tar archive") as caught:
        download_archive("https://example.invalid/archive", tmp_path / "response.tar.gz",
                         session=FakeSession())

    details = caught.value.diagnostics
    assert details["http_status"] == 200
    assert details["response_url"].endswith("/0169400/")
    assert details["content_type"].startswith("text/html")
    assert details["downloaded_bytes"] > 0
    assert "OAS: Download accessions" in details["body_preview"]
    assert details["page_title"] == "OAS: Download accessions"
    assert details["html_links"] == [{
        "href": "/archive/accession/0169400/",
        "text": "directory view",
        "resolved_url": "https://www.ncei.noaa.gov/archive/accession/0169400/",
    }]
    assert len(details["body_preview"]) <= 500
    assert not (tmp_path / "response.tar.gz").exists()


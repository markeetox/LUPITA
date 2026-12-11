import io
import tarfile
from pathlib import Path

import pytest

from scripts.audit_sefcri_2014_raw_archive import (
    classify_member, inventory_and_extract, safe_relative_path,
)


def _add_file(tar, name, content):
    data = content.encode("utf-8")
    info = tarfile.TarInfo(name)
    info.size = len(data)
    tar.addfile(info, io.BytesIO(data))


def test_classify_member_selects_sefcri_raw_and_fish_dictionary_sources():
    assert classify_member("DataArchivePackage/DataArchivePackage/RAW_Data/SEFCRI/sample.csv") == "sefcri_raw_data"
    assert classify_member("data/0-data/SEFCRI_Fish_Samples.xlsx") == "original_sefcri_or_fish_source"
    assert classify_member("Data_Documentation/RawDataDictionary_Fish-Sample.csv") == "data_documentation"
    assert classify_member("DataArchivePackage/DataArchivePackage/RAW_Data/DRTO/sample.csv") is None
    assert classify_member("DataArchivePackage/DataArchivePackage/AnalysisReadyDatasets/sefcri2014_dat2.csv") is None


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
        _add_file(tar, "pkg/DataArchivePackage/DataArchivePackage/AnalysisReadyDatasets/sefcri2014_dat2.csv", "not extracted\n")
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

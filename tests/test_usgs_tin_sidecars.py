import io
import zipfile

import scripts.extract_usgs_frt_tin_sidecars as sidecars


class FakeRemote(io.BytesIO):
    def __init__(self, payload):
        super().__init__(payload)
        self.length = len(payload)


def make_archive(*, include_all=True, oversized=False):
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for block in range(1, 6):
            archive.writestr(
                f"Block0{block}_ProcessedTIN/metadata.xml",
                f"<metadata block='{block}'/>",
            )
            archive.writestr(
                f"Block0{block}_ProcessedTIN/prj.adf",
                "PROJCS[\"NAD83 / UTM zone 17N\"]",
            )
        if oversized:
            archive.writestr(
                "Block01_ProcessedTIN/metadata.xml",
                "x" * (sidecars.MAX_MEMBER_BYTES + 1),
            )
        archive.writestr("Block01_ProcessedTIN/tnz.adf", b"large elevation payload")
    return buffer.getvalue()


def patch_remote(monkeypatch, payload):
    monkeypatch.setattr(
        sidecars,
        "HttpRangeFile",
        lambda url, budget: FakeRemote(payload),
    )


def test_extracts_only_expected_small_metadata_and_projection_sidecars(monkeypatch):
    patch_remote(monkeypatch, make_archive())
    result = sidecars.extract_sidecars()

    assert result["status"] == "complete"
    assert len(result["sidecars"]) == 10
    assert result["large_elevation_members_downloaded"] is False
    assert all(item["crc_verified_by_zipfile"] for item in result["sidecars"])
    assert all(
        item["name"].endswith(("metadata.xml", "prj.adf"))
        for item in result["sidecars"]
    )


def test_fails_closed_when_expected_sidecars_are_missing(monkeypatch):
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as archive:
        archive.writestr("Block01_ProcessedTIN/metadata.xml", "<metadata/>")
    patch_remote(monkeypatch, buffer.getvalue())

    result = sidecars.extract_sidecars()

    assert result["status"] == "failed"
    assert "expected 10" in result["error"]


def test_refuses_oversized_sidecar(monkeypatch):
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for block in range(1, 6):
            metadata = "x" * (sidecars.MAX_MEMBER_BYTES + 1) if block == 1 else "<m/>"
            archive.writestr(f"Block0{block}_ProcessedTIN/metadata.xml", metadata)
            archive.writestr(f"Block0{block}_ProcessedTIN/prj.adf", "projection")
    patch_remote(monkeypatch, buffer.getvalue())

    result = sidecars.extract_sidecars()

    assert result["status"] == "failed"
    assert "refusing oversized sidecar" in result["error"]

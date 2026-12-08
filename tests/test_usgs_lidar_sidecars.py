import io
import zipfile64.zipfile as zipfile
from zipfile64 import ZIP_DEFLATE64

import scripts.extract_usgs_frt_lidar_sidecars as sidecars


class FakeRemote(io.BytesIO):
    def __init__(self, payload):
        super().__init__(payload)
        self.length = len(payload)


def make_archive(omit=None, oversized=None):
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", compression=ZIP_DEFLATE64) as archive:
        for name in sorted(sidecars.ALLOWED_MEMBERS):
            if name == omit:
                continue
            payload = "x" * (sidecars.MAX_MEMBER_BYTES + 1) if name == oversized else "sidecar metadata"
            archive.writestr(name, payload)
        archive.writestr(
            "2016_GM_NAD83_NSRS2011_clipped_to_2016_2019_intersect.tif",
            b"large GeoTIFF payload must not be read",
        )
        archive.writestr(
            "2016_GM_NAD83_NSRS2011_clipped_to_2016_2019_intersect.tif.ovr",
            b"large overview payload must not be read",
        )
    return buffer.getvalue()


def patch_remote(monkeypatch, payload):
    monkeypatch.setattr(
        sidecars,
        "HttpRangeFile",
        lambda url, budget: FakeRemote(payload),
    )


def test_extracts_only_six_expected_lidar_sidecars(monkeypatch):
    patch_remote(monkeypatch, make_archive())
    result = sidecars.extract_sidecars()

    assert result["status"] == "complete"
    assert len(result["sidecars"]) == 6
    assert result["large_geotiff_and_overview_members_downloaded"] is False
    assert all(item["crc_verified_by_zipfile"] for item in result["sidecars"])
    assert {item["name"] for item in result["sidecars"]} == sidecars.ALLOWED_MEMBERS


def test_fails_closed_when_lidar_sidecar_is_missing(monkeypatch):
    patch_remote(monkeypatch, make_archive(omit=sorted(sidecars.ALLOWED_MEMBERS)[0]))
    result = sidecars.extract_sidecars()

    assert result["status"] == "failed"
    assert "sidecars missing" in result["error"]


def test_refuses_oversized_lidar_sidecar(monkeypatch):
    name = sorted(sidecars.ALLOWED_MEMBERS)[0]
    patch_remote(monkeypatch, make_archive(oversized=name))
    result = sidecars.extract_sidecars()

    assert result["status"] == "failed"
    assert "refusing oversized sidecar" in result["error"]

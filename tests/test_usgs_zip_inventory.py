import io
import zipfile

import pytest

import scripts.inventory_usgs_frt_zip_members as inventory


class FakeResponse:
    def __init__(self, payload=b"", status=200, headers=None):
        self.payload = payload
        self.status = status
        self.headers = headers or {}

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False

    def read(self, size=-1):
        return self.payload if size < 0 else self.payload[:size]


def make_zip_bytes():
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("tile_24N_080W.tif", b"raster-payload-that-must-not-be-read" * 20)
        archive.writestr("metadata/readme.txt", "metadata only")
    return buffer.getvalue()


def fake_range_server(monkeypatch, payload, *, bad_content_range=False):
    calls = []

    def urlopen(request, timeout=0):
        method = request.get_method()
        if method == "HEAD":
            return FakeResponse(
                status=200,
                headers={"Content-Length": str(len(payload)), "Accept-Ranges": "bytes"},
            )
        value = request.get_header("Range")
        start, end = map(int, value.removeprefix("bytes=").split("-"))
        calls.append((start, end))
        headers = {
            "Content-Range": "bytes 0-0/1" if bad_content_range
            else f"bytes {start}-{end}/{len(payload)}"
        }
        return FakeResponse(payload[start:end + 1], status=206, headers=headers)

    monkeypatch.setattr(inventory.urllib.request, "urlopen", urlopen)
    return calls


def test_inventory_reads_zip_directory_without_member_payloads(monkeypatch):
    payload = make_zip_bytes()
    calls = fake_range_server(monkeypatch, payload)
    result = inventory.inventory_archive("test", "https://example.test/archive.zip", 1024 * 1024)

    assert result["status"] == "complete"
    assert result["archive_size_bytes"] == len(payload)
    assert result["zip_member_count"] == 2
    assert [item["name"] for item in result["members"]] == [
        "tile_24N_080W.tif",
        "metadata/readme.txt",
    ]
    assert result["range_bytes_downloaded"] < len(payload)
    assert calls
    # Central-directory reads are at the end of the ZIP, not at member payload offsets.
    assert all(start > 0 for start, _ in calls)


def test_inventory_fails_closed_on_wrong_content_range(monkeypatch):
    payload = make_zip_bytes()
    fake_range_server(monkeypatch, payload, bad_content_range=True)
    result = inventory.inventory_archive("test", "https://example.test/archive.zip", 1024 * 1024)

    assert result["status"] == "failed"
    assert "unexpected Content-Range" in result["error"]


def test_range_reader_enforces_cumulative_budget(monkeypatch):
    payload = make_zip_bytes()
    fake_range_server(monkeypatch, payload)
    remote = inventory.HttpRangeFile(
        "https://example.test/archive.zip",
        inventory.RequestBudget(max_total_bytes=8),
    )

    with pytest.raises(inventory.RangeRequestError, match="cumulative"):
        remote.read(9)


def test_range_reader_rejects_oversized_single_range(monkeypatch):
    payload = make_zip_bytes()
    fake_range_server(monkeypatch, payload)
    remote = inventory.HttpRangeFile(
        "https://example.test/archive.zip",
        inventory.RequestBudget(max_total_bytes=128 * 1024 * 1024),
    )
    # Simulate a large archive so read() does not clamp the requested range
    # to the small fixture ZIP's remaining length.
    remote.length = 100 * 1024 * 1024

    with pytest.raises(inventory.RangeRequestError, match="oversized"):
        remote.read(65 * 1024 * 1024)

def test_inventory_preserves_http_range_io_error_instead_of_masking_as_bad_zip(monkeypatch):
    payload = make_zip_bytes()

    def urlopen(request, timeout=0):
        if request.get_method() == "HEAD":
            return FakeResponse(
                status=200,
                headers={"Content-Length": str(len(payload)), "Accept-Ranges": "bytes"},
            )
        raise OSError("upstream closed the range connection")

    monkeypatch.setattr(inventory.urllib.request, "urlopen", urlopen)
    result = inventory.inventory_archive("test", "https://example.test/archive.zip", 1024 * 1024)

    assert result["status"] == "failed"
    assert "RangeRequestError" in result["error"]
    assert "upstream closed the range connection" in result["error"]

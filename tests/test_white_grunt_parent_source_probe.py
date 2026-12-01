import urllib.error
from scripts.probe_white_grunt_parent_sources import ARCHIVE_2016_TAR_URL, SAMPLE_BYTES, probe_request, run_probes

class FakeResponse:
    def __init__(self, body=b"", status=206, headers=None, url=None):
        self.body, self.status, self.headers, self.url = body, status, headers or {}, url
    def __enter__(self): return self
    def __exit__(self, *_args): return False
    def getcode(self): return self.status
    def geturl(self): return self.url or "https://redirected.example/file"
    def read(self, size=-1): return self.body[:size]

def test_probe_request_uses_head_and_bounded_range_get():
    calls = []
    body = b"x" * (SAMPLE_BYTES + 100)
    def opener(request, timeout):
        calls.append((request.get_method(), request.headers, timeout))
        if request.get_method() == "HEAD":
            return FakeResponse(status=200, headers={"Content-Length": "17000000"})
        return FakeResponse(body, status=206, headers={
            "Content-Type": "text/csv", "Content-Range": "bytes 0-1023/17000000",
            "Accept-Ranges": "bytes"})
    head = probe_request("https://example.noaa.gov/file.csv", "HEAD", opener=opener)
    ranged = probe_request("https://example.noaa.gov/file.csv", "GET", opener=opener)
    assert head["http_status"] == 200 and head["bytes_sampled"] == 0
    assert ranged["http_status"] == 206 and ranged["bytes_sampled"] == SAMPLE_BYTES
    assert ranged["headers"]["content_range"] == "bytes 0-1023/17000000"
    assert calls[0][0] == "HEAD" and calls[1][0] == "GET"
    assert calls[1][1]["Range"] == "bytes=0-1023"

def test_probe_request_records_http_error_without_raising():
    def opener(request, timeout):
        raise urllib.error.HTTPError(request.full_url, 503, "Unavailable", {}, None)
    result = probe_request("https://example.noaa.gov/file.csv", "HEAD", opener=opener)
    assert result["http_status"] == 503
    assert result["result"] == "http_response"

def test_run_probes_checks_three_csvs_and_2016_tar():
    seen = []
    def fake_probe(url, method):
        seen.append((url, method))
        return {"url": url, "method": method, "result": "fixture"}
    report = run_probes(sources={
        2014: ("https://example.noaa.gov/2014.csv", "2014.csv"),
        2016: ("https://example.noaa.gov/2016.csv", "2016.csv"),
        2021: ("https://example.noaa.gov/2021.csv", "2021.csv"),
    }, probe_fn=fake_probe)
    assert len(report["csv_sources"]) == 3
    assert report["alternate_archive"]["url"] == ARCHIVE_2016_TAR_URL
    assert len(seen) == 8
    assert report["alternate_archive"]["head"]["result"] == "fixture"

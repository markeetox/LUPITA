import pytest

from scripts.probe_noaa_archive_url import probe


class FakeResponse:
    def __init__(self, body, status=206, headers=None):
        self.body = body
        self.status = status
        self.headers = headers or {}

    def __enter__(self):
        return self

    def __exit__(self, *_args):
        return False

    def getcode(self):
        return self.status

    def read(self, size=-1):
        return self.body[:size]


HEADER = (
    "PRIMARY_SAMPLE_UNIT,STATION_NR,Year,Month,DAY,SPECIES_CD,NUM,REGION\n"
    "3001U,02A,2021,6,1,HAE PLUM,0,SEFCRI\n"
).encode()


def test_probe_accepts_valid_partial_content_csv():
    calls = []

    def opener(request, timeout):
        calls.append((request.headers.get("Range"), timeout))
        return FakeResponse(
            HEADER,
            headers={
                "Content-Type": "text/csv",
                "Content-Length": str(len(HEADER)),
                "Content-Range": f"bytes 0-{len(HEADER)-1}/17000000",
            },
        )

    result = probe("https://example.noaa.gov/data.csv", opener=opener)

    assert result["http_status"] == 206
    assert result["csv_header_valid"] is True
    assert result["first_data_row_valid"] is True
    assert result["result"] == "candidate_url_reachable_and_schema_compatible"
    assert calls == [("bytes=0-65535", 25)]


def test_probe_rejects_html_response():
    def opener(_request, timeout):
        return FakeResponse(
            b"<html><body>Archive unavailable</body></html>",
            status=200,
            headers={"Content-Type": "text/html"},
        )

    with pytest.raises(ValueError, match="HTML"):
        probe("https://example.noaa.gov/data.csv", opener=opener)


def test_probe_rejects_wrong_csv_schema():
    def opener(_request, timeout):
        return FakeResponse(
            b"date,station,species,count\n2021,1,HAE PLUM,0\n",
            headers={"Content-Type": "text/csv"},
        )

    with pytest.raises(ValueError, match="missing required columns"):
        probe("https://example.noaa.gov/data.csv", opener=opener)


def test_probe_rejects_incomplete_first_data_row():
    def opener(_request, timeout):
        return FakeResponse(
            b"PRIMARY_SAMPLE_UNIT,STATION_NR,Year,Month,DAY,SPECIES_CD,NUM,REGION\n"
            b"3001U,02A,2021\n",
            headers={"Content-Type": "text/csv"},
        )

    with pytest.raises(ValueError, match="First data row"):
        probe("https://example.noaa.gov/data.csv", opener=opener)


def test_probe_rejects_unexpected_http_status():
    def opener(_request, timeout):
        return FakeResponse(HEADER, status=404, headers={"Content-Type": "text/csv"})

    with pytest.raises(ValueError, match="HTTP status"):
        probe("https://example.noaa.gov/data.csv", opener=opener)

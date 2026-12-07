from scripts.audit_usgs_frt_lidar_metadata import parse_metadata


def test_parse_usgs_lidar_metadata_preserves_dates_extent_and_resolution():
    html = """
    <html><body>
    <p>939.4 square-kilometer study area.</p>
    <p>2016 lidar data were collected between July 21, 2016 and February 20, 2017.</p>
    <p>2019 lidar data were collected between November 20, 2018 and March 23, 2019.</p>
    <p>West_Bounding_Coordinate: -81.958437
    East_Bounding_Coordinate: -80.086515
    North_Bounding_Coordinate: 25.799164
    South_Bounding_Coordinate: 24.442791</p>
    <p>Bin Size: 1.0</p>
    <p>Horizontal Datum: NAD83</p>
    <p>Vertical Datum: NAVD88</p>
    <a href="https://example.org/lidar.zip">Lidar archive</a>
    </body></html>
    """
    result = parse_metadata(html)
    assert result["coverage_area_km2"] == 939.4
    assert result["collection_date_ranges"] == [
        ["July 21, 2016", "February 20, 2017"],
        ["November 20, 2018", "March 23, 2019"],
    ]
    assert result["bounding_box_wgs84"] == {
        "west": -81.958437,
        "east": -80.086515,
        "north": 25.799164,
        "south": 24.442791,
    }
    assert result["bin_size_m"] == 1.0
    assert result["horizontal_datum_text"] == "NAD83"
    assert result["vertical_datum_text"] == "NAVD88"
    assert "https://example.org/lidar.zip" in result["archive_links_found_in_page"]


def test_parse_missing_metadata_stays_unknown():
    result = parse_metadata("<html><body>Metadata unavailable.</body></html>")
    assert result["coverage_area_km2"] is None
    assert result["collection_date_ranges"] == []
    assert result["bounding_box_wgs84"] is None
    assert result["bin_size_m"] is None

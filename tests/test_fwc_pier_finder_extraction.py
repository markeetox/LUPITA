from scripts.extract_fwc_pier_finder_south_florida import build_county_where, normalize_county, select_south_florida_counties, to_geojson_geometry

def test_normalizes_counties():
    assert normalize_county("Miami-Dade") == "miamidade"
    assert normalize_county("St. Lucie") == "stlucie"

def test_selects_south_florida_counties_only():
    values=["Broward","Miami-Dade","Monroe","Palm Beach","Collier","Lee","Martin","St. Lucie","Duval","Orange"]
    assert select_south_florida_counties(values)==["Broward","Collier","Lee","Martin","Miami-Dade","Monroe","Palm Beach","St. Lucie"]

def test_accepts_dade_alias():
    assert select_south_florida_counties(["Dade","Duval"])==["Dade"]

def test_builds_escaped_in_clause():
    assert build_county_where(["Dade","St. Lucie's"])=="County IN ('Dade', 'St. Lucie''s')"

def test_empty_selection_fails_closed():
    try: build_county_where([])
    except ValueError: return
    raise AssertionError("Expected empty county selection to fail closed")



def test_converts_arcgis_point_to_geojson_point():
    assert to_geojson_geometry({"x": -80.09501, "y": 26.189446}) == {
        "type": "Point",
        "coordinates": [-80.09501, 26.189446],
    }


def test_rejects_missing_or_invalid_arcgis_geometry():
    for geometry in (None, {}, {"x": 0, "y": 0}, {"x": -181, "y": 25},
                     {"x": -80, "y": 91}, {"x": float("nan"), "y": 25}):
        try:
            to_geojson_geometry(geometry)
        except ValueError:
            continue
        raise AssertionError(f"Expected invalid geometry to fail: {geometry!r}")

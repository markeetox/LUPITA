from scripts.extract_fwc_pier_finder_south_florida import build_county_where, normalize_county, select_south_florida_counties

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

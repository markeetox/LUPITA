import numpy as np

from pipeline.bonefish_shadow import nearest_regional_context


def test_regional_context_uses_explicit_site_coordinates_and_reports_distance():
    result = nearest_regional_context(
        {"name": "Safety Valve Flats", "lat": 25.67, "lon": -80.165},
        np.array([[26.0, 27.0], [28.0, 29.0]]),
        np.array([25.66, 25.68]),
        np.array([-80.17, -80.16]),
    )
    assert result["status"] == "regional_context"
    assert result["distance_to_site_km"] is not None
    assert result["cell_center"] is not None

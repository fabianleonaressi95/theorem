import numpy as np

from src.truncated_icosahedron_curvature import (
    truncated_icosahedron_curvature_report,
)


def test_truncated_icosahedron_pentagon_hexagon_curvature():
    report = truncated_icosahedron_curvature_report()
    assert report["vertices"] == 60
    assert report["edges"] == 90
    assert report["faces"] == 32
    assert report["pentagons"] == 12
    assert report["hexagons"] == 20
    assert report["vertex_valence_histogram"] == {"3": 60}
    assert report["corner_angle_degrees_histogram"] == {
        "108.0": 60,
        "120.0": 120,
    }
    assert report["max_local_defect_abs_error"] < 1e-8
    assert np.isclose(report["angle_defect_degrees_min_max"][0], 12.0, atol=1e-8)
    assert np.isclose(report["angle_defect_degrees_min_max"][1], 12.0, atol=1e-8)
    assert np.isclose(report["total_defect_degrees"], 720.0, atol=1e-8)
    assert report["euler_characteristic"] == 2
    assert report["gauss_bonnet_abs_error"] < 1e-8
    assert report["product_of_all_vertex_so2_holonomies_fro_error_from_identity"] < 1e-8

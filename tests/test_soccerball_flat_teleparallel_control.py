import numpy as np

from src.soccerball_flat_teleparallel_control import (
    soccerball_flat_ambient_dual_control_report,
)


def test_pure_gauge_dual_connection_is_flat_and_centroid_burgers_closes():
    report = soccerball_flat_ambient_dual_control_report()
    assert report["source_vertices"] == 60
    assert report["source_edges"] == 90
    assert report["source_faces"] == 32
    assert len(report["dual_links"]) == 90
    assert len(report["dual_vertex_loops"]) == 60
    assert report["flat_connection_is_pure_gauge"] is True
    assert report["centroid_coframe_burgers_is_zero_control"] is True
    assert report["teleparallel_torsion_recovered"] is False
    assert report["max_link_orthogonality_error"] < 1e-10
    assert abs(report["min_link_determinant"] - 1.0) < 1e-10
    assert abs(report["max_link_determinant"] - 1.0) < 1e-10
    assert report["max_dual_loop_holonomy_frobenius_error"] < 1e-10
    assert report["max_centroid_coframe_burgers_norm"] < 1e-10
    for loop in report["dual_vertex_loops"]:
        assert np.linalg.norm(
            loop["centroid_coframe_burgers_vector_in_base_frame"]
        ) < 1e-10

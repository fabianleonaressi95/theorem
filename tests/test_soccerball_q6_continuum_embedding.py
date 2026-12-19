import numpy as np

from src.soccerball_q6_continuum_embedding import (
    soccerball_to_q6_continuum_embedding_report,
)


def test_soccerball_has_explicit_similarity_embedding_in_six_cube():
    report = soccerball_to_q6_continuum_embedding_report()
    assert report["source_vertex_count"] == 60
    assert report["source_edge_count"] == 90
    assert report["source_face_count"] == 32
    assert report["target_coordinate_dimension"] == 6
    assert report["all_coordinates_in_unit_interval"] is True
    assert report["map_rank"] == 3
    assert report["is_embedding"] is True
    assert report["is_immersion"] is True
    assert report["preserves_12_degree_intrinsic_defect"] is True
    assert report["is_embedding_into_finite_q6_graph"] is False
    assert report["is_cellular_embedding_into_q6_2_skeleton"] is False
    assert report["connection_pullback_to_q6_so3_defined"] is False
    lo, hi = report["edge_length_ratio_min_max"]
    assert np.isclose(lo, hi, rtol=1e-10, atol=1e-12)
    assert report["max_face_corner_angle_error_radians"] < 1e-7
    assert np.all(np.asarray(report["mapped_vertices"]) >= 0)
    assert np.all(np.asarray(report["mapped_vertices"]) <= 1)

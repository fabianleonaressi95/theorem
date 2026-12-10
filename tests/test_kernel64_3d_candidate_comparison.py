"""Regression tests for the F2 periodic/open 4x4x4 candidate comparison."""
from scripts.audit_kernel64_3d_candidate_comparison import (
    bits_to_torus,
    certify,
    q6_edges,
    q6_vertices,
    torus_edges,
    torus_vertices,
    torus_to_bits,
)


def test_gray_code_map_is_a_bijection_on_64_vertices():
    vertices = q6_vertices()
    images = {bits_to_torus(v) for v in vertices}
    assert len(images) == 64
    assert all(torus_to_bits(bits_to_torus(v)) == v for v in vertices)


def test_periodic_three_torus_one_skeleton_matches_q6():
    report = certify()
    assert report["periodic_1_skeleton_isomorphic_to_q6"] is True
    assert report["q6"]["vertices"] == 64
    assert report["q6"]["edges"] == 192
    assert report["periodic_4x4x4"]["vertices"] == 64
    assert report["periodic_4x4x4"]["edges"] == 192
    assert len(q6_edges()) == len(torus_edges(periodic=True)) == 192
    assert len(torus_vertices()) == 64


def test_graph_isomorphism_does_not_lift_to_natural_cubical_cells():
    report = certify()
    assert report["q6"]["square_2_faces"] == 240
    assert report["periodic_4x4x4"]["square_2_cells"] == 192
    assert report["q6"]["three_cubes"] == 160
    assert report["periodic_4x4x4"]["three_cells"] == 64
    assert report["natural_square_cell_counts_match"] is False
    assert report["natural_three_cell_counts_match"] is False


def test_open_boundary_condition_changes_the_graph():
    report = certify()
    assert report["open_4x4x4"]["vertices"] == 64
    assert report["open_4x4x4"]["edges"] == 144
    assert report["open_4x4x4"]["degree_set"] == [3, 4, 5, 6]

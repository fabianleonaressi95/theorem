import numpy as np
from audits.q6_delta_complex_orientation import audit, oriented_boundary, vertices


def test_q6_delta_complex_counts():
    r = audit()
    assert r["counts"] == {
        "vertices": 64,
        "cubical_edges": 192,
        "square_diagonals": 240,
        "total_edges_after_subdivision": 432,
        "squares_before_subdivision": 240,
        "triangles_after_subdivision": 480,
    }


def test_oriented_triangle_boundary_squared_zero():
    r = audit()
    assert r["checks"]["D1D2_is_zero"]
    assert r["checks"]["D1D2_max_abs"] == 0


def test_shared_diagonals_cancel_with_opposite_signs():
    r = audit()
    assert r["checks"]["diagonal_cancellation_failures"] == 0
    assert r["checks"]["all_square_perimeters_recovered"]


def test_orientation_reversal_changes_sign_not_geometry():
    r = audit()
    assert r["checks"]["orientation_reversal_is_minus_sign"]
    v = vertices()
    tri = (v[0], v[1], v[3])
    rev = (v[0], v[3], v[1])
    b = oriented_boundary(tri)
    br = oriented_boundary(rev)
    assert br == {k: -c for k, c in b.items()}


def test_every_triangle_has_three_edges():
    r = audit()
    assert r["checks"]["each_triangle_has_three_edges"]

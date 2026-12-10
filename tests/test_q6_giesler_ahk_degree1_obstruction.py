from scripts.q6_giesler_ahk_degree1_obstruction import (
    audit,
    facet_coefficients,
    lattice_points,
    rank_q,
    subsets,
)


def test_exact_facet_jacobian_span_identity():
    audit()


def test_facet_coefficient_rank_is_six():
    rows = [facet_coefficients(s) for s in subsets()]
    assert len(rows) == 62
    assert rank_q(rows) == 6


def test_permutohedron_support_counts():
    points = lattice_points()
    assert len(points) == 2932
    assert sum(
        all(sum(sorted(x)[:k]) > k * (k - 1) // 2 for k in range(1, 6))
        for x in points
    ) == 560

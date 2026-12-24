import numpy as np

from src.q6_sheaf_gauge import gauge_transform_cochain, gauge_transform_sheaf
from src.q6_sheaf_higher_order_gauge import (
    gauge_transform_edge_cochain,
    gauge_transform_face_cochain,
)
from src.q6_sheaf_vision import Q6BinocularSheaf, q6_edges, q6_squares
from src.q6_degree_one_cubical_weitzenboeck import covariant_coboundaries_degree_0_1


def _orthogonal_choices():
    return (
        np.array([[1.0, 0.0], [0.0, 1.0]]),
        np.array([[0.0, 1.0], [1.0, 0.0]]),
        np.array([[-1.0, 0.0], [0.0, 1.0]]),
        np.array([[0.0, -1.0], [1.0, 0.0]]),
    )


def _curved_signed_permutation_sheaf():
    choices = _orthogonal_choices()
    links = {
        (u, v): tuple(tuple(float(z) for z in row)
                      for row in choices[(axis + u + v) % len(choices)])
        for u, v, axis in q6_edges()
    }
    return Q6BinocularSheaf(links)


def _vertex_gauges():
    choices = _orthogonal_choices()
    return {v: choices[(3 * v + v // 4) % len(choices)] for v in range(64)}


def test_d0_d1_and_curvature_obstruction_are_gauge_covariant():
    sheaf = _curved_signed_permutation_sheaf()
    gauges = _vertex_gauges()
    transformed_sheaf = gauge_transform_sheaf(sheaf, gauges)
    d0, d1 = covariant_coboundaries_degree_0_1(sheaf)
    d0p, d1p = covariant_coboundaries_degree_0_1(transformed_sheaf)

    rng = np.random.default_rng(35501)
    x = rng.integers(-3, 4, size=(64, 2)).astype(float)
    y = rng.integers(-3, 4, size=(192, 2)).astype(float)

    # C0 -> C1: edge stalks are represented in the target vertex frame.
    x_prime = gauge_transform_cochain(x, gauges)
    lhs0 = (d0p @ x_prime.reshape(-1)).reshape(192, 2)
    rhs0 = gauge_transform_edge_cochain((d0 @ x.reshape(-1)).reshape(192, 2), gauges)
    assert np.array_equal(lhs0, rhs0)

    # C1 -> C2: square stalks are represented in the first-vertex frame.
    y_prime = gauge_transform_edge_cochain(y, gauges)
    lhs1 = (d1p @ y_prime.reshape(-1)).reshape(240, 2)
    rhs1 = gauge_transform_face_cochain((d1 @ y.reshape(-1)).reshape(240, 2), gauges)
    assert np.array_equal(lhs1, rhs1)

    # The curvature obstruction D1 D0 need not vanish, but transforms covariantly.
    obstruction = d1 @ d0 @ x.reshape(-1)
    obstruction_prime = d1p @ d0p @ x_prime.reshape(-1)
    expected = gauge_transform_face_cochain(obstruction.reshape(240, 2), gauges)
    assert np.array_equal(obstruction_prime.reshape(240, 2), expected)


def test_square_holonomy_is_conjugated_and_curvature_energy_is_invariant():
    sheaf = _curved_signed_permutation_sheaf()
    gauges = _vertex_gauges()
    transformed = gauge_transform_sheaf(sheaf, gauges)

    for face in q6_squares():
        base = face[0]
        H = np.asarray(sheaf.square_holonomy(face))
        Hp = np.asarray(transformed.square_holonomy(face))
        G = gauges[base]
        assert np.array_equal(Hp, G @ H @ G.T)

    assert sheaf.curvature_energy() == transformed.curvature_energy()

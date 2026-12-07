import numpy as np
import pytest

from src.q6_normal_bundle_teleparallel import (
    ETA, discrete_normal_connection, triangle_curl, cycle_pairing,
    discrete_teleparallel_triangle_torsion,
)


def null_frame(n):
    l = np.tile(np.array([1., 1., 0., 0.]), (n, 1))
    m = np.tile(np.array([0.5, -0.5, 0., 0.]), (n, 1))
    return l, m


def test_discrete_normal_connection_has_exact_boost_gauge_law():
    edges = [(0, 1), (1, 2), (2, 0)]
    l, n = null_frame(3)
    A0 = discrete_normal_connection(l, n, edges)
    eta = np.array([0.2, -0.3, 0.7])
    lp = np.exp(eta)[:, None] * l
    np_ = np.exp(-eta)[:, None] * n
    A1 = discrete_normal_connection(lp, np_, edges)
    expected = np.array([eta[1]-eta[0], eta[2]-eta[1], eta[0]-eta[2]])
    assert np.allclose(A1 - A0, expected)
    assert np.allclose(triangle_curl(A1, edges, [(0, 1, 2)]), [0.])


def test_cycle_pairing_is_boost_gauge_invariant():
    edges = [(0, 1), (1, 2), (2, 0)]
    l, n = null_frame(3)
    eta = np.array([0.2, -0.3, 0.7])
    A = discrete_normal_connection(np.exp(eta)[:, None] * l,
                                   np.exp(-eta)[:, None] * n, edges)
    cycle = np.ones(3)
    assert np.isclose(cycle_pairing(A, edges, cycle), 0.)


def test_noncycle_pairing_rejected():
    with pytest.raises(ValueError, match="divergence-free"):
        cycle_pairing(np.zeros(2), [(0, 1), (1, 2)], np.ones(2))


def test_flat_weizenbock_connection_can_have_nonzero_discrete_torsion():
    edges = [(0, 1), (1, 2), (2, 0)]
    triangles = [(0, 1, 2)]
    coframes = np.array([
        [1., 0., 0., 0.],
        [0., 1., 0., 0.],
        [0., 0., 1., 0.],
    ])
    result = discrete_teleparallel_triangle_torsion(edges, triangles, coframes)
    assert result["flat_connection"]
    assert np.isclose(result["max_flatness_residual"], 0.)
    assert np.linalg.norm(result["triangle_torsion_closure_defect"][0]) > 0.


def test_lorentz_transport_must_preserve_minkowski_metric():
    edges = [(0, 1)]
    bad = np.eye(4)[None, :, :]
    bad[0, 0, 0] = 2.
    with pytest.raises(ValueError, match="not Lorentz"):
        discrete_normal_connection(*null_frame(2), edges, bad)

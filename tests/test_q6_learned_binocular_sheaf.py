import numpy as np
import pytest

from src.q6_learned_binocular_sheaf import (
    fit_edge_restrictions,
    forman_block_norms,
    heldout_node_residual_profile,
    learned_sheaf_laplacian,
)
from src.q6_sheaf_vision import q6_edges


def _explicit_coboundary(params):
    """Build delta_F as a dense (2*E, 128) matrix: each oriented edge
    contributes the 2x2 diagonal block [A_e | -B_e] on its endpoint
    stalks, so delta_e x = A_e x_u - B_e x_v."""
    edges = q6_edges()
    delta = np.zeros((2 * len(edges), 128))
    for e, (u, v, _d) in enumerate(edges):
        rows = slice(2 * e, 2 * e + 2)
        cols_u = slice(2 * u, 2 * u + 2)
        cols_v = slice(2 * v, 2 * v + 2)
        delta[rows, cols_u] = np.diag(params.left_scales[e])
        delta[rows, cols_v] = -np.diag(params.right_scales[e])
    return delta


def test_learned_restrictions_are_positive_and_laplacian_psd():
    rng = np.random.default_rng(42)
    x = rng.normal(size=(80, 128))
    params = fit_edge_restrictions(x, np.arange(60))
    assert params.left_scales.shape == (192, 2)
    assert params.right_scales.shape == (192, 2)
    assert np.all(params.left_scales > 0)
    assert np.all(params.right_scales > 0)
    lap = learned_sheaf_laplacian(params)
    assert np.allclose(lap, lap.T, atol=1e-12)
    assert np.linalg.eigvalsh(lap).min() > -1e-9
    assert np.max(forman_block_norms(lap)) > 1e-8


def test_laplacian_equals_explicit_delta_transpose_delta():
    rng = np.random.default_rng(11)
    x = rng.normal(size=(40, 128))
    params = fit_edge_restrictions(x, np.arange(30))
    lap = learned_sheaf_laplacian(params)
    delta = _explicit_coboundary(params)
    assert delta.shape == (384, 128)
    assert np.allclose(lap, delta.T @ delta, atol=1e-12)
    # kernel(delta) = sheaf-consistent sections; rank(delta) must equal
    # rank(L) since L = delta^T delta
    rank_l = np.linalg.matrix_rank(lap, tol=1e-8)
    rank_d = np.linalg.matrix_rank(delta, tol=1e-8)
    assert rank_l == rank_d


def test_fit_uses_only_explicit_training_rows():
    rng = np.random.default_rng(7)
    x = rng.normal(size=(30, 128))
    train = np.arange(20)
    first = fit_edge_restrictions(x, train)
    x[20:] = rng.normal(loc=1000.0, size=(10, 128))
    second = fit_edge_restrictions(x, train)
    assert np.allclose(first.left_scales, second.left_scales)
    assert np.allclose(first.right_scales, second.right_scales)


def test_heldout_residual_profile_is_finite_and_nonnegative():
    rng = np.random.default_rng(9)
    x = rng.normal(size=(12, 128))
    params = fit_edge_restrictions(x, np.arange(8))
    profile = heldout_node_residual_profile(x[8:], params)
    assert profile.shape == (64,)
    assert np.all(np.isfinite(profile))
    assert np.all(profile >= 0)


def test_rejects_empty_or_invalid_training_indices():
    with pytest.raises(ValueError):
        fit_edge_restrictions(np.zeros((4, 128)), np.array([], dtype=int))

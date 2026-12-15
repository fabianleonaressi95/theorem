import numpy as np
import pytest

from src.q6_learned_binocular_sheaf import (
    fit_edge_restrictions,
    forman_block_norms,
    heldout_node_residual_profile,
    learned_sheaf_laplacian,
)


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

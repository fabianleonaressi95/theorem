import numpy as np
from src.q6_learned_binocular_sheaf import (
    fit_direction_shared_restrictions,
    learned_sheaf_laplacian,
)
from src.q6_sheaf_vision import q6_edges


def test_direction_shared_model_has_only_six_shared_pairs():
    rng = np.random.default_rng(20261216)
    x = rng.normal(size=(90, 128))
    params = fit_direction_shared_restrictions(x, np.arange(60))
    edges = q6_edges()
    for direction in range(6):
        indices = [i for i, edge in enumerate(edges) if edge[2] == direction]
        assert len(indices) == 32
        assert np.allclose(params.left_scales[indices], params.left_scales[indices[0]])
        assert np.allclose(params.right_scales[indices], params.right_scales[indices[0]])
    assert np.all(params.left_scales > 0)
    assert np.all(params.right_scales > 0)
    assert np.linalg.eigvalsh(learned_sheaf_laplacian(params)).min() > -1e-9


def test_direction_shared_fit_is_training_only():
    rng = np.random.default_rng(20261217)
    x = rng.normal(size=(40, 128))
    train = np.arange(25)
    first = fit_direction_shared_restrictions(x, train)
    x[25:] = 1e4
    second = fit_direction_shared_restrictions(x, train)
    assert np.allclose(first.left_scales, second.left_scales)
    assert np.allclose(first.right_scales, second.right_scales)

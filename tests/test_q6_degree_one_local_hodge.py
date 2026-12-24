import numpy as np
import pytest

from src.q6_degree_one_local_hodge import apply_q6_degree_one_hodge_local
from src.q6_degree_one_cubical_weitzenboeck import (
    covariant_coboundaries_degree_0_1,
    random_orthogonal_connection,
)
from src.q6_sheaf_vision import Q6BinocularSheaf


def _compare_with_dense(sheaf, seed):
    d0, d1 = covariant_coboundaries_degree_0_1(sheaf)
    laplacian = d0 @ d0.T + d1.T @ d1
    rng = np.random.default_rng(seed)
    y = rng.normal(size=(192, 2))
    expected = (laplacian @ y.reshape(-1)).reshape(192, 2)
    actual = apply_q6_degree_one_hodge_local(y, sheaf)
    assert np.allclose(actual, expected, atol=2e-11, rtol=2e-11)
    assert np.allclose(actual.reshape(-1), laplacian @ y.reshape(-1),
                       atol=2e-11, rtol=2e-11)
    # Positivity is an exact algebraic consequence of the two squared norms.
    lhs = float(np.vdot(y.reshape(-1), actual.reshape(-1)))
    rhs = float(np.linalg.norm(d0.T @ y.reshape(-1))**2
                + np.linalg.norm(d1 @ y.reshape(-1))**2)
    assert np.isclose(lhs, rhs, atol=2e-10, rtol=2e-10)
    return d0, d1, y


def test_local_degree_one_hodge_matches_dense_flat_connection():
    d0, d1, y = _compare_with_dense(Q6BinocularSheaf.flat(), 1881)
    assert np.linalg.norm(d1 @ d0) < 1e-12


def test_local_degree_one_hodge_matches_dense_curved_connection():
    sheaf = random_orthogonal_connection(seed=20261223)
    d0, d1, y = _compare_with_dense(sheaf, 1882)
    # Curvature is retained, not projected away.
    assert np.linalg.norm(d1 @ d0) > 1e-8


def test_flattened_input_preserves_shape_and_values():
    sheaf = Q6BinocularSheaf.flat()
    rng = np.random.default_rng(1883)
    y = rng.normal(size=(192, 2))
    matrix = apply_q6_degree_one_hodge_local(y, sheaf)
    flat = apply_q6_degree_one_hodge_local(y.reshape(-1), sheaf)
    assert flat.shape == (384,)
    assert np.array_equal(flat.reshape(192, 2), matrix)


def test_invalid_edge_cochains_are_rejected():
    sheaf = Q6BinocularSheaf.flat()
    with pytest.raises(ValueError):
        apply_q6_degree_one_hodge_local(np.zeros((191, 2)), sheaf)
    with pytest.raises(ValueError):
        apply_q6_degree_one_hodge_local(np.full((192, 2), np.nan), sheaf)

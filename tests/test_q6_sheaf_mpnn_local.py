import numpy as np

from src.q6_sheaf_mpnn_local import (
    apply_q6_sheaf_laplacian_local,
    assemble_q6_covariant_d0,
    q6_chebyshev_filter_local,
)
from src.q6_sheaf_vision import Q6BinocularSheaf, q6_edges


def _signed_permutation_links():
    """Integer orthogonal rank-two transports, exact in binary arithmetic."""
    swap = np.array([[0.0, 1.0], [1.0, 0.0]])
    flip = np.array([[-1.0, 0.0], [0.0, 1.0]])
    quarter = np.array([[0.0, -1.0], [1.0, 0.0]])
    choices = (np.eye(2), swap, flip, quarter)
    return {(u, v): choices[axis % len(choices)]
            for u, v, axis in q6_edges()}


def test_local_operator_equals_dense_d0_transpose_d0_exactly():
    links = _signed_permutation_links()
    d0 = assemble_q6_covariant_d0(links, rank=2)
    rng = np.random.default_rng(20261223)
    x = rng.integers(-5, 6, size=(64, 2)).astype(float)
    expected = (d0.T @ (d0 @ x.reshape(-1))).reshape(64, 2)
    actual = apply_q6_sheaf_laplacian_local(x, links)
    # Integer signed-permutation blocks make every arithmetic operation
    # exactly representable; this is an exact regression, not a tolerance test.
    assert np.array_equal(actual, expected)


def test_local_operator_matches_existing_q6_sheaf_laplacian():
    sheaf = Q6BinocularSheaf.coordinate_rotations(
        [0.13, -0.21, 0.34, -0.08, 0.17, -0.29]
    )
    rng = np.random.default_rng(341)
    x = rng.normal(size=(64, 2))
    expected = np.asarray(sheaf.laplacian(x.tolist()))
    actual = apply_q6_sheaf_laplacian_local(x, sheaf)
    assert np.allclose(actual, expected, atol=1e-12, rtol=1e-12)


def test_local_operator_supports_flattened_input_and_identity_mass():
    links = _signed_permutation_links()
    rng = np.random.default_rng(342)
    x = rng.normal(size=(64, 2))
    matrix_result = apply_q6_sheaf_laplacian_local(x, links)
    flat_result = apply_q6_sheaf_laplacian_local(x.reshape(-1), links)
    assert flat_result.shape == (128,)
    assert np.allclose(flat_result.reshape(64, 2), matrix_result,
                       atol=0.0, rtol=0.0)


def test_mass_normalization_is_symmetric_congruence():
    links = _signed_permutation_links()
    rng = np.random.default_rng(343)
    x = rng.normal(size=(64, 2))
    masses = np.linspace(1.0, 3.0, 64)
    root = np.sqrt(masses)[:, None]
    expected = apply_q6_sheaf_laplacian_local(x / root, links) / root
    actual = apply_q6_sheaf_laplacian_local(x, links, masses)
    assert np.allclose(actual, expected, atol=1e-13, rtol=1e-13)


def test_chebyshev_local_recurrence_matches_dense_polynomial():
    links = _signed_permutation_links()
    d0 = assemble_q6_covariant_d0(links, rank=2)
    L = d0.T @ d0
    # Every edge transport is orthogonal and every Q6 vertex has degree 6;
    # hence 0 <= spectrum(L) <= 12 by the block adjacency norm bound.
    lambda_max = 12.0
    A = (2.0 / lambda_max) * L - np.eye(128)
    rng = np.random.default_rng(344)
    x = rng.normal(size=128)
    theta = np.array([0.2, -0.1, 0.3, 0.05])

    z0 = x
    expected = theta[0] * z0
    z1 = A @ z0
    expected = expected + theta[1] * z1
    for k in range(2, len(theta)):
        z2 = 2.0 * A @ z1 - z0
        expected = expected + theta[k] * z2
        z0, z1 = z1, z2

    actual = q6_chebyshev_filter_local(
        x, links, theta, lambda_max=lambda_max
    )
    assert np.allclose(actual, expected, atol=1e-11, rtol=1e-11)


def test_invalid_masses_and_spectral_bound_are_rejected():
    links = _signed_permutation_links()
    x = np.zeros((64, 2))
    try:
        apply_q6_sheaf_laplacian_local(x, links, np.zeros(64))
    except ValueError:
        pass
    else:
        raise AssertionError("zero masses must be rejected")

    try:
        q6_chebyshev_filter_local(x, links, np.array([1.0]),
                                  lambda_max=0.0)
    except ValueError:
        pass
    else:
        raise AssertionError("nonpositive spectral bound must be rejected")

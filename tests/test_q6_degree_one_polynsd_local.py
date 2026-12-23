import numpy as np
import pytest

from src.q6_degree_one_local_hodge import apply_q6_degree_one_hodge_local
from src.q6_degree_one_polynsd_local import (
    Q6_DEGREE_ONE_LAMBDA_MAX_BOUND,
    certified_q6_degree_one_lambda_max,
    q6_degree_one_chebyshev_filter_local,
)
from src.q6_degree_one_cubical_weitzenboeck import (
    covariant_coboundaries_degree_0_1,
    random_orthogonal_connection,
)
from src.q6_sheaf_vision import Q6BinocularSheaf


def _dense(sheaf):
    d0, d1 = covariant_coboundaries_degree_0_1(sheaf)
    return d0 @ d0.T + d1.T @ d1


@pytest.mark.parametrize("sheaf", [
    Q6BinocularSheaf.flat(),
    random_orthogonal_connection(seed=20261223),
])
def test_local_chebyshev_matches_dense_polynomial(sheaf):
    L = _dense(sheaf)
    assert np.linalg.eigvalsh(L)[-1] <= Q6_DEGREE_ONE_LAMBDA_MAX_BOUND + 1e-9
    rng = np.random.default_rng(1885)
    y = rng.normal(size=(192, 2))
    theta = np.array([0.25, -0.1, 0.3, 0.05, -0.02])
    lam = certified_q6_degree_one_lambda_max(sheaf)
    A = (2.0 / lam) * L - np.eye(384)
    z0 = y.reshape(-1)
    expected = theta[0] * z0
    z1 = A @ z0
    expected += theta[1] * z1
    for k in range(2, len(theta)):
        z2 = 2.0 * A @ z1 - z0
        expected += theta[k] * z2
        z0, z1 = z1, z2
    actual = q6_degree_one_chebyshev_filter_local(y, sheaf, theta)
    assert np.allclose(actual.reshape(-1), expected, atol=3e-10, rtol=3e-10)


def test_certified_bound_is_32_for_flat_and_curved_connections():
    assert certified_q6_degree_one_lambda_max(Q6BinocularSheaf.flat()) == 32.0
    assert certified_q6_degree_one_lambda_max(
        random_orthogonal_connection(seed=1886)
    ) == 32.0


def test_nonorthogonal_links_cannot_use_certified_bound():
    sheaf = Q6BinocularSheaf.flat()
    # Deliberately perturb one canonical edge transport out of O(2).
    key = next(iter(sheaf.transports))
    sheaf.transports[key] = np.array([[2.0, 0.0], [0.0, 1.0]])
    with pytest.raises(ValueError, match="orthogonal"):
        certified_q6_degree_one_lambda_max(sheaf)


def test_invalid_coefficients_and_explicit_bound_are_rejected():
    sheaf = Q6BinocularSheaf.flat()
    y = np.zeros((192, 2))
    with pytest.raises(ValueError):
        q6_degree_one_chebyshev_filter_local(y, sheaf, [])
    with pytest.raises(ValueError):
        q6_degree_one_chebyshev_filter_local(
            y, sheaf, [1.0, 0.5], lambda_max=0.0
        )

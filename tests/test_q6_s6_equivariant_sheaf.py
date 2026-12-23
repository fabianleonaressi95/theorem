import numpy as np

from src.q6_s6_equivariant_sheaf import (
    audit_s6_generators,
    cellular_coboundaries,
    cell_permutation_matrices,
    standard_fiber_representation,
)


def test_q6_cell_counts_and_cubical_chain_identity():
    d0, d1 = cellular_coboundaries()
    assert d0.shape == (192, 64)
    assert d1.shape == (240, 192)
    product = d1 @ d0
    assert np.max(np.abs(product.data), initial=0.0) == 0.0


def test_standard_fiber_representation_is_orthogonal():
    for k in range(5):
        p = list(range(6))
        p[k], p[k + 1] = p[k + 1], p[k]
        rho = standard_fiber_representation(tuple(p))
        assert rho.shape == (5, 5)
        assert np.max(np.abs(rho.T @ rho - np.eye(5))) < 1e-12
        assert np.max(np.abs(rho @ rho - np.eye(5))) < 1e-12


def test_cell_actions_are_signed_permutations():
    p = (1, 0, 2, 3, 4, 5)
    p0, p1, p2 = cell_permutation_matrices(p)
    assert p0.shape == (64, 64)
    assert p1.shape == (192, 192)
    assert p2.shape == (240, 240)
    assert np.allclose(p0.toarray().sum(axis=0), 1)
    assert np.allclose(p1.toarray().sum(axis=0), 1)
    assert np.allclose(np.abs(p2.toarray()).sum(axis=0), 1)


def test_equivariance_on_generators_of_s6():
    report = audit_s6_generators()
    assert report["status"] == "NUMERIC_EQUIVARIANCE_AUDIT"
    assert report["generators_checked"] == 5
    for case in report["cases"].values():
        assert case["d0_intertwining"] < 1e-12
        assert case["d1_intertwining"] < 1e-12
        assert case["d1d0"] == 0.0
        assert case["fiber_orthogonality"] < 1e-12

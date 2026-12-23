import numpy as np
import pytest

from src.q6_cellular_sheaf import (
    Q6CellularLocalSystem, edges, squares,
)


def test_q6_two_skeleton_cell_counts_and_cochain_dimensions():
    sheaf = Q6CellularLocalSystem.trivial(rank=2)
    d0, d1 = sheaf.coboundaries()
    assert len(edges()) == 192
    assert len(squares()) == 240
    assert d0.shape == (384, 128)
    assert d1.shape == (480, 384)


def test_flat_rank_two_local_system_satisfies_d1d0_exactly():
    sheaf = Q6CellularLocalSystem.anisotropic_diagonal((2, 3, 5, 7, 11, 13))
    d0, d1 = sheaf.coboundaries()
    assert np.max(np.abs((d1 @ d0).toarray())) < 1e-12
    assert all(np.linalg.norm(h - np.eye(2)) < 1e-12
               for h in sheaf.square_holonomies())


def test_noncommuting_transports_are_rejected():
    a = np.array([[1.0, 1.0], [0.0, 1.0]])
    b = np.array([[1.0, 0.0], [1.0, 1.0]])
    with pytest.raises(ValueError, match="commuting"):
        Q6CellularLocalSystem((a, b, *(np.eye(2) for _ in range(4))))


def test_full_coordinate_permutation_equivariance_for_isotropic_transport():
    t = np.diag([2.0, 0.5])
    sheaf = Q6CellularLocalSystem(tuple(t.copy() for _ in range(6)))
    assert sheaf.equivariance_residual((2, 5, 1, 4, 0, 3)) < 1e-12


def test_directional_transport_breaks_full_s6_equivariance():
    sheaf = Q6CellularLocalSystem.anisotropic_diagonal((2, 3, 5, 7, 11, 13))
    with pytest.raises(ValueError, match="equal transports"):
        sheaf.equivariance_residual((1, 0, 2, 3, 4, 5))


def test_laplacians_are_symmetric_positive_semidefinite():
    sheaf = Q6CellularLocalSystem.trivial(rank=1)
    for laplacian in sheaf.laplacians():
        dense = laplacian.toarray()
        assert np.allclose(dense, dense.T, atol=1e-12)
        assert np.linalg.eigvalsh(dense).min() > -1e-9


def test_flat_nontrivial_coordinate_matrices_are_gauge_trivial():
    sheaf = Q6CellularLocalSystem(tuple(np.diag([2.0, 3.0]) for _ in range(6)))
    report = sheaf.summary()
    assert report["harmonic_dimensions"][0] == 2
    assert report["square_holonomy_max_fro_deviation"] < 1e-12
    assert report["gauge_trivialization_max_edge_residual"] < 1e-12

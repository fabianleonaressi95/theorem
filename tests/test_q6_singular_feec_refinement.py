import numpy as np
import pytest
from scipy.sparse.csgraph import connected_components

from scripts.audit_q6_singular_feec_refinement import (
    build_q6_two_skeleton_refinement,
    diagonal_hodge_stars,
    expected_cell_counts,
    hodge_laplacians,
)


@pytest.mark.parametrize("n", [1, 2, 4, 8])
def test_exact_refinement_cell_counts_and_euler_characteristic(n):
    complex_ = build_q6_two_skeleton_refinement(n)
    assert complex_.cell_counts == expected_cell_counts(n)
    assert complex_.euler_characteristic == 112


@pytest.mark.parametrize("n", [1, 2, 4, 8])
def test_boundary_squared_is_exactly_zero(n):
    complex_ = build_q6_two_skeleton_refinement(n)
    assert (complex_.d1 @ complex_.d0).nnz == 0


def test_base_complex_has_expected_ranks_and_betti_numbers():
    complex_ = build_q6_two_skeleton_refinement(1)
    rank_d0 = np.linalg.matrix_rank(complex_.d0.toarray().astype(float))
    rank_d1 = np.linalg.matrix_rank(complex_.d1.toarray().astype(float))
    assert rank_d0 == 63
    assert rank_d1 == 129
    assert 64 - rank_d0 == 1
    assert 192 - rank_d0 - rank_d1 == 0
    assert 240 - rank_d1 == 111


def test_refined_one_skeleton_is_connected():
    for n in (1, 2, 4):
        complex_ = build_q6_two_skeleton_refinement(n)
        adjacency = (complex_.d0.T @ complex_.d0).tocsr()
        adjacency.setdiag(0)
        adjacency.eliminate_zeros()
        count, _ = connected_components(adjacency, directed=False)
        assert count == 1


def test_positive_diagonal_reference_stars_give_weighted_self_adjoint_laplacians():
    complex_ = build_q6_two_skeleton_refinement(1)
    m0, m1, m2 = diagonal_hodge_stars(complex_)
    lap0, lap1, lap2 = hodge_laplacians(complex_, (m0, m1, m2))
    assert np.all(m0.diagonal() > 0)
    assert np.all(m1.diagonal() > 0)
    assert np.all(m2.diagonal() > 0)
    assert np.max(np.abs((m1 @ lap1 - lap1.T @ m1).toarray())) < 1e-12
    rng = np.random.default_rng(20261130)
    for lap, mass in ((lap0, m0), (lap1, m1), (lap2, m2)):
        x = rng.normal(size=lap.shape[0])
        energy = float(x @ (mass @ (lap @ x)))
        assert energy >= -1e-10


def test_invalid_refinement_and_nonpositive_hodge_weights_rejected():
    with pytest.raises(ValueError):
        build_q6_two_skeleton_refinement(0)
    complex_ = build_q6_two_skeleton_refinement(1)
    bad = np.ones(complex_.cell_counts[1])
    bad[0] = 0.0
    with pytest.raises(ValueError):
        diagonal_hodge_stars(complex_, weights1=bad)

import numpy as np
from scipy.sparse import csr_matrix

from src.q6_weitzenboeck_residual_contract import assess_weitzenboeck_split


PROVENANCE = {
    "connection_independent": True,
    "rough_independent": True,
    "curvature_independent": True,
    "assembled_before_residual": True,
    "no_residual_fit": True,
}


def _rotation(theta):
    c, s = np.cos(theta), np.sin(theta)
    return np.array([[c, -s], [s, c]])


def test_residual_is_computed_and_locality_and_gauge_covariance_are_checked():
    B = np.diag([2.0, 2.0, 3.0, 3.0])
    R = np.diag([0.2, 0.2, 0.4, 0.4])
    E = np.array([
        [0.1, 0.0, 0.03, 0.0],
        [0.0, 0.1, 0.0, 0.03],
        [0.03, 0.0, -0.1, 0.0],
        [0.0, 0.03, 0.0, -0.1],
    ])
    L = B + R + E
    G = np.zeros((4, 4))
    G[:2, :2] = _rotation(0.31)
    G[2:, 2:] = _rotation(-0.27)
    result = assess_weitzenboeck_split(
        L, B, R, provenance=PROVENANCE,
        cell_adjacency=csr_matrix([[0, 1], [1, 0]]),
        block_size=2, locality_radius=1,
        gauge_transform=G,
        gauge_transformed_operators=(G @ L @ G.T, G @ B @ G.T, G @ R @ G.T),
    )
    assert result["provenance_pass"]
    assert result["residual_symmetric"]
    assert result["locality"]["pass"]
    assert result["gauge_covariance"]["pass"]
    assert np.isclose(result["residual_frobenius"], np.linalg.norm(E))
    assert result["positivity_required"] is False


def test_residual_contract_rejects_nonlocal_support_and_missing_provenance():
    L = np.diag([2.0, 2.0, 2.0])
    B = np.zeros((3, 3))
    R = np.zeros((3, 3))
    L[0, 2] = L[2, 0] = 0.25
    provenance = dict(PROVENANCE)
    provenance["no_residual_fit"] = False
    result = assess_weitzenboeck_split(
        L, B, R, provenance=provenance,
        cell_adjacency=csr_matrix((3, 3)), block_size=1, locality_radius=1,
    )
    assert not result["provenance_pass"]
    assert not result["locality"]["pass"]
    assert result["locality"]["violating_block_pairs"]

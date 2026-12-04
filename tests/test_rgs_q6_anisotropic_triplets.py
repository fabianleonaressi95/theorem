import numpy as np
from scipy.linalg import eigh
from scripts.audit_rgs_q6_anisotropic_triplets import anisotropy_summary, _invsqrt_spd


def test_anisotropic_triplet_is_not_collapsed_to_a_scalar():
    result = anisotropy_summary(np.diag([0.5, 0.6, 0.7]))
    assert np.allclose(result["eigenvalues_ascending"], [0.5, 0.6, 0.7])
    assert np.isclose(result["mean_eigenvalue"], 0.6)
    assert np.isclose(result["tr_D2"], 0.02)
    assert np.isclose(result["det_D"], 0.0, atol=1e-14)
    assert result["relative_anisotropy"] > 0.0


def test_metric_whitening_preserves_generalized_eigenvalues():
    G = np.array([[2.0, 0.2, 0.0], [0.2, 1.5, 0.1], [0.0, 0.1, 1.0]])
    H = np.array([[1.0, 0.1, 0.0], [0.1, 2.0, 0.2], [0.0, 0.2, 3.0]])
    W = _invsqrt_spd(G)
    assert np.allclose(W @ G @ W, np.eye(3), atol=1e-12)
    assert np.allclose(np.linalg.eigvalsh(W @ H @ W), eigh(H, G)[0], atol=1e-12)


def test_metric_principal_angles_and_action_leakage_respect_triplet_split():
    from scripts.audit_rgs_q6_anisotropic_triplets import (
        metric_principal_angles, metric_action_restriction
    )
    M = np.eye(6)
    A = np.eye(6)[:, :3]
    B = np.eye(6)[:, 3:]
    assert np.allclose(metric_principal_angles(A, A, M), 0.0, atol=1e-7)
    assert np.allclose(metric_principal_angles(A, B, M), 90.0, atol=1e-7)

    # A rotation mixing one A direction with one B direction preserves A+B,
    # but does not preserve either three-dimensional sector separately.
    theta = 0.37
    T = np.eye(6)
    T[0, 0] = np.cos(theta)
    T[3, 3] = np.cos(theta)
    T[0, 3] = -np.sin(theta)
    T[3, 0] = np.sin(theta)
    joint = metric_action_restriction(np.column_stack((A, B)), T, M)
    only_a = metric_action_restriction(A, T, M)
    only_b = metric_action_restriction(B, T, M)
    assert joint["relative_M1_leakage"] < 1e-12
    assert only_a["relative_M1_leakage"] > 0.1
    assert only_b["relative_M1_leakage"] > 0.1
    R = np.asarray(joint["coefficient_action"])
    assert np.linalg.norm(R[:3, 3:], "fro") > 0.1
    assert np.linalg.norm(R[3:, :3], "fro") > 0.1

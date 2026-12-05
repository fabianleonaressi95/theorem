import numpy as np
from scripts.audit_rgs_q6_defect_joint_ab_replay import analyze_joint_sector_operator


def test_joint_generalized_spectrum_and_mode_contributions():
    rng = np.random.default_rng(20261205)
    X = rng.normal(size=(6, 6))
    G = X.T @ X + 3.0 * np.eye(6)
    Z = rng.normal(size=(6, 6))
    H = Z.T @ Z + 0.5 * np.eye(6)
    out = analyze_joint_sector_operator(G, H)
    assert out["joint_rank"] == 6
    assert out["joint_G_orthonormality_frobenius_defect"] < 1e-10
    assert out["joint_generalized_eigen_residual_max"] < 1e-10
    for mode in out["joint_mode_sector_contributions_ascending"]:
        assert abs(mode["normalization_check"] - 1.0) < 1e-10
        assert abs(mode["A_diagonal_metric_contribution"]) >= 0.0
        assert abs(mode["B_diagonal_metric_contribution"]) >= 0.0


def test_cross_block_singular_values_reconstruct_frobenius_norm():
    rng = np.random.default_rng(91)
    X = rng.normal(size=(6, 6))
    G = X.T @ X + 2.0 * np.eye(6)
    Z = rng.normal(size=(6, 6))
    H = Z.T @ Z
    out = analyze_joint_sector_operator(G, H)
    s = np.asarray(out["cross_block_singular_values_descending"])
    assert np.isclose(np.linalg.norm(s), out["cross_block_frobenius"], rtol=1e-10)
    assert np.all(np.diff(s) <= 1e-12)


def test_zero_defect_has_no_mode_mixing_interpretation():
    G = np.eye(6)
    H = np.zeros((6, 6))
    out = analyze_joint_sector_operator(G, H)
    assert out["joint_rank"] == 0
    assert all(not row["joint_eigenvector_identifiable"]
               for row in out["joint_mode_sector_contributions_ascending"])
    assert all(row["A_diagonal_metric_contribution"] is None
               for row in out["joint_mode_sector_contributions_ascending"])

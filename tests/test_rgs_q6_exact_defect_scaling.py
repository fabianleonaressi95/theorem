import numpy as np
from scipy.sparse import csr_matrix, eye
from scripts.audit_rgs_q6_exact_defect_scaling import exact_defect_decomposition


def test_exact_energy_splits_into_coarse_lift_and_positive_defect():
    # Coarse 0/1 spaces have dimensions 7/6; fine spaces 8/7.
    # Sparse maps mirror the actual FEEC prolongation objects used by the CLI.
    I0 = np.zeros((8, 7))
    I0[:7, :] = np.eye(7)
    I1 = np.zeros((7, 6))
    I1[:6, :] = np.eye(6)
    d0c = np.zeros((6, 7))
    d0c[:, :6] = np.eye(6)
    d0f = np.zeros((7, 8))
    d0f[:, :7] = I1 @ d0c
    d0f[0, 7] = 1.0  # fine-only 0-form direction visible to I1
    I0, I1 = csr_matrix(I0), csr_matrix(I1)
    rng = np.random.default_rng(20261204)
    Yc = rng.normal(size=(6, 6))

    result = exact_defect_decomposition(
        eye(7, format="csc"), eye(6, format="csc"),
        eye(8, format="csc"), eye(7, format="csc"),
        d0c, d0f, I0, I1, Yc,
    )
    assert result["checks_pass"] is True
    assert result["hypothesis_defects"]["M0_mass_isometry_relative_frobenius"] < 1e-12
    assert result["hypothesis_defects"]["M1_mass_isometry_relative_frobenius"] < 1e-12
    assert result["hypothesis_defects"]["d0_commuting_relative_frobenius"] < 1e-12
    assert result["codifferential_remainder"]["frobenius_norm"] > 0.0
    assert result["codifferential_remainder"]["coarse_image_orthogonality_relative"] < 1e-12
    assert result["codifferential_remainder"]["exact_energy_factorization_relative"] < 1e-12
    assert result["codifferential_remainder"]["minimum_excess_eigenvalue"] > -1e-12
    assert 0.0 < result["whitened_joint"]["defect_fraction_of_fine_trace"] < 1.0
    assert set(result["sectors"]) == {"A", "B"}

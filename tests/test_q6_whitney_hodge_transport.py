import numpy as np
import pytest

from scripts.audit_q6_whitney_hodge_transport import (
    audit_n1_to_n2,
    build_whitney_prolongations,
)


def test_q6_whitney_prolongations_commute_and_are_mass_isometries():
    coarse, fine, P0, P1, P2 = build_whitney_prolongations(2)
    assert P0.shape == (496, 64)
    assert P1.shape == (1344, 192)
    assert P2.shape == (960, 240)
    assert (fine.d0 @ P0 - P1 @ coarse.d0).nnz == 0
    assert (fine.d1 @ P1 - P2 @ coarse.d1).nnz == 0
    assert np.linalg.norm((P0.T @ fine.mass0 @ P0 - coarse.mass0).toarray()) < 1e-12
    assert np.linalg.norm((P1.T @ fine.mass1 @ P1 - coarse.mass1).toarray()) < 1e-12
    assert np.linalg.norm((P2.T @ fine.mass2 @ P2 - coarse.mass2).toarray()) < 1e-12


def test_codifferential_defect_is_nonzero_but_orthogonal_and_energy_exact():
    report = audit_n1_to_n2()
    assert report["commuting_degree_0_frobenius"] < 1e-13
    assert report["commuting_degree_1_frobenius"] < 1e-13
    assert report["mass_isometry_degree_0_frobenius"] < 1e-12
    assert report["mass_isometry_degree_1_frobenius"] < 1e-12
    assert report["mass_isometry_degree_2_frobenius"] < 1e-12
    assert report["R_is_nonzero"] is True
    assert report["codifferential_defect_R_M0_weighted_frobenius"] > 1.0
    assert report["projected_codifferential_identity_frobenius"] < 1e-10
    assert report["codifferential_remainder_orthogonality_frobenius"] < 1e-10
    assert report["hodge_energy_identity_frobenius"] < 1e-10


@pytest.mark.parametrize("n", [1, 2, 4, 8])
def test_preconditioned_block_solver_audits_five_coexact_modes(n):
    from scripts.audit_q6_whitney_spectral_refinement import (
        build_q6_whitney_mesh,
        hodge1_coexact_sector_audit,
    )

    mesh = build_q6_whitney_mesh(n)
    audit = hodge1_coexact_sector_audit(mesh, harmonic_dimension=111, positive_modes=5)
    assert audit["solver"].startswith("constrained block LOBPCG")
    assert audit["hodge2_harmonic_dimension"] == 111
    assert audit["positive_modes_checked"] == 5
    assert audit["eigenvector_orthogonality_error"] < 1e-7
    assert audit["max_hodge2_relative_residual"] < 1e-6
    assert audit["max_hodge1_coexact_relative_residual"] < 1e-6
    assert audit["max_d0_adjoint_coclosed_relative_residual"] < 1e-8

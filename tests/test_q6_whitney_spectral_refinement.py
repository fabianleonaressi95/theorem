import numpy as np
import pytest

from scripts.audit_q6_whitney_spectral_refinement import (
    build_q6_whitney_mesh,
    build_report,
    expected_counts,
    lowest_hodge0_spectrum,
)


@pytest.mark.parametrize("n", [1, 2, 4, 8])
def test_exact_refinement_counts_and_chain_identity(n):
    mesh = build_q6_whitney_mesh(n)
    assert mesh.cell_counts == expected_counts(n)
    assert (mesh.d1 @ mesh.d0).nnz == 0
    assert mesh.cell_counts[0] - mesh.cell_counts[1] + mesh.cell_counts[2] == 112


@pytest.mark.parametrize("n", [1, 2, 4])
def test_assembled_feec_masses_are_positive_on_random_vectors(n):
    mesh = build_q6_whitney_mesh(n)
    rng = np.random.default_rng(20261204 + n)
    x0 = rng.normal(size=len(mesh.vertices))
    x1 = rng.normal(size=len(mesh.edges))
    assert float(x0 @ (mesh.mass0 @ x0)) > 0
    assert float(x1 @ (mesh.mass1 @ x1)) > 0
    assert np.all(mesh.mass0.diagonal() > 0)
    assert np.all(mesh.mass1.diagonal() > 0)


@pytest.mark.parametrize(("n", "expected_multiplicity"), [(1, 6), (2, 5), (4, 5), (8, 5)])
def test_lowest_positive_cluster_multiplicity_is_measured_not_assumed(n, expected_multiplicity):
    mesh = build_q6_whitney_mesh(n)
    values = lowest_hodge0_spectrum(mesh, k=8)
    assert abs(values[0]) < 1e-10
    positive = values[values > 1e-8]
    cluster = positive[positive <= positive[0] + max(1e-8, 1e-7 * positive[0])]
    assert len(cluster) == expected_multiplicity
    assert np.ptp(cluster) < 1e-9


def test_refinement_spectral_cluster_stabilizes_on_four_levels():
    report = build_report((1, 2, 4, 8), include_coexact=False)
    assert report["all_counts_and_chain_identities_pass"]
    assert report["observed_spectral_stabilization"]
    increments = report["first_positive_cluster_mean_increments"]
    assert len(increments) == 3
    assert increments[2] < increments[1] < increments[0]
    means = [row["first_positive_cluster_mean"] for row in report["levels"]]
    multiplicities = [row["first_positive_cluster_multiplicity"] for row in report["levels"]]
    assert multiplicities == [6, 5, 5, 5]
    assert means[0] > means[1] > means[2] > means[3]
    assert "CONVERGENCE_THEOREM_OPEN" in report["epistemic_status"]


def test_rejects_invalid_refinement():
    with pytest.raises(ValueError):
        expected_counts(0)

@pytest.mark.parametrize("n", [1, 2, 4, 8])
def test_hodge1_exact_branch_lifts_hodge0_eigenmodes(n):
    from scripts.audit_q6_whitney_spectral_refinement import hodge1_exact_sector_audit

    mesh = build_q6_whitney_mesh(n)
    audit = hodge1_exact_sector_audit(mesh, k=8)
    assert audit["modes_checked"] >= 5
    assert audit["max_relative_hodge1_lift_residual"] < 1e-8
    assert audit["max_d1_exact_lift_l2"] < 1e-10
    assert audit["coexact_branch_computed"] is False
    assert audit["full_hodge1_spectrum_computed"] is False
@pytest.mark.parametrize("n", [1, 2])
def test_hodge1_coexact_branch_lifts_positive_hodge2_modes(n):
    from scripts.audit_q6_whitney_spectral_refinement import hodge1_coexact_sector_audit
    mesh = build_q6_whitney_mesh(n)
    audit = hodge1_coexact_sector_audit(mesh, harmonic_dimension=111, positive_modes=5)
    assert audit["hodge2_harmonic_dimension"] == 111
    assert audit["hodge2_harmonic_chain_residual"] < 1e-9
    assert audit["positive_modes_checked"] == 5
    assert audit["max_hodge2_relative_residual"] < 1e-6
    assert audit["max_hodge1_coexact_relative_residual"] < 1e-6
    assert audit["max_d0_adjoint_coclosed_relative_residual"] < 1e-8
    assert audit["full_hodge1_spectrum_computed"] is False
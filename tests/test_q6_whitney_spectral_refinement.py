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


def test_coarse_spectrum_has_one_constant_and_sixfold_first_positive_cluster():
    mesh = build_q6_whitney_mesh(1)
    values = lowest_hodge0_spectrum(mesh, k=8)
    assert abs(values[0]) < 1e-10
    cluster = values[1:7]
    assert np.ptp(cluster) < 1e-9
    assert np.all(cluster > 0)


def test_refinement_spectral_cluster_stabilizes_on_four_levels():
    report = build_report((1, 2, 4, 8))
    assert report["all_counts_and_chain_identities_pass"]
    assert report["observed_spectral_stabilization"]
    increments = report["first_positive_cluster_mean_increments"]
    assert len(increments) == 3
    assert increments[2] < increments[1] < increments[0]
    means = [row["first_positive_cluster_mean"] for row in report["levels"]]
    assert means[0] > means[1] > means[2] > means[3]
    assert "CONVERGENCE_THEOREM_OPEN" in report["epistemic_status"]


def test_rejects_invalid_refinement():
    with pytest.raises(ValueError):
        expected_counts(0)

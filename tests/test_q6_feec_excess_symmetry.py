import numpy as np

from scripts.audit_q6_feec_excess_symmetry import excess_symmetry_audit


def test_q6_feec_excess_symmetry_is_measured_without_assuming_invariance():
    result = excess_symmetry_audit(n_values=(2,))
    assert len(result["generator_checks"]) == 11

    # The combinatorial action must be a signed permutation.  Metric and
    # low-eigenspace invariance are empirical properties to diagnose, not
    # assumptions to bake into this test.
    for item in result["generator_checks"]:
        assert item["edge_action_orthogonality_defect"] < 1e-12
        assert np.isfinite(item["mass_invariance_defect_relative"])
        assert np.isfinite(item["compressed_action_orthogonality_defect"])
        assert np.isfinite(item["full_subspace_leakage_relative"])
        assert len(item["triplet_subspace_leakage_relative"]) == 2
        assert all(np.isfinite(x) for x in item["triplet_subspace_leakage_relative"])

    # The measured six-space is not invariant: do not interpret the
    # compressed commutant as a representation commutant or invoke Schur.
    assert result["coarse_subspace_invariant_under_all_generators"] is False
    assert result["restricted_representation_commutant_dimension"] is None
    assert max(x["full_subspace_leakage_relative"] for x in result["generator_checks"]) > 0.5

    row = result["rows"][0]
    assert row["max_generator_equivariance_defect"] > 0.5
    assert np.isfinite(row["max_generator_equivariance_defect"])
    assert np.isfinite(row["inter_cluster_coupling_relative"])
    assert len(row["triplet_blocks"]) == 2
    for block in row["triplet_blocks"]:
        assert np.all(np.isfinite(block["excess_eigenvalues"]))
        assert np.isfinite(block["scalar_block_defect_relative"])

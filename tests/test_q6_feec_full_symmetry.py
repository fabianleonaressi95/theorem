from scripts.audit_q6_feec_full_symmetry import full_hypercube_symmetry_audit


def test_q6_full_b6_action_preserves_chain_masses_and_hodge_operator():
    result = full_hypercube_symmetry_audit(n=1, low_k=6)
    assert result["full_complex_symmetry_verified"]
    assert max(result["max_full_complex_defects"].values()) < 1e-10
    assert result["max_generalized_eigen_residual"] < 1e-8
    # Do not assume the selected low-six spectral subspace is invariant:
    # that is a separately measured outcome, not a precondition for the
    # full-complex symmetry statement.


def test_q6_low_spectral_subspace_uses_metric_projector_and_commutator_checks():
    result = full_hypercube_symmetry_audit(n=1, low_k=6)
    assert result["eigenvector_M1_gram_defect_from_identity"] < 1e-8
    for row in result["low_spectral_subspace_checks"]:
        assert row["Hodge1_stiffness_commutator_relative_defect"] < 1e-10
        assert row["M1_commutator_relative_defect"] < 1e-10
        assert row["max_transformed_eigenvector_relative_residual"] < 1e-8

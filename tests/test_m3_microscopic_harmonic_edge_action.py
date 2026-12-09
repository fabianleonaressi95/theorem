from audits.audit_m3_microscopic_harmonic_edge_action import run_audit


def test_edge_anti_twin_penalty_projects_to_reduced_parity_mass():
    result = run_audit()
    parity = result["anti_twin_edge_operator"]
    assert parity["J_squared_identity"]
    assert parity["J_orthogonal"]
    assert parity["Pi_minus_symmetric_idempotent"]
    assert parity["projected_identity_Ht_Pi_H"] == "M*P_minus"


def test_microscopic_variation_projects_to_three_mode_action():
    result = run_audit()
    action = result["microscopic_action"]
    assert action["projection_identity_exact"]
    assert action["variation_verified_exactly"]
    assert action["projected_stiffness"] == (
        "M + epsilon*Q + eta*M*P_minus"
    )



def test_restricted_oscillator_is_not_misreported_as_full_edge_gauge_invariant():
    result = run_audit()
    gauge = result["full_edge_gauge_status"]
    assert gauge["Ward_identity_A_B1T_zero"] is False
    assert gauge["ward_residual_rank_at_epsilon_eta_zero"] == 63
    assert "only after restricting" in gauge["scope"]

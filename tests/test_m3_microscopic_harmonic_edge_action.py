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

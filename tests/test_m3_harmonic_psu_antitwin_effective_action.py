from audits.audit_m3_harmonic_psu_antitwin_effective_action import run_audit


def test_exact_harmonic_anti_twin_parity_split():
    result = run_audit()
    assert result["harmonic_sector"]["dimension"] == 3
    assert result["anti_twin"]["P_even_rank"] == 1
    assert result["anti_twin"]["P_odd_rank"] == 2
    assert result["anti_twin"]["rho_T_squared_identity"]


def test_exact_anisotropy_splits_the_triplet_without_breaking_symmetry():
    result = run_audit()
    anisotropy = result["anisotropy"]
    assert anisotropy["number_of_D4_AntiTwin_edge_orbits"] == 23
    assert anisotropy["selected_edge_orbit_size"] == 16
    assert anisotropy["Q_commutes_with_D4_and_AntiTwin"]
    assert anisotropy["generalized_eigenvalues"] == ["0", "1/8", "1/4"]


def test_effective_action_has_exact_three_mode_spectrum():
    result = run_audit()
    assert result["effective_action"]["squared_frequencies"] == [
        "kappa*(1 + eta)",
        "kappa*(1 + epsilon/8)",
        "kappa*(1 + epsilon/4 + eta)",
    ]

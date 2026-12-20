from audits.q6_sp1_covariant_dirac_spectrum import run_audit


def test_exact_covariant_link_and_dirac_spectrum():
    result = run_audit()
    assert result["quaternionic_right_links"] == "PASS"
    assert result["link_unitarity"] == "PASS"
    assert result["U1_U2_anticommutation"] == "PASS"
    assert result["K_involution"] == "PASS"
    assert result["K_trace"] == 0
    assert result["active_spectrum"] == {"0": 64, "+2": 32, "-2": 32}
    assert result["Q6_spectator_factor"] == 16
    assert result["full_spectrum"] == {"0": 1024, "+2": 512, "-2": 512}
    assert result["full_dimension"] == 2048

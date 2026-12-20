from audits.q6_sp1_covariant_dirac_spectrum import run_audit


def test_exact_covariant_link_and_dirac_spectrum():
    result = run_audit()
    assert result["reuses_merged_quaternionic_connection"] == "PASS"
    assert result["parent_plaquettes"] == {
        "total": 240, "minus_identity": 16, "identity": 224
    }
    assert result["quaternionic_right_links"] == "PASS"
    assert result["link_unitarity_and_antihermiticity"] == "PASS"
    assert result["U1_U2_anticommutation"] == "PASS"
    assert result["six_dimensional_clifford_relations"] == "PASS"
    assert result["actual_D_matrix_hermiticity"] == "PASS"
    assert result["actual_K_matrix_involution"] == "PASS"
    assert result["actual_K_matrix_trace"] == 0
    assert result["actual_D_squared_factorization"] == "PASS"
    assert result["inherited_chirality"] == "PASS"
    assert result["active_dimension"] == 128
    assert result["active_spectrum"] == {"0": 64, "+2": 32, "-2": 32}
    assert result["Q6_spectator_factor"] == 16
    assert result["full_dimension"] == 2048
    assert result["full_spectrum"] == {"0": 1024, "+2": 512, "-2": 512}

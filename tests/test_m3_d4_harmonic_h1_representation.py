from audits.audit_m3_d4_harmonic_h1_representation import run_audit


def test_m3_harmonic_h1_has_exact_dimension_three():
    result = run_audit()
    assert result["complex"]["vertices"] == 64
    assert result["complex"]["edges"] == 256
    assert result["complex"]["square_2_cells"] == 384
    assert result["complex"]["rank_B1"] == 63
    assert result["complex"]["rank_B2"] == 190
    assert result["harmonic_space"]["dimension"] == 3
    assert result["harmonic_space"]["closed_and_coclosed_exactly"]


def test_d4_action_and_irreducible_decomposition_are_exact():
    result = run_audit()
    assert result["D4"]["order"] == 8
    assert result["D4"]["relations_exact"]
    assert sum(
        mult * (2 if name == "E" else 1)
        for name, mult in result["irreducible_decomposition"].items()
    ) == 3
    assert all(mult >= 0 for mult in result["irreducible_decomposition"].values())

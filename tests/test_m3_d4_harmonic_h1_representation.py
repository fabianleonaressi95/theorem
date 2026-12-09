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
    assert result["D4"]["character"] == [3, -3, 3, -3, 3, -3, 3, -3]
    assert result["D4"]["generator_matrices"]["R"] == [
        [-1, 0, 0], [0, -1, 0], [0, 0, -1]
    ]
    assert result["D4"]["generator_matrices"]["S"] == [
        [1, 0, 0], [0, 1, 0], [0, 0, 1]
    ]
    assert result["irreducible_decomposition"] == {
        "A1": 0, "A2": 0, "B1": 3, "B2": 0, "E": 0
    }
    assert result["dimension_check"] == 3

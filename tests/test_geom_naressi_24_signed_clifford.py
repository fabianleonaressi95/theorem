from scripts.audit_geom_naressi_24_signed_clifford import audit, left_gamma


def test_q6_f_vector_and_clifford_relations():
    result = audit()
    assert result["q6_f_vector"] == (64, 192, 240, 160)
    assert result["clifford_basis_dimension"] == 64
    assert result["ordered_anticommutator_checks"] == 6 * 6 * 64
    assert result["status"] == "EXACT_CERTIFICATE"


def test_signed_toggle_is_not_just_unsigned_adjacency():
    # e_1 e_0 = -e_{0,1}, while e_0 e_1 = +e_{0,1}.
    assert left_gamma(1, 1 << 0) == (-1, 3)
    assert left_gamma(0, 1 << 1) == (1, 3)

from scripts.audits.q6_s6_equivariant_curvature_t249 import audit


def test_full_s6_invariant_curvature_cannot_pair_oddly_with_fixed_filling():
    result = audit()["full_S6_equivariance_obstruction"]
    assert result["invariant_2_cochain_pairing_with_C24_mod2"] == 0
    assert result["required_T248_pairing_mod2"] == 1


def test_boundary_and_filling_have_different_stabilizers():
    result = audit()
    assert result["T117_boundary_cycle"]["stabilizer_order"] == 12
    assert result["chosen_filling_C24"]["stabilizer_order"] == 2


def test_t248_curvature_support_has_partial_symmetry():
    result = audit()["T248_curvature_support"]
    assert result["negative_triangles"] == 14
    assert result["stabilizer_order"] == 24
    assert result["fully_S6_invariant"] is False


def test_extended_jitterbug_realization_remains_open():
    result = audit()["extended_jitterbug"]
    assert result["coordinate_level_realization"] is False
    assert result["status"] == "OPEN"

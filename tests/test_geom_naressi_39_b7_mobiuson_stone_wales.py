from scripts.audits.geom_naressi_39_b7_mobiuson_stone_wales import audit


def test_seven_edge_spin_lift_is_half_turn_with_minus_one_square():
    result = audit()
    assert result["seven_edge_spin_exponent_mod_28"] == 7
    assert result["seven_edge_vector_exponent_mod_14"] == 7
    assert result["vector_half_turn"] is True
    assert result["spin_square_exponent_mod_28"] == 14
    assert result["spin_square_is_minus_one"] is True


def test_b7_half_turn_reverses_mobiuson_generator():
    result = audit()
    assert result["reflection_maps_loop_to_inverse"] is True


def test_flat_sign_extension_requires_puncturing_the_two_caps():
    result = audit()
    assert result["complete_B7_sphere_flat_sign_holonomy_must_be_plus_one"] is True
    assert result["twice_punctured_B7_base_pi1"] == "Z"
    assert result["twice_punctured_equator_can_carry_minus_one"] is True

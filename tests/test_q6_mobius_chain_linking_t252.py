from scripts.audits.q6_mobius_chain_linking_t252 import audit


def test_full_boundary_and_chain_link_intersection_are_exact():
    result = audit()
    assert result["ambient"]["full_boundary_equation_verified_over_GF2"] is True
    assert result["ambient"]["filling_chain_triangles"] == 24
    assert result["chain_level_intersection"]["normal_link_direction_support_masks_mod2"] == [7]
    assert result["chain_level_intersection"]["transverse_normal_slice_intersection_number_mod2"] == 1
    assert result["chain_level_intersection"]["linking_number_Z12_D_mod2"] == 1


def test_normal_link_is_the_b4_proper_part_sphere():
    result = audit()["normal_link"]
    assert result["link_f_vector"] == [14, 36, 24]
    assert result["link_euler_characteristic"] == 2
    assert result["link_is_order_complex_of_B4_proper_part"] is True
    assert result["link_PL_type"] == "S2"
    assert result["link_vertex_disjoint_from_Z12"] is True


def test_meridian_interpretation_is_separate_from_finite_certificate():
    result = audit()
    assert result["topological_deduction"]["complement_fundamental_group"] == "Z"
    assert result["topological_deduction"]["meridian_generator_sign"] == -1
    assert "meridian sign character" in " ".join(
        result["scope"]["topological_deductions"]
    )

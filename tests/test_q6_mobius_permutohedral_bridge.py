from scripts.audits.q6_mobius_permutohedral_bridge import audit


def test_t117_cycle_embeds_and_bounds_in_b6_order_complex():
    result = audit()
    mobius = result["T117_cycle_embedding"]
    assert mobius["face_cycle"] == [0, 1, 2, 5, 4, 3]
    assert mobius["subdivided_cycle_edges"] == 12
    assert mobius["filling_triangles"] == 24
    assert mobius["boundary_verified_over_GF2"] is True
    assert len(mobius["filling_chain_flags"]) == 24


def test_nontrivial_mobius_holonomy_cannot_extend_flatly():
    result = audit()
    mobius = result["T117_cycle_embedding"]
    assert mobius["orientation_signs"] == [1, 1, 1, 1, 1, -1]
    assert mobius["holonomy"] == -1
    assert mobius["flat_Z2_extension_to_full_fan"] is False
    assert mobius["forced_curvature_parity_on_filling"] == "odd"


def test_a5_six_cycle_has_matching_orientation_character():
    action = audit()["A5_braid_fan_action"]
    assert action["determinant_on_V5"] == -1
    assert action["order_on_V5"] == 6
    assert action["maximal_chambers"] == 720
    assert action["chamber_orbits"] == 120
    assert action["chamber_orbit_lengths"] == [6]
    assert action["permutation_sign_on_chamber_basis"] == 1
    assert action["AHK_presentation_preserved"] is True
    assert action["standard_ample_class_preserved"] is True


def test_boolean_lattice_mobius_inversion_is_exact():
    result = audit()["boolean_lattice_mobius_inversion"]
    assert result["intervals_checked"] == 729
    assert result["zeta_mobius_convolution_verified"] is True

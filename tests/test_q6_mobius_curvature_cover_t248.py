from scripts.audits.q6_mobius_curvature_cover_t248 import audit


def test_curvature_extension_obeys_bianchi_and_stokes():
    result = audit()["curvature_model"]
    assert result["bianchi_delta_F_zero_on_all_tetrahedra"] is True
    assert result["curvature_pairing_with_filling_mod2"] == 1
    assert result["boundary_holonomy_bit"] == 1
    assert result["negative_triangles"] > 0


def test_single_triangle_defect_is_not_a_valid_global_curvature():
    result = audit()["curvature_model"]
    assert result["single_triangle_curvature_support_bianchi_closed"] is False
    assert result["minimum_support_not_claimed"] is True


def test_cycle_double_cover_closes_after_24_edges():
    result = audit()["double_cover_model"]
    assert result["vertices"] == 24
    assert result["edges"] == 24
    assert result["connected_components"] == 1
    assert result["cycle_length"] == 24
    assert result["lifted_holonomy"] == 1
    assert result["cover_of_full_S4_claimed"] is False


def test_excision_is_explicitly_conditional():
    result = audit()["excision_model"]
    assert result["status"] == "CONDITIONAL"
    assert result["embedded_linking_sphere_constructed"] is False

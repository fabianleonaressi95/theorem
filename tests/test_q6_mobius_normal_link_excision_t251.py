from scripts.audits.q6_mobius_normal_link_excision_t251 import audit


def test_normal_link_is_a_two_sphere_disjoint_from_cycle():
    result = audit()
    defect = result["defect"]
    assert defect["link_f_vector"] == [14, 36, 24]
    assert defect["link_euler_characteristic"] == 2
    assert defect["link_homotopy_type"] == "S2"
    assert defect["link_vertices_disjoint_from_cycle_vertices"] is True


def test_selected_edge_has_odd_local_filling_incidence():
    result = audit()
    local = result["filling_intersection"]
    assert local["selected_filling_triangles_incident_to_edge"] == 1
    assert local["boundary_coefficient_of_edge_mod2"] == 1
    assert local["normal_slice_intersection_parity"] == 1


def test_defect_complement_sign_character_restricts_to_t117():
    result = audit()
    complement = result["complement"]
    assert complement["fundamental_group"] == "Z"
    assert complement["T117_cycle_linking_number_mod2"] == 1
    assert complement["restricted_sign_holonomy_on_T117_cycle"] == -1
    assert complement["associated_double_cover_restriction"] == "connected 24-cycle"

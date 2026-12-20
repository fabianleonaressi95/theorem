from audits.q6_s4_octahedral_product_bridge import run_audit


def test_s4x_s4_octahedral_product_is_exact_s2xs2_model():
    result = run_audit()
    assert result["factor_f_vector"] == [6, 12, 8]
    assert result["product_f_vector_C0_to_C4"] == [36, 144, 240, 192, 64]
    assert result["product_boundary_ranks_d1_to_d4"] == {
        "1": 35, "2": 109, "3": 129, "4": 63
    }
    assert result["betti_numbers_H0_to_H4_over_Q"] == [1, 0, 2, 0, 1]
    assert result["euler_characteristic"] == 4
    assert result["group_order"] == 576
    assert result["vertex_orbit_size"] == 36
    assert result["vertex_stabilizer_order"] == 16
    assert result["cellular_boundary_equivariance_all_group_elements"] is True
    assert result["evidence"] == "EXACT_CERTIFICATE"

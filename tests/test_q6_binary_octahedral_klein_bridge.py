from audits.q6_binary_octahedral_klein_bridge import run_audit


def test_binary_polyhedral_and_q6_module_bridge():
    result = run_audit()
    assert result["binary_tetrahedral_order"] == 24
    assert result["binary_octahedral_order"] == 48
    assert result["twoT_is_subgroup_of_twoO"] is True
    assert result["twoO_to_S4_image_order"] == 24
    assert result["binary_projection_kernel"] == 2
    assert result["twoT_is_preimage_of_A4"] is True
    assert result["GL3_2_order"] == 168
    assert result["S4_is_point_stabilizer_in_GL3_2"] is True
    assert result["S4_stabilizer_order"] == 24
    assert result["A4_image_order"] == 12
    assert result["six_point_orbit"] == 6
    assert result["augmentation_module_restriction"] == "PASS"
    assert result["Q6_module_decomposition"]["dimension_check"] == 64
    assert result["GAP_60D_quotient_reconciliation"] == "6+6+6+6+36"
    assert result["evidence"] == "EXACT_CERTIFICATE"

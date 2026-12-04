from scripts.audit_jitterbug_nine_loop_wyler_alpha import audit


def test_current_jitterbug_graph_does_not_have_cycle_rank_nine():
    result = audit()
    geometry = result["jitterbug"]
    assert geometry["vertices"] == 12
    assert geometry["struts"] == 24
    assert geometry["connected_vertices"] == 12
    assert geometry["graph_cycle_rank"] == 13
    assert geometry["triangular_panels"] == 8
    assert geometry["canonical_nine_loop_count_present"] is False


def test_wyler_nine_is_exact_volume_normalization_product():
    result = audit()
    assert result["wyler"]["8pi_over_volume_product_pi_minus4_coefficient"] == "9/8"
    assert result["wyler"]["D5_volume_denominator"] == 1920
    assert result["wyler"]["interpretation_of_9"] == "3*3 from the two volume normalizations"

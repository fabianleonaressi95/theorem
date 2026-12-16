from scripts.audit_e8_h3_e10_intertwiner import run_audit


def test_explicit_e10_h3_words_and_minkowski_three_space():
    result = run_audit()
    assert result["checks"]["E8_H3_generators_are_explicit_E10_reflection_words"]
    assert result["checks"]["H3_Coxeter_relations_5_3_2_hold_exactly"]
    assert result["checks"]["explicit_E10_coordinate_H3_three_space_is_invariant"]
    assert result["checks"]["Lorentzian_3_plus_1_lifts_preserve_metric"]
    assert result["H3_order"] == 120
    assert result["A5_order"] == 60
    assert result["timelike_norm"] == -2


def test_exact_d6_e8_intertwiner_and_q6_corner_transport():
    result = run_audit()
    assert result["checks"]["integral_D6_to_E8_intertwiner_has_rank_six"]
    assert result["checks"]["algebraic_intertwiner_is_an_exact_isometry"]
    assert result["U_tau_Gram_positive_definite_exact"] is True
    assert result["tau_less_than_7_4_exact_certificate"] is True
    assert result["checks"]["all_64_Q6_corners_map_injectively_to_E8"]
    assert result["checks"]["Q6_map_preserves_the_exact_Euclidean_metric"]
    assert result["Q6_mapped_isometric_corner_count"] == 64
    assert result["Q6_mapped_integral_corner_count"] == 64
    assert result["Q6_label_counts"] == {
        "reference": 1,
        "lower_only": 7,
        "upper_only": 7,
        "mixed": 49,
    }


def test_q6_sector_labels_are_not_misreported_as_h3_invariant():
    result = run_audit()
    assert result["Q6_sector_preservation_by_H3_generator"] == [False, True, True]
    assert "not all invariant" in result["Q6_sector_scope"]

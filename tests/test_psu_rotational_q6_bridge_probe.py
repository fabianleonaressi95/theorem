from audits.psu_rotational_q6_bridge_probe import (
    build_quadratic_sheet_probe,
    feec_gauge_probe,
    run_audit,
    trigram_projectors,
)


def test_kun_rooted_q6_mixed_projector_has_rank_49():
    p7, p49 = trigram_projectors()
    assert p7.shape == (8, 8)
    assert p49.shape == (64, 64)
    assert round(p7.trace()) == 7
    assert round(p49.trace()) == 49


def test_relative_rotation_generates_even_common_mixed_probe():
    result = build_quadratic_sheet_probe()
    assert result["omega_common_norm"] == 0.0
    assert result["omega_relative_norm"] > 0.0
    assert result["Q49_common_norm"] > 0.0
    assert result["Q49_relative_norm"] < 1e-12


def test_q6_face_curvature_is_invariant_under_vertex_gauge():
    result = feec_gauge_probe()
    assert result["D0_shape"] == [192, 64]
    assert result["D1_shape"] == [240, 192]
    assert result["D1D0_max_abs"] == 0
    assert result["gauge_invariance_residual"] < 1e-12


def test_full_probe_labels_its_epistemic_limit():
    result = run_audit()
    assert result["status"] == "PASS"
    assert result["epistemic_status"] == "KINEMATIC_NUMERICAL_PROBE_ONLY"
    assert "physical value of kappa_49" in result["not_established"]

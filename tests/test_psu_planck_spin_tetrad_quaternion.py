from audits.psu_planck_spin_tetrad_quaternion import audit, coframe, metric_from_coframe, dot_metric


def test_zamo_is_unit_timelike_and_orthogonal_to_azimuth():
    result = audit()
    assert result["status"] == "PASS"
    assert result["max_zamo_unit_norm_abs_error"] < 1e-12
    assert result["max_zamo_azimuthal_orthogonality_abs_error"] < 1e-12


def test_coframe_and_dual_frame_are_inverse():
    assert audit()["max_coframe_dual_frame_abs_error"] < 1e-12


def test_regular_domain_enforced():
    try:
        coframe(0.0, 0.0, 1.0, 1.0, 0.1)
    except ValueError:
        pass
    else:
        raise AssertionError("|a|=r0 must be excluded")


def test_metric_has_expected_zamo_shift():
    d = coframe(0.3, 0.2, 1.8, 0.4, 0.17)
    g = metric_from_coframe(d["coframe"])
    u = (1.0, 0.0, 0.0, 0.17)
    assert abs(dot_metric(g, u, u) + 1.0) < 1e-12
    assert abs(g[0][3] + d["C"] * 0.17) < 1e-12

from audits.psu_planck_spin_tetrad_quaternion import (\n    audit, coframe, metric_from_coframe, dot_metric, effective_source,\n)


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


def test_effective_source_is_finite_and_even_across_the_signed_throat():
    result = audit()
    assert result["source_throat_finite"]
    assert result["source_sheet_parity_max_abs_error"] < 1e-12
    assert result["source_J_sign_parity_max_abs_error"] < 1e-12


def test_equatorial_throat_radial_nec_matches_published_identity():
    result = audit()
    assert abs(
        result["equatorial_throat_radial_NEC_8pi"]
        - result["equatorial_throat_radial_NEC_formula_8pi"]
    ) < 1e-12
    assert result["radial_NEC_strictly_negative"]


def test_static_limit_reduces_to_morris_thorne_source():
    r0, ell = 1.7, -0.8
    src = effective_source(ell, 0.3, r0, 0.0, 0.0)
    r2 = ell * ell + r0 * r0
    expected = r0 * r0 / (r2 * r2)
    assert abs(src["rho8pi"] + expected) < 1e-12
    assert abs(src["pr8pi"] + expected) < 1e-12
    assert abs(src["pchi8pi"] - expected) < 1e-12
    assert abs(src["pphi8pi"] - expected) < 1e-12

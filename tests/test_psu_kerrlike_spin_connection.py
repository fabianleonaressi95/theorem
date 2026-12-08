from audits.psu_kerrlike_spin_connection import audit

def test_radial_spin_connection_and_throat_matching():
    r=audit()
    assert r["status"]=="PASS"
    assert r["evenness_max_abs_error"] < 1e-14
    assert r["spherical_closed_form_max_abs_error"] < 2e-8

def test_oblate_and_axis_limits():
    r=audit()
    assert abs(r["oblate_full_line_integrals"]["0.5"]["I12"]) > 1e-4
    assert abs(r["axis_coefficients"][0]) < 1e-14
    assert abs(r["axis_coefficients"][1]) < 1e-14

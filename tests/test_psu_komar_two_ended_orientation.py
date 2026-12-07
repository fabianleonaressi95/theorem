import math

from audits.psu_komar_two_ended_orientation import (
    audit,
    komar_from_g_tphi_coefficient,
)


def test_global_axial_killing_gives_opposite_end_charges():
    result = audit()
    assert math.isclose(result["J_K_plus_global_eta"], result["J_ADM"], rel_tol=1e-14)
    assert math.isclose(result["J_K_minus_global_eta"], -result["J_ADM"], rel_tol=1e-14)
    assert abs(result["sum_global_eta"]) < 1e-14


def test_reversing_local_axial_orientation_flips_komar_charge():
    result = audit()
    assert math.isclose(result["J_K_minus_reversed_local_eta"], result["J_ADM"], rel_tol=1e-14)


def test_komar_integral_normalization():
    assert math.isclose(komar_from_g_tphi_coefficient(-2.0, 0.5), 0.5, rel_tol=1e-14)
    assert math.isclose(komar_from_g_tphi_coefficient(+2.0, 0.5), -0.5, rel_tol=1e-14)


def test_audit_epistemic_scope_is_explicit():
    result = audit()
    assert result["status"] == "PASS"
    assert result["epistemic_status"] == "ASYMPTOTIC_KOMAR_SIGN_AUDIT"
    assert "physical interpretation as opposite intrinsic spins" in result["not_established"]

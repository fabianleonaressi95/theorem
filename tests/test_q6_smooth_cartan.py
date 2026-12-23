import pytest

from src.q6_smooth_cartan import smooth_refinement_report


def test_smooth_cartan_field_has_nonzero_curvature_and_torsion():
    report = smooth_refinement_report()
    assert report["curvature_norm_max"] > 1e-3
    assert report["torsion_norm_max"] > 1e-3


def test_smooth_curvature_bianchi_residual_refines_second_order():
    report = smooth_refinement_report(levels=(8, 16, 32, 64))
    rows = report["rows"]
    values = [r["D_omega_Omega_max"] for r in rows]
    assert all(b < a for a, b in zip(values, values[1:]))
    assert 1.8 < report["estimated_orders"]["D_omega_Omega"] < 2.2


def test_smooth_torsion_bianchi_residual_refines_second_order():
    report = smooth_refinement_report(levels=(8, 16, 32, 64))
    rows = report["rows"]
    values = [r["D_omega_T_minus_Omega_wedge_e_max"] for r in rows]
    assert all(b < a for a, b in zip(values, values[1:]))
    assert 1.8 < report["estimated_orders"]["D_omega_T_minus_Omega_wedge_e"] < 2.2


def test_smooth_report_does_not_claim_general_convergence():
    report = smooth_refinement_report()
    assert any("No general smooth-field convergence theorem" in item
               for item in report["epistemic_limits"])

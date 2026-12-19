import numpy as np

from src.q6_cartan_refinement import refinement_report


def test_nonabelian_cartan_fields_are_not_degenerate():
    report = refinement_report()
    assert report["curvature_norm_max"] > 1e-3
    assert report["torsion_norm_max"] > 1e-3


def test_curvature_bianchi_residual_converges_second_order():
    report = refinement_report(levels=(2, 4, 8))
    rows = report["rows"]
    assert [r["elementary_3_cells"] for r in rows] == [8, 64, 512]
    assert rows[2]["curvature_bianchi_max"] < rows[1]["curvature_bianchi_max"]
    assert report["estimated_orders"]["D_omega_Omega"] > 1.8


def test_torsion_bianchi_residual_converges_second_order():
    report = refinement_report(levels=(2, 4, 8))
    rows = report["rows"]
    assert rows[2]["torsion_bianchi_max"] < rows[1]["torsion_bianchi_max"]
    assert report["estimated_orders"]["D_omega_T_minus_Omega_wedge_e"] > 1.8


def test_two_cartan_identities_are_measured_separately():
    report = refinement_report()
    assert set(report["estimated_orders"]) == {
        "D_omega_Omega", "D_omega_T_minus_Omega_wedge_e"
    }

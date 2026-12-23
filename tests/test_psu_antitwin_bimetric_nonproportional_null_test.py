import pytest

from scripts.audits.psu_antitwin_bimetric_nonproportional_null_test import (
    audit,
    closed_form_radial_null_contraction,
    radial_null_contraction,
)


def test_proportional_temporal_radial_eigenvalues_give_zero_null_contraction():
    beta = (0.0, -1.0, 0.4, 0.2, 0.0)
    assert radial_null_contraction(1.7, 1.7, 1.2, beta) == pytest.approx(0.0)


def test_direct_symmetric_polynomial_and_closed_form_agree():
    beta = (0.0, 0.3, -0.7, 0.2, 0.0)
    for xt, xl, xo in ((2.0, 1.0, 1.0), (1.0, 2.0, 1.5), (1.2, 0.8, 2.1)):
        direct = radial_null_contraction(xt, xl, xo, beta, 2.5)
        closed = closed_form_radial_null_contraction(xt, xl, xo, beta, 2.5)
        assert direct == pytest.approx(closed, abs=1e-12)


def test_nonproportional_branch_can_have_either_sign_as_an_algebraic_possibility():
    beta_negative = (0.0, -1.0, 0.0, 0.0, 0.0)
    beta_positive = (0.0, 1.0, 0.0, 0.0, 0.0)
    assert radial_null_contraction(2.0, 1.0, 1.0, beta_negative) < 0.0
    assert radial_null_contraction(2.0, 1.0, 1.0, beta_positive) > 0.0


def test_audit_marks_dynamics_and_psu_derivation_open():
    result = audit()
    assert result["max_direct_vs_closed_form_residual"] < 1e-12
    assert "PSU derivation of beta coefficients" in result["not_established"]
    assert "bimetric field-equation solution" in result["not_established"]

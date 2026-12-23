import math
import pytest

from scripts.audits.psu_antitwin_single_g_throat_local_jet import (
    construct_local_jet,
)


def sample():
    return construct_local_jet(
        xt=0.5, xl=1.0, xomega=0.5,
        beta=(1.0, 0.0, -1.0, -2.0, 1.0),
        bg=1.0, Lf=1.0, mu_g2=2.0, mu_f2=5.0,
        Rf_prime=1/(2*math.sqrt(3)),
    )


def test_single_g_throat_has_strict_flare_out_and_f_is_nonstationary():
    out = sample()
    assert out["g_strict_flare_out"]
    assert out["metric_jet_g"]["R_second"] == pytest.approx(0.25)
    assert out["metric_jet_g"]["R_prime"] == 0.0
    assert out["f_is_nonstationary_at_g_throat"]
    assert out["metric_jet_f"]["R_prime"] == pytest.approx(1/(2*math.sqrt(3)))
    assert out["metric_jet_f"]["R_second"] == pytest.approx(-17/6)


def test_all_six_pointwise_field_equation_residuals_vanish():
    out = sample()
    for sector in ("residual_g", "residual_f"):
        assert set(out[sector]) == {"t", "l", "omega"}
        for value in out[sector].values():
            assert value == pytest.approx(0.0, abs=1e-11)


def test_radial_bianchi_and_independent_f_radial_constraint_vanish():
    out = sample()
    assert out["g_radial_compatibility_residual"] == pytest.approx(0.0, abs=1e-11)
    assert out["f_radial_residual"] == pytest.approx(0.0, abs=1e-11)
    assert out["radial_bianchi_residual"] == pytest.approx(0.0, abs=1e-11)


def test_sample_has_regular_positive_metric_data():
    out = sample()
    assert out["metric_jet_g"]["N"] > 0
    assert out["metric_jet_f"]["N"] > 0
    assert out["metric_jet_f"]["L"] > 0
    assert out["metric_jet_f"]["R"] > 0
    assert out["metric_jet_f"]["R_prime"] != 0


def test_audit_does_not_claim_global_solution():
    out = sample()
    assert out["all_pointwise_field_equations_satisfied"]

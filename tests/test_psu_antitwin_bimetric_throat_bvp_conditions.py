import pytest
from scripts.audits.psu_antitwin_bimetric_throat_bvp_conditions import (
    proportional_asymptotic_potentials, asymptotic_flatness_residuals,
    throat_einstein_components, throat_field_residuals, throat_series_targets,
)


def test_x_equals_identity_asymptotic_flatness_conditions():
    beta=(1.0,0.0,0.0,1.0,3.0)
    values=proportional_asymptotic_potentials(beta,1.0)
    assert values["g_cosmological_polynomial"] == pytest.approx(0.0)
    assert values["f_cosmological_polynomial"] == pytest.approx(0.0)


def test_asymmetric_ends_are_checked_independently():
    beta=(1.0,0.0,0.0,1.0,3.0)
    ends=asymptotic_flatness_residuals(beta,1.0,2.0)
    assert ends["plus"]["g_cosmological_polynomial"] == pytest.approx(0.0)
    assert ends["minus"]["g_cosmological_polynomial"] != pytest.approx(0.0)


def test_simultaneous_throat_einstein_tensor_formula():
    G=throat_einstein_components(2.0,3.0,1.5,0.25,0.5,-0.1,-0.2)
    assert G["G_g"]["l"] == pytest.approx(-0.25)
    assert G["G_f"]["l"] == pytest.approx(-1/9)
    assert G["G_g"]["t"] == pytest.approx(0.0)
    assert G["G_f"]["t"] == pytest.approx(2*0.5/(1.5**2*3)-1/9)


def test_radial_throat_equation_is_not_tunable_by_second_derivatives():
    beta=(1.0,0.0,0.0,1.0,3.0)
    result=throat_field_residuals(
        1.0,1.0,1.0,0.4,0.4,-0.4,-0.4,
        1.0,1.0,1.0,beta,0.5,0.5)
    assert result["residual_g"]["l"] == pytest.approx(-1.0)
    assert result["residual_f"]["l"] == pytest.approx(-1.0)


def test_throat_series_targets_expose_flare_out_and_radial_compatibility():
    beta=(1.0,0.0,0.0,1.0,3.0)
    out=throat_series_targets(1.0,1.0,1.0,1.2,0.8,1.1,beta,0.5,0.5)
    assert out["g_flare_out"] is True
    assert out["f_flare_out"] is True
    assert out["g_radial_compatibility"] == pytest.approx(-1.226)
    assert out["f_radial_compatibility"] == pytest.approx(-0.8257575757575757)


def test_positive_geometry_is_required():
    with pytest.raises(ValueError):
        proportional_asymptotic_potentials((0,0,0,0,0),0.0)

# Regression trigger: the audit script is standalone and has no repository-package import dependency.

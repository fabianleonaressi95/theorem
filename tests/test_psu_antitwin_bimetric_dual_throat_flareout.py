import pytest
from scripts.audits.psu_antitwin_bimetric_dual_throat_flareout import (
    dual_throat_flareout,
)


@pytest.mark.parametrize("sample",[
    (1.7,0.8,1.2,(0.3,-0.7,0.4,0.2,-0.1),1.1,0.9,0.6,0.8),
    (0.6,2.1,0.7,(1.0,0.2,-0.5,0.8,0.4),0.9,1.3,1.2,0.7),
    (2.4,0.4,1.6,(-0.2,0.9,0.1,-0.3,0.5),1.4,0.6,0.5,1.1),
])
def test_exact_potential_difference_and_product_identities(sample):
    out=dual_throat_flareout(*sample)
    assert out["delta_g_identity_residual"] == pytest.approx(0.0,abs=1e-12)
    assert out["delta_f_identity_residual"] == pytest.approx(0.0,abs=1e-12)
    assert out["P_f_equals_P_g_over_xomega_squared_residual"] == pytest.approx(0.0,abs=1e-12)
    assert out["product_identity_residual"] == pytest.approx(0.0,abs=1e-12)
    assert out["flareout_product"] <= 1e-12
    assert not out["strict_simultaneous_flareout_possible"]


def test_degenerate_cases_have_zero_product():
    # x_t=x_l forces both potential differences and both accelerations to zero.
    out=dual_throat_flareout(1.0,1.0,1.3,(0.2,0.4,-0.1,0.7,0.3),1.0,1.0,0.8,0.9)
    assert out["R_g_second_derivative"] == pytest.approx(0.0,abs=1e-12)
    assert out["R_f_second_derivative"] == pytest.approx(0.0,abs=1e-12)
    assert out["flareout_product"] == pytest.approx(0.0,abs=1e-12)


def test_positive_branch_is_enforced():
    with pytest.raises(ValueError):
        dual_throat_flareout(1.0,-1.0,1.0,(0,0,0,0,0),1.0,1.0,1.0,1.0)

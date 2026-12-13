import numpy as np
from scripts.audit_kerr_separated_psu_operator import audit, delta, radial_potential

def test_kerr_separated_operator_limits_and_symmetries():
    a=audit()
    assert a["checks"]["Schwarzschild_limit_residual"] < 1e-12
    assert a["checks"]["spin_reversal_residual"] < 1e-12
    assert a["checks"]["static_m0_potential_residual"] < 1e-12

def test_kerr_delta_horizons_and_extremality():
    assert np.isclose(delta(2.0,1.0,0.0),0.0)
    assert np.isclose(delta(1.0,1.0,1.0),0.0)
    assert np.isclose(delta(3.0,1.0,0.5),3.25)

def test_radial_potential_rejects_horizon():
    try:
        radial_potential(2.0,1.0,0.0,0.1,1,2.0)
    except ValueError:
        pass
    else:
        raise AssertionError("horizon singularity must be explicit")

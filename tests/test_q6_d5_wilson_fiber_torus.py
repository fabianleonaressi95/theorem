import math
import numpy as np

from src.rgs_q6_d5_wilson_fiber_torus import (
    _active_sobol_dimension,
    _wilson_log_scale,
    smith_torus_parameterization,
)


def test_smith_torus_parameterization_and_active_dimension():
    # L={(2a,0,0)} gives one Z/2 component and two free torus coordinates.
    data = smith_torus_parameterization([[2, 0, 0]])
    assert data["invariants"] == [2]
    assert data["torus_dimension"] == 2
    assert _active_sobol_dimension(data["invariants"], data["torus_dimension"]) == 3


def test_unit_smith_factors_do_not_consume_sobol_dimensions():
    assert _active_sobol_dimension([1] * 124, 68) == 68
    assert _active_sobol_dimension([1, 2, 1, 3], 2) == 4


def test_log_scale_factorization():
    beta = 2.0
    scale = _wilson_log_scale(beta, 192)
    log_i0 = beta + math.log(0.308508322553671)
    assert math.isclose(scale, 192 * (beta - log_i0), rel_tol=0, abs_tol=1e-12)
    assert np.isfinite(scale)

from src.rgs_q6_d5_wilson_fiber_torus import _scaled_vacuum_log_lower_bound


def test_zero_class_has_exact_vacuum_lower_bound_in_scaled_integral():
    # W_eff([0]) >= 1, hence the scaled Haar integral is >= ive(0,beta)^E.
    beta = 2.0
    expected = 192 * math.log(0.308508322553671)
    assert math.isclose(_scaled_vacuum_log_lower_bound(beta, 192), expected,
                        rel_tol=0, abs_tol=1e-12)

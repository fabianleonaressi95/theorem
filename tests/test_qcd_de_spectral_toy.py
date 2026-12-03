import numpy as np
import pytest

from models.qcd_de_spectral_toy import (
    analytic_delta_gamma,
    cycle_laplacian,
    delta_one_loop_proxy,
    finite_difference_rate,
    heat_trace,
    hubble_from_scale_factor,
    nonzero_spectrum,
    one_loop_proxy,
)


@pytest.mark.parametrize("n", [3, 4, 8, 16])
def test_cycle_has_one_constant_zero_mode_and_n_minus_one_positive_modes(n):
    eigenvalues = np.linalg.eigvalsh(cycle_laplacian(n, 2.3))
    assert np.count_nonzero(np.abs(eigenvalues) < 1e-10) == 1
    assert np.all(eigenvalues[eigenvalues > 1e-10] > 0)
    assert len(nonzero_spectrum(n, 2.3)) == n - 1


@pytest.mark.parametrize("n", [3, 4, 7, 12])
def test_log_pseudodeterminant_scaling_identity(n):
    a0, a1 = 1.7, 2.4
    observed = delta_one_loop_proxy(n, a0, a1, mu=0.37)
    expected = analytic_delta_gamma(n, a0, a1)
    assert observed == pytest.approx(expected, rel=2e-11, abs=2e-11)


def test_one_loop_proxy_is_dimensionless_and_mu_cancels_in_difference():
    n, a0, a1 = 9, 1.2, 1.8
    d1 = delta_one_loop_proxy(n, a0, a1, mu=0.1)
    d2 = delta_one_loop_proxy(n, a0, a1, mu=7.0)
    assert d1 == pytest.approx(d2, abs=1e-11)


def test_log_determinant_rate_is_minus_n_minus_one_times_logarithmic_hubble():
    n, a0, a1, dt = 10, 1.0, 1.03, 0.2
    rate = finite_difference_rate(n, a0, a1, dt)
    H_log = hubble_from_scale_factor(a0, a1, dt)
    assert rate == pytest.approx(-(n - 1) * H_log, rel=2e-11)


def test_heat_trace_includes_exactly_one_zero_mode():
    n, a = 11, 3.0
    assert heat_trace(n, a, 0.0) == pytest.approx(float(n))
    assert heat_trace(n, a, 1e6) == pytest.approx(1.0, abs=1e-10)


@pytest.mark.parametrize(
    "args",
    [(2, 1.0), (4, 0.0), (4, -1.0), (4, np.nan)],
)
def test_invalid_cycle_parameters_are_rejected(args):
    with pytest.raises(ValueError):
        cycle_laplacian(*args)


def test_invalid_mu_and_time_step_are_rejected():
    with pytest.raises(ValueError):
        one_loop_proxy(5, 1.0, mu=0.0)
    with pytest.raises(ValueError):
        finite_difference_rate(5, 1.0, 1.1, 0.0)

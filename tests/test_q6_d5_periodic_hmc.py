import math
import numpy as np
from scipy.special import ive

from src.rgs_q6_d5_periodic_hmc import (
    periodic_hmc, potential_and_gradient, thermodynamic_integration,
    torus_geometry, replica_exchange_thermodynamic_integration,
)


def test_torus_metric_is_positive_definite_and_gradient_is_analytic():
    t = np.array([[1], [1]], dtype=int)
    _, gram, _, _ = torus_geometry(t)
    assert gram[0, 0] == 2
    x = np.array([0.37])
    u, grad = potential_and_gradient(x, t, 0.8)
    eps = 1e-6
    up = potential_and_gradient(x + eps, t, 0.8)[0]
    um = potential_and_gradient(x - eps, t, 0.8)[0]
    assert math.isclose(grad[0], (up - um) / (2 * eps), rel_tol=1e-7, abs_tol=1e-8)
    assert u >= 0


def test_hmc_samples_toy_two_edge_model_against_exact_skellam_bessel_ratio():
    # T=(1,1)^T: sum cos(T theta)=2 cos(theta), so E[cos(theta)]=I1(2b)/I0(2b).
    beta = 0.7
    result = periodic_hmc(
        np.array([[1], [1]], dtype=int), beta,
        samples=16000, burnin=3000, step_size=0.16,
        leapfrog_steps=7, seed=441,
    )
    estimate = 0.5 * (result["observable_mean"] + 2.0)
    exact = float(ive(1, 2 * beta) / ive(0, 2 * beta))
    assert abs(estimate - exact) < 0.035
    assert 0.45 < result["acceptance_rate"] <= 1.0
    assert result["observable_ess"] > 100


def test_ti_runs_and_reports_independent_chain_diagnostics():
    result = thermodynamic_integration(
        np.array([[1], [1]], dtype=int), 0.5,
        grid_points=4, chains=2, samples=500, burnin=200,
        step_size=0.15, leapfrog_steps=6, seed=77,
    )
    assert result["status"] == "EMPIRICAL_MCMC_PILOT_NOT_CERTIFIED"
    assert len(result["beta_grid"]) == 4
    assert all(len(row["acceptance_rates"]) == 2 for row in result["beta_grid"])
    assert np.isfinite(result["log_scaled_integral_trapezoid"])



def test_replica_exchange_ti_respects_exact_lower_bound_on_toy_torus():
    result = replica_exchange_thermodynamic_integration(
        np.array([[1], [1]], dtype=int), 0.5,
        replicas=9, beta_ladder=[0.0, 0.03, 0.07, 0.12, 0.2, 0.3, 0.4, 0.45, 0.5], chains=4, samples=1600, burnin=400,
        step_size=0.12, leapfrog_steps=6, seed=1907,
    )
    assert result["method"] == "parallel_tempered_periodic_hmc_with_exact_beta0_heatbath"
    assert result["chains"] == 4
    assert len(result["beta_grid"]) == 9
    assert len(result["swap_acceptance_rates_by_gap"]) == 8
    assert result["lower_bound_check"] == "PASS"
    assert result["log_scaled_integral_trapezoid"] >= result["exact_log_lower_bound"]
    assert np.isfinite(result["between_chain_standard_error"])
    assert result["diagnostics"]["minimum_ess"] > 20

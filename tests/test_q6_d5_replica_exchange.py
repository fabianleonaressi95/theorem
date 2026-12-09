import numpy as np
from scipy.special import ive

from src.rgs_q6_d5_replica_exchange import replica_exchange_ti, exact_vacuum_lower_bound_log, ti_lower_bound_gate


def test_replica_exchange_swap_rates_are_bounded_and_ti_is_finite():
    edge_map = np.array([[1], [1]], dtype=int)
    result = replica_exchange_ti(
        edge_map, 0.8, replicas=4, chains=2, sweeps=240, burnin=80,
        step_size=0.15, leapfrog_steps=5, seed=991,
    )
    assert result["status"] == "EMPIRICAL_REPLICA_EXCHANGE_NOT_CERTIFIED"
    assert len(result["beta_grid"]) == 4
    assert len(result["swap_acceptance"]) == 3
    assert all(0.0 <= x["rate"] <= 1.0 for x in result["swap_acceptance"])
    assert all(len(x["per_chain_rate"]) == 2 for x in result["swap_acceptance"])
    assert np.isfinite(result["log_scaled_integral_trapezoid"])
    assert all(x["minimum_chain_ess"] >= 1.0 for x in result["beta_grid"])
    assert result["round_trips"]["total"] >= 0
    assert len(result["round_trips"]["per_chain_per_walker"]) == 2
    assert np.isfinite(result["log_scaled_integral_trapezoid"])
    assert all(x["minimum_chain_ess"] >= 1.0 for x in result["beta_grid"])


def test_replica_exchange_toy_observable_trends_toward_aligned_limit():
    edge_map = np.array([[1], [1]], dtype=int)
    result = replica_exchange_ti(
        edge_map, 1.2, replicas=5, chains=3, sweeps=700, burnin=200,
        step_size=0.14, leapfrog_steps=6, seed=1122,
    )
    means = [row["observable_mean"] for row in result["beta_grid"]]
    # Observable is 2*cos(theta)-2; its expectation increases with beta.
    assert all(b >= a - 0.25 for a, b in zip(means, means[1:]))
    exact = float(2.0 * (ive(1, 2.4) / ive(0, 2.4)) - 2.0)
    assert abs(means[-1] - exact) < 0.30



def test_exact_vacuum_lower_bound_gate_rejects_underestimate():
    lower = exact_vacuum_lower_bound_log(192, 2.0)
    assert abs(lower - (-225.79324)) < 0.01
    rejected = ti_lower_bound_gate(lower - 1.0, edge_count=192, beta=2.0)
    assert rejected["decision"] == "REJECT"
    assert rejected["margin_above_lower_bound"] == -1.0
    accepted = ti_lower_bound_gate(lower + 0.01, edge_count=192, beta=2.0)
    assert accepted["decision"] == "PASS"


def test_power_beta_ladder_is_monotone_and_has_exact_endpoints():
    edge_map = np.array([[1], [1]], dtype=int)
    result = replica_exchange_ti(
        edge_map, 1.0, replicas=5, chains=2, sweeps=12, burnin=4,
        step_size=0.1, leapfrog_steps=2, seed=77, ladder_power=0.7,
    )
    betas = [row["beta"] for row in result["beta_grid"]]
    assert betas[0] == 0.0
    assert betas[-1] == 1.0
    assert all(b > a for a, b in zip(betas, betas[1:]))
    assert betas[-2] > 0.75
    assert result["exact_vacuum_lower_bound"]["log_value"] < 0.0



def test_explicit_beta_grid_is_used_and_validated():
    edge_map = np.array([[1], [1]], dtype=int)
    ladder = [0.0, 0.2, 0.4, 0.55, 0.8, 1.0]
    result = replica_exchange_ti(
        edge_map, 1.0, replicas=len(ladder), chains=2, sweeps=12, burnin=4,
        step_size=0.1, leapfrog_steps=2, seed=78, beta_grid=ladder,
    )
    assert [row["beta"] for row in result["beta_grid"]] == ladder
    assert result["execution"]["ladder_type"] == "explicit"
    assert result["execution"]["beta_grid"] == ladder


def test_explicit_beta_grid_rejects_bad_endpoints_order_and_length():
    import pytest
    edge_map = np.array([[1], [1]], dtype=int)
    common = dict(
        edge_map=edge_map, beta_max=1.0, replicas=4, chains=2, sweeps=8,
        burnin=2, step_size=0.1, leapfrog_steps=2, seed=79,
    )
    for ladder in ([0.1, 0.4, 0.7, 1.0], [0.0, 0.6, 0.5, 1.0], [0.0, 0.3, 0.7]):
        with pytest.raises(ValueError):
            replica_exchange_ti(**common, beta_grid=ladder)


def test_ti_chain_dispersion_and_beta_grid_sensitivity_are_reported():
    edge_map = np.array([[1], [1]], dtype=int)
    result = replica_exchange_ti(
        edge_map, 0.9, replicas=5, chains=3, sweeps=160, burnin=40,
        step_size=0.12, leapfrog_steps=4, seed=3344,
    )
    chain = result["ti_chain_diagnostics"]
    assert len(chain["chain_log_integral_estimates"]) == 3
    assert np.isclose(
        np.mean(chain["chain_log_integral_estimates"]),
        result["log_scaled_integral_trapezoid"],
        rtol=0.0, atol=1e-10,
    )
    assert chain["sample_standard_deviation"] >= 0.0
    assert chain["standard_error_between_independent_chains"] >= 0.0
    assert "not a certified MCMC" in chain["interpretation"]

    grid = result["beta_grid_sensitivity"]
    assert grid["method"] == "every_other_beta_node_with_endpoint"
    assert grid["coarse_node_count"] == 3
    assert np.isfinite(grid["coarse_log_integral_trapezoid"])
    assert np.isclose(
        grid["coarse_minus_full"],
        grid["coarse_log_integral_trapezoid"] - grid["full_grid_log_integral_trapezoid"],
        rtol=0.0, atol=1e-12,
    )
    assert "not a rigorous" in grid["interpretation"]

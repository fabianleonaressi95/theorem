import numpy as np
from scipy.special import ive

from src.rgs_q6_d5_replica_exchange import replica_exchange_ti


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

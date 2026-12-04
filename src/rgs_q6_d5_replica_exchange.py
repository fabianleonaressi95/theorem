"""Replica-exchange periodic HMC for the Q6-D5 annihilator torus.

This is an exploratory sampler. Replica exchange can improve communication
between coupling levels but does not itself certify equilibration or TI error.
"""
from __future__ import annotations

import math
import numpy as np

from src.rgs_q6_d5_periodic_hmc import periodic_hmc, _autocorrelation_ess


def _observable(theta: np.ndarray, edge_map: np.ndarray) -> float:
    return float(np.cos(edge_map @ theta).sum() - edge_map.shape[0])


def replica_exchange_ti(
    edge_map,
    beta_max: float,
    *,
    replicas: int = 5,
    chains: int = 2,
    sweeps: int = 300,
    burnin: int = 150,
    step_size: float = 0.04,
    leapfrog_steps: int = 5,
    seed: int = 20261204,
):
    """Run independent replica ladders and estimate TI on their beta grid.

    Each replica receives two HMC transitions per sweep. Adjacent swaps alternate
    even/odd bonds. The beta ladder is uniform; swap acceptance is exact
    Metropolis-Hastings for exp(beta * observable).
    """
    t = np.asarray(edge_map, dtype=float)
    beta_max = float(beta_max)
    if (t.ndim != 2 or not np.isfinite(t).all() or
            not math.isfinite(beta_max) or beta_max < 0 or
            replicas < 2 or chains < 2 or sweeps < 2 or
            burnin < 0 or burnin >= sweeps):
        raise ValueError("invalid edge map, beta range, replica or chain counts, or sweep lengths")
    betas = np.linspace(0.0, beta_max, replicas)
    all_traces = np.empty((chains, replicas, sweeps - burnin), dtype=float)
    local_accept = np.zeros((chains, replicas), dtype=float)
    swap_attempt = np.zeros(replicas - 1, dtype=int)
    swap_accept = np.zeros(replicas - 1, dtype=int)
    for c in range(chains):
        rng = np.random.default_rng(seed + 1000003 * c)
        states = rng.uniform(-math.pi, math.pi, size=(replicas, t.shape[1]))
        accepted_local = np.zeros(replicas, dtype=int)
        attempted_local = np.zeros(replicas, dtype=int)
        for sweep in range(sweeps):
            for r, beta in enumerate(betas):
                update = periodic_hmc(
                    t, float(beta), samples=2, burnin=0,
                    step_size=step_size, leapfrog_steps=leapfrog_steps,
                    seed=seed + 1000003 * c + 7919 * sweep + 101 * r,
                    initial=states[r],
                )
                states[r] = update["chain"][-1]
                accepted_local[r] += int(round(update["acceptance_rate"] * 2))
                attempted_local[r] += 2
            parity = sweep % 2
            for left in range(parity, replicas - 1, 2):
                right = left + 1
                s_left = _observable(states[left], t)
                s_right = _observable(states[right], t)
                log_ratio = (betas[left] - betas[right]) * (s_right - s_left)
                swap_attempt[left] += 1
                if math.log(rng.uniform()) < min(0.0, float(log_ratio)):
                    states[[left, right]] = states[[right, left]]
                    swap_accept[left] += 1
            if sweep >= burnin:
                for r in range(replicas):
                    all_traces[c, r, sweep - burnin] = _observable(states[r], t)
        local_accept[c] = accepted_local / np.maximum(attempted_local, 1)
    means = all_traces.mean(axis=(0, 2))
    per_chain_means = all_traces.mean(axis=2)
    chain_se = per_chain_means.std(axis=0, ddof=1) / math.sqrt(chains)
    ess = np.array([
        min(_autocorrelation_ess(all_traces[c, r]) for c in range(chains))
        for r in range(replicas)
    ])
    log_i = float(np.sum(0.5 * (means[:-1] + means[1:]) * np.diff(betas)))
    return {
        "audit": "Q6_D5_REPLICA_EXCHANGE_TI_PILOT_V1",
        "status": "EMPIRICAL_REPLICA_EXCHANGE_NOT_CERTIFIED",
        "beta_grid": [
            {
                "beta": float(betas[r]),
                "observable_mean": float(means[r]),
                "between_chain_se": float(chain_se[r]),
                "minimum_chain_ess": float(ess[r]),
                "local_hmc_acceptance": [float(x) for x in local_accept[:, r]],
            }
            for r in range(replicas)
        ],
        "swap_acceptance": [
            {
                "bond": [int(i), int(i + 1)],
                "accepted": int(swap_accept[i]),
                "attempted": int(swap_attempt[i]),
                "rate": float(swap_accept[i] / swap_attempt[i]) if swap_attempt[i] else 0.0,
            }
            for i in range(replicas - 1)
        ],
        "log_scaled_integral_trapezoid": log_i,
        "execution": {
            "replicas": replicas, "chains": chains, "sweeps": sweeps,
            "burnin": burnin, "step_size": step_size,
            "leapfrog_steps": leapfrog_steps, "seed": seed,
        },
        "scope": {
            "exact": [
                "adjacent-swap Metropolis ratio for the specified product target",
                "thermodynamic-integration derivative identity",
            ],
            "empirical": [
                "replica communication", "HMC acceptance", "ESS",
                "between-chain dispersion", "trapezoidal TI estimate",
            ],
            "not_claimed": [
                "rigorous mixing-time bound", "certified MCMC error",
                "certified TI quadrature error", "complete Wilson fibre sum evaluation",
            ],
        },
    }

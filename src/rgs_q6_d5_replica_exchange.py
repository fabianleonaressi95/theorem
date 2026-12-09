"""Replica-exchange periodic HMC for the Q6-D5 annihilator torus.

This is an exploratory sampler. Replica exchange can improve communication
between coupling levels but does not itself certify equilibration or TI error.
"""
from __future__ import annotations

import math
import numpy as np
from scipy.special import ive

from src.rgs_q6_d5_periodic_hmc import torus_geometry, _hmc_transition, _autocorrelation_ess


def exact_vacuum_lower_bound_log(edge_count: int, beta: float) -> float:
    """Exact log lower bound for the scaled vacuum integral."""
    if not isinstance(edge_count, int) or edge_count < 1:
        raise ValueError("edge_count must be a positive integer")
    if not math.isfinite(beta) or beta < 0:
        raise ValueError("beta must be finite and nonnegative")
    return float(edge_count * math.log(float(ive(0, beta))))


def ti_lower_bound_gate(log_estimate: float, edge_count: int, beta: float,
                        tolerance: float = 1e-8) -> dict:
    """Reject an empirical TI estimate that violates the exact vacuum bound."""
    if not math.isfinite(log_estimate) or not math.isfinite(tolerance) or tolerance < 0:
        raise ValueError("estimate and tolerance must be finite; tolerance nonnegative")
    lower = exact_vacuum_lower_bound_log(edge_count, beta)
    passed = log_estimate >= lower - tolerance
    return {
        "name": "exact_vacuum_lower_bound",
        "decision": "PASS" if passed else "REJECT",
        "estimate_log_value": float(log_estimate),
        "lower_bound_log_value": lower,
        "margin_above_lower_bound": float(log_estimate - lower),
        "tolerance": float(tolerance),
        "reason": (
            "estimate respects the exact vacuum lower bound"
            if passed else
            "TI estimate lies below an exact lower bound and is scientifically inadmissible"
        ),
    }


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
    ladder_power: float = 1.0,
    trajectory_length: float = 1.0,
    beta_grid: np.ndarray | None = None,
):
    """Run independent replica ladders and estimate TI on their beta grid.

    Each slot receives two HMC transitions per sweep. Adjacent swaps alternate
    even/odd bonds. Walker labels follow configurations through swaps, allowing
    explicit cold->hot->cold round-trip counts.
    """
    t = np.asarray(edge_map, dtype=float)
    beta_max = float(beta_max)
    if (
        t.ndim != 2 or t.shape[0] < 1 or t.shape[1] < 1
        or not np.isfinite(t).all()
        or not math.isfinite(beta_max) or beta_max < 0
        or not isinstance(replicas, int) or replicas < 2
        or not isinstance(chains, int) or chains < 2
        or not isinstance(sweeps, int) or sweeps < 2
        or not isinstance(burnin, int) or burnin < 0 or burnin >= sweeps
        or not math.isfinite(step_size) or step_size <= 0
        or not math.isfinite(ladder_power) or ladder_power <= 0
        or not math.isfinite(trajectory_length) or trajectory_length <= 0
        or not isinstance(leapfrog_steps, int) or leapfrog_steps < 1
    ):
        raise ValueError("invalid edge map, beta range, replica/chain counts, or HMC parameters")

    if beta_grid is None:
        ladder_coordinate = np.linspace(0.0, 1.0, replicas)
        betas = beta_max * np.power(ladder_coordinate, ladder_power)
        ladder_type = "power"
    else:
        betas = np.asarray(beta_grid, dtype=float)
        if (
            betas.shape != (replicas,)
            or not np.isfinite(betas).all()
            or not np.isclose(betas[0], 0.0, rtol=0.0, atol=1e-12)
            or not np.isclose(betas[-1], beta_max, rtol=0.0, atol=1e-12)
            or np.any(np.diff(betas) <= 0.0)
        ):
            raise ValueError("beta_grid must be finite, strictly increasing, length=replicas, and span [0, beta_max]")
        betas = betas.copy()
        betas[0], betas[-1] = 0.0, beta_max
        ladder_type = "explicit"
    effective_leapfrog_steps = max(int(leapfrog_steps), int(math.ceil(trajectory_length / step_size)))
    _, gram, chol, gram_inverse = torus_geometry(t)
    kept = sweeps - burnin
    all_traces = np.empty((chains, replicas, kept), dtype=float)
    local_accept = np.zeros((chains, replicas), dtype=float)
    attempted_count = np.zeros((chains, replicas), dtype=int)
    swap_attempt = np.zeros((chains, replicas - 1), dtype=int)
    swap_accept = np.zeros((chains, replicas - 1), dtype=int)
    round_trips = np.zeros((chains, replicas), dtype=int)
    displacement_sum = np.zeros((chains, replicas), dtype=float)
    action_jump_sum = np.zeros((chains, replicas), dtype=float)
    energy_error_sum = np.zeros((chains, replicas), dtype=float)

    for c in range(chains):
        rng = np.random.default_rng(seed + 1000003 * c)
        states = rng.uniform(-math.pi, math.pi, size=(replicas, t.shape[1]))
        walker_ids = np.arange(replicas, dtype=int)
        # 0: has not visited cold; 1: visited cold, waiting for hot;
        # 2: visited hot, waiting to return cold.
        journey = np.zeros(replicas, dtype=np.int8)
        journey[0] = 1
        accepted_local = np.zeros(replicas, dtype=int)
        attempted_local = np.zeros(replicas, dtype=int)

        for sweep in range(sweeps):
            for r, beta in enumerate(betas):
                for _ in range(2):
                    before = states[r].copy()
                    before_action = _observable(before, t)
                    states[r], accepted, abs_delta_h = _hmc_transition(
                        states[r], float(beta), t, chol, gram_inverse,
                        rng, step_size, effective_leapfrog_steps,
                    )
                    delta = states[r] - before
                    delta = (delta + math.pi) % (2 * math.pi) - math.pi
                    displacement_sum[c, r] += math.sqrt(max(0.0, float(delta @ gram @ delta)))
                    action_jump_sum[c, r] += abs(_observable(states[r], t) - before_action)
                    energy_error_sum[c, r] += abs_delta_h
                    accepted_local[r] += int(accepted)
                    attempted_local[r] += 1

            # Alternate even and odd bonds; update the configuration labels
            # together with the configurations themselves.
            parity = sweep % 2
            for left in range(parity, replicas - 1, 2):
                right = left + 1
                s_left = _observable(states[left], t)
                s_right = _observable(states[right], t)
                log_ratio = (betas[left] - betas[right]) * (s_right - s_left)
                swap_attempt[c, left] += 1
                if math.log(rng.uniform()) < min(0.0, float(log_ratio)):
                    states[[left, right]] = states[[right, left]]
                    walker_ids[[left, right]] = walker_ids[[right, left]]
                    swap_accept[c, left] += 1

            for slot, walker in enumerate(walker_ids):
                if journey[walker] == 0 and slot == 0:
                    journey[walker] = 1
                elif journey[walker] == 1 and slot == replicas - 1:
                    journey[walker] = 2
                elif journey[walker] == 2 and slot == 0:
                    round_trips[c, walker] += 1
                    journey[walker] = 1

            if sweep >= burnin:
                for r in range(replicas):
                    all_traces[c, r, sweep - burnin] = _observable(states[r], t)

        local_accept[c] = accepted_local / np.maximum(attempted_local, 1)
        attempted_count[c] = attempted_local

    means = all_traces.mean(axis=(0, 2))
    per_chain_means = all_traces.mean(axis=2)
    chain_se = per_chain_means.std(axis=0, ddof=1) / math.sqrt(chains)
    ess = np.array([
        min(_autocorrelation_ess(all_traces[c, r]) for c in range(chains))
        for r in range(replicas)
    ])
    log_i = float(np.sum(0.5 * (means[:-1] + means[1:]) * np.diff(betas)))
    # Each chain is an independent replica ladder. Integrating its own beta
    # means gives a between-chain diagnostic for the complete TI estimator.
    per_chain_log_i = np.sum(
        0.5 * (per_chain_means[:, :-1] + per_chain_means[:, 1:])
        * np.diff(betas)[None, :],
        axis=1,
    )
    ti_chain_mean = float(np.mean(per_chain_log_i))
    ti_chain_sd = float(np.std(per_chain_log_i, ddof=1))
    ti_chain_se = float(ti_chain_sd / math.sqrt(chains))

    # A nested coarse-grid comparison is a sensitivity diagnostic, not a
    # rigorous quadrature-error bound.
    coarse_indices = np.arange(0, replicas, 2, dtype=int)
    if coarse_indices[-1] != replicas - 1:
        coarse_indices = np.append(coarse_indices, replicas - 1)
    coarse_log_i = float(np.sum(
        0.5 * (means[coarse_indices[:-1]] + means[coarse_indices[1:]])
        * np.diff(betas[coarse_indices])
    ))
    swap_attempt_total = swap_attempt.sum(axis=0)
    swap_accept_total = swap_accept.sum(axis=0)

    return {
        "audit": "Q6_D5_REPLICA_EXCHANGE_TI_PILOT_V2",
        "status": "EMPIRICAL_REPLICA_EXCHANGE_NOT_CERTIFIED",
        "beta_grid": [
            {
                "beta": float(betas[r]),
                "observable_mean": float(means[r]),
                "between_chain_se": float(chain_se[r]),
                "minimum_chain_ess": float(ess[r]),
                "mean_metric_displacement_per_local_update": float(displacement_sum[:, r].sum() / max(1, attempted_count[:, r].sum())),
                "mean_absolute_action_jump_per_local_update": float(action_jump_sum[:, r].sum() / max(1, attempted_count[:, r].sum())),
                "mean_absolute_energy_error_per_local_update": float(energy_error_sum[:, r].sum() / max(1, attempted_count[:, r].sum())),
                "local_hmc_acceptance": [float(x) for x in local_accept[:, r]],
            }
            for r in range(replicas)
        ],
        "swap_acceptance": [
            {
                "bond": [int(i), int(i + 1)],
                "accepted": int(swap_accept_total[i]),
                "attempted": int(swap_attempt_total[i]),
                "rate": float(swap_accept_total[i] / swap_attempt_total[i])
                    if swap_attempt_total[i] else 0.0,
                "per_chain_rate": [
                    float(swap_accept[c, i] / swap_attempt[c, i])
                    if swap_attempt[c, i] else 0.0
                    for c in range(chains)
                ],
            }
            for i in range(replicas - 1)
        ],
        "round_trips": {
            "definition": "labelled configuration completes beta=0 -> beta_max -> beta=0",
            "per_chain_per_walker": round_trips.tolist(),
            "total": int(round_trips.sum()),
            "chains_with_at_least_one": int(np.count_nonzero(round_trips.sum(axis=1))),
        },
        "log_scaled_integral_trapezoid": log_i,
        "ti_chain_diagnostics": {
            "chain_log_integral_estimates": [float(x) for x in per_chain_log_i],
            "mean_log_integral": ti_chain_mean,
            "sample_standard_deviation": ti_chain_sd,
            "standard_error_between_independent_chains": ti_chain_se,
            "independent_chains": chains,
            "interpretation": (
                "empirical between-chain dispersion only; not a certified MCMC "
                "error bound or confidence guarantee"
            ),
        },
        "beta_grid_sensitivity": {
            "method": "every_other_beta_node_with_endpoint",
            "coarse_node_count": int(len(coarse_indices)),
            "coarse_log_integral_trapezoid": coarse_log_i,
            "full_grid_log_integral_trapezoid": log_i,
            "coarse_minus_full": float(coarse_log_i - log_i),
            "interpretation": (
                "empirical grid-sensitivity diagnostic only; not a rigorous "
                "thermodynamic-integration quadrature-error bound"
            ),
        },
        "exact_vacuum_lower_bound": {
            "log_value": exact_vacuum_lower_bound_log(t.shape[0], beta_max),
            "formula": "edge_count * log(exp(-beta_max) * I_0(beta_max))",
            "edge_count": int(t.shape[0]),
            "beta_max": beta_max,
        },
        "diagnostics": {
            "minimum_ess": float(np.min(ess)),
            "minimum_hmc_acceptance": float(np.min(local_accept)),
            "minimum_swap_acceptance": float(np.min(swap_accept_total / np.maximum(1, swap_attempt_total))),
            "mean_metric_displacement": float(displacement_sum.sum() / max(1, attempted_count.sum())),
            "mean_absolute_action_jump": float(action_jump_sum.sum() / max(1, attempted_count.sum())),
            "mean_absolute_energy_error": float(energy_error_sum.sum() / max(1, attempted_count.sum())),
            "effective_leapfrog_steps": int(effective_leapfrog_steps),
            "effective_trajectory_length": float(step_size * effective_leapfrog_steps),
            "metric_condition_number": float(np.linalg.cond(gram)),
        },
        "execution": {
            "replicas": replicas, "chains": chains, "sweeps": sweeps,
            "burnin": burnin,
            "leapfrog_steps_requested": leapfrog_steps,
            "leapfrog_steps_effective": effective_leapfrog_steps,
            "step_size": step_size,
            "trajectory_length_effective": step_size * effective_leapfrog_steps,
            "seed": seed, "ladder_power": ladder_power,
            "ladder_type": ladder_type, "beta_grid": [float(x) for x in betas],
        },
        "scope": {
            "exact": [
                "adjacent-swap Metropolis ratio for the specified product target",
                "thermodynamic-integration derivative identity",
            ],
            "empirical": [
                "replica round trips and swap communication", "HMC acceptance",
                "ESS", "between-chain dispersion", "trapezoidal TI estimate",
            ],
            "not_claimed": [
                "rigorous mixing-time bound", "certified MCMC error",
                "certified TI quadrature error", "complete Wilson fibre sum evaluation",
            ],
        },
    }

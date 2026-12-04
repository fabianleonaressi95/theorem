"""Periodic HMC and thermodynamic-integration pilot for integer tori.

This module supplies empirical MCMC diagnostics, not certified integration
bounds. Coordinates are theta in T^d, edge phases are T @ theta (mod 2pi),
and the local quadratic metric is G = T.T @ T.
"""
from __future__ import annotations

import math
import numpy as np


def torus_geometry(edge_map):
    """Return the integer edge map and its exact-integer Gram metric as floats."""
    t = np.asarray(edge_map)
    if t.ndim != 2 or not np.all(np.isfinite(t)) or not np.all(t == np.rint(t)):
        raise ValueError("edge_map must be a finite integer matrix")
    t = t.astype(np.float64)
    if np.linalg.matrix_rank(t) != t.shape[1]:
        raise ValueError("edge_map must have full column rank")
    gram = t.T @ t
    chol = np.linalg.cholesky(gram)
    gram_inverse = np.linalg.inv(gram)
    if not np.isfinite(gram_inverse).all():
        raise ArithmeticError("non-finite inverse of the torus mass metric")
    return t, gram, chol, gram_inverse


def potential_and_gradient(theta, edge_map, beta):
    """U=beta*(E-sum cos(T theta)) and its exact analytic gradient."""
    t = np.asarray(edge_map, dtype=float)
    theta = np.asarray(theta, dtype=float)
    phases = t @ theta
    potential = float(beta * (t.shape[0] - np.cos(phases).sum()))
    gradient = float(beta) * (t.T @ np.sin(phases))
    return potential, gradient


def _autocorrelation_ess(values):
    """Conservative initial-positive-sequence ESS estimate for one scalar trace."""
    x = np.asarray(values, dtype=float)
    n = x.size
    if n < 4 or not np.isfinite(x).all():
        return float("nan")
    x = x - x.mean()
    variance = float(x @ x / n)
    if variance <= 0:
        return float(n)
    size = 1 << (2 * n - 1).bit_length()
    spectrum = np.fft.rfft(x, n=size)
    acov = np.fft.irfft(spectrum * spectrum.conjugate(), n=size)[:n]
    acov /= np.arange(n, 0, -1)
    rho = acov / acov[0]
    tau = 1.0
    # Geyer-style paired positive sequence; stop at first nonpositive pair.
    for lag in range(1, n - 1, 2):
        pair = float(rho[lag] + rho[lag + 1])
        if pair <= 0:
            break
        tau += 2.0 * pair
    return float(min(n, max(1.0, n / tau)))


def periodic_hmc(
    edge_map, beta, *, samples=500, burnin=300, step_size=0.08,
    leapfrog_steps=8, seed=20261204, initial=None,
):
    """Run fixed-step HMC with mass matrix G=T.T@T on a periodic torus."""
    t, gram, chol, gram_inverse = torus_geometry(edge_map)
    beta = float(beta)
    if not math.isfinite(beta) or beta < 0:
        raise ValueError("beta must be finite and nonnegative")
    if samples < 2 or burnin < 0 or step_size <= 0 or leapfrog_steps < 1:
        raise ValueError("invalid HMC run lengths or integrator parameters")
    rng = np.random.default_rng(seed)
    dim = t.shape[1]
    theta = (rng.uniform(-math.pi, math.pi, dim) if initial is None
             else np.asarray(initial, dtype=float).copy())
    if theta.shape != (dim,):
        raise ValueError("initial must have one coordinate per torus dimension")
    theta = (theta + math.pi) % (2 * math.pi) - math.pi

    def kinetic(momentum):
        return 0.5 * float(momentum @ gram_inverse @ momentum)

    def trajectory(position):
        momentum = chol @ rng.normal(size=dim)
        old_position = position.copy()
        old_momentum = momentum.copy()
        old_u, old_grad = potential_and_gradient(old_position, t, beta)
        old_h = old_u + kinetic(old_momentum)
        momentum -= 0.5 * step_size * old_grad
        position = old_position.copy()
        grad = old_grad
        for leap in range(leapfrog_steps):
            position = (position + step_size * (gram_inverse @ momentum) + math.pi) % (2 * math.pi) - math.pi
            new_u, grad = potential_and_gradient(position, t, beta)
            if leap != leapfrog_steps - 1:
                momentum -= step_size * grad
        momentum -= 0.5 * step_size * grad
        momentum = -momentum
        new_h = new_u + kinetic(momentum)
        delta = new_h - old_h
        accept = math.log(rng.uniform()) < min(0.0, -delta)
        return (position if accept else old_position), accept, delta

    retained = []
    accepted = 0
    energy_errors = []
    total = burnin + samples
    for iteration in range(total):
        theta, accept, delta = trajectory(theta)
        accepted += int(accept)
        if iteration >= burnin:
            retained.append(theta.copy())
            energy_errors.append(delta)
    chain = np.asarray(retained)
    phases = chain @ t.T
    observable = np.cos(phases).sum(axis=1) - t.shape[0]
    return {
        "chain": chain,
        "observable": observable,
        "observable_mean": float(observable.mean()),
        "observable_ess": _autocorrelation_ess(observable),
        "acceptance_rate": accepted / total,
        "mean_abs_energy_error": float(np.mean(np.abs(energy_errors))),
        "max_abs_energy_error": float(np.max(np.abs(energy_errors))),
        "final_position": theta,
        "mass_metric_condition_number": float(np.linalg.cond(gram)),
        "samples": samples,
        "burnin": burnin,
        "step_size": float(step_size),
        "leapfrog_steps": int(leapfrog_steps),
        "beta": beta,
    }


def thermodynamic_integration(
    edge_map, beta_max, *, grid_points=9, chains=4, samples=500,
    burnin=300, step_size=0.08, leapfrog_steps=8, seed=20261204,
):
    """Empirical trapezoidal TI for log integral of exp(beta*(sum cos-E))."""
    t = np.asarray(edge_map, dtype=float)
    beta_max = float(beta_max)
    if t.ndim != 2 or not math.isfinite(beta_max) or beta_max < 0 or grid_points < 2 or chains < 2:
        raise ValueError("need a matrix edge_map, finite beta_max >= 0, >=2 grid points and >=2 chains")
    grid = np.linspace(0.0, beta_max, int(grid_points))
    rows = []
    for i, beta in enumerate(grid):
        runs = []
        for chain_id in range(chains):
            runs.append(periodic_hmc(
                t, beta, samples=samples, burnin=burnin,
                step_size=step_size, leapfrog_steps=leapfrog_steps,
                seed=seed + 1009 * i + chain_id,
            ))
        means = np.array([run["observable_mean"] for run in runs])
        ess = np.array([run["observable_ess"] for run in runs])
        rows.append({
            "beta": float(beta),
            "observable_mean": float(means.mean()),
            "between_chain_se": float(means.std(ddof=1) / math.sqrt(chains)),
            "minimum_chain_ess": float(np.nanmin(ess)),
            "acceptance_rates": [run["acceptance_rate"] for run in runs],
            "metric_condition_number": runs[0]["mass_metric_condition_number"],
            "mean_abs_energy_errors": [run["mean_abs_energy_error"] for run in runs],
        })
    means = np.array([row["observable_mean"] for row in rows])
    log_integral = float(np.sum(0.5 * (means[:-1] + means[1:]) * np.diff(grid)))
    return {
        "audit": "Q6_D5_PERIODIC_HMC_THERMODYNAMIC_INTEGRATION_PILOT_V1",
        "beta_grid": rows,
        "log_scaled_integral_trapezoid": log_integral,
        "quadrature": "trapezoidal; grid-refinement not yet established",
        "status": "EMPIRICAL_MCMC_PILOT_NOT_CERTIFIED",
        "scope": {
            "exact": ["analytic potential gradient", "positive-definite mass metric for full-column-rank edge map"],
            "empirical": ["HMC acceptance", "energy errors", "ESS estimates", "between-chain dispersion", "thermodynamic-integral estimate"],
            "not_claimed": ["rigorous mixing bound", "certified MCMC error", "certified TI quadrature error", "complete Wilson fibre sum evaluation"],
        },
    }



def _hmc_transition(theta, beta, edge_map, chol, gram_inverse, rng,
                   step_size, leapfrog_steps):
    """One reversible HMC transition; returns position, acceptance, |dH|."""
    momentum = chol @ rng.normal(size=theta.size)
    old_position = theta.copy()
    old_momentum = momentum.copy()
    old_u, old_grad = potential_and_gradient(old_position, edge_map, beta)
    old_h = old_u + 0.5 * float(old_momentum @ gram_inverse @ old_momentum)
    momentum -= 0.5 * step_size * old_grad
    position = old_position.copy()
    grad = old_grad
    for leap in range(leapfrog_steps):
        position = (position + step_size * (gram_inverse @ momentum) + math.pi) % (2 * math.pi) - math.pi
        new_u, grad = potential_and_gradient(position, edge_map, beta)
        if leap != leapfrog_steps - 1:
            momentum -= step_size * grad
    momentum -= 0.5 * step_size * grad
    momentum = -momentum
    new_h = new_u + 0.5 * float(momentum @ gram_inverse @ momentum)
    delta = new_h - old_h
    accept = math.log(rng.uniform()) < min(0.0, -delta)
    return (position if accept else old_position), accept, abs(float(delta))


def replica_exchange_thermodynamic_integration(
    edge_map, beta_max, *, replicas=7, chains=4, samples=500, burnin=500,
    step_size=0.04, leapfrog_steps=8, seed=20261204, beta_ladder=None,
):
    """Parallel-tempered HMC on independent beta ladders, with TI and guard.

    replicas is the number of temperatures in each ladder; chains is the
    number of independently seeded ladders. Adjacent configurations exchange
    with the exact Metropolis ratio. Estimates are empirical, not certified.
    """
    from scipy.special import ive

    t, gram, chol, gram_inverse = torus_geometry(edge_map)
    beta_max = float(beta_max)
    if (not math.isfinite(beta_max) or beta_max < 0 or replicas < 2
            or chains < 2 or samples < 4 or burnin < 0 or step_size <= 0
            or leapfrog_steps < 1):
        raise ValueError("invalid replica-exchange HMC parameters")
    if beta_ladder is None:
        betas = np.linspace(0.0, beta_max, int(replicas))
    else:
        betas = np.asarray(beta_ladder, dtype=float)
        if (betas.ndim != 1 or betas.size < 2 or not np.isfinite(betas).all()
                or abs(float(betas[0])) > 1e-12
                or abs(float(betas[-1]) - beta_max) > 1e-12
                or np.any(np.diff(betas) <= 0)):
            raise ValueError("beta_ladder must increase strictly from 0 to beta_max")
        replicas = int(betas.size)
    rngs = [[np.random.default_rng(seed + 104729 * c + 1009 * r)
             for r in range(replicas)] for c in range(chains)]
    positions = [[rng.uniform(-math.pi, math.pi, t.shape[1]) for rng in row]
                 for row in rngs]
    retained = np.empty((chains, replicas, samples), dtype=float)
    hmc_accept = np.zeros((chains, replicas), dtype=np.int64)
    swap_accept = np.zeros((chains, replicas - 1), dtype=np.int64)
    swap_total = np.zeros((chains, replicas - 1), dtype=np.int64)
    total = burnin + samples

    def action(theta):
        return float(np.cos(t @ theta).sum() - t.shape[0])

    for sweep in range(total):
        for c in range(chains):
            for j, beta in enumerate(betas):
                if j == 0:
                    # At beta=0 the target is exactly Haar-uniform: refresh
                    # the hot replica directly instead of diffusing by HMC.
                    positions[c][j] = rngs[c][j].uniform(-math.pi, math.pi, t.shape[1])
                    hmc_accept[c, j] += 1
                else:
                    positions[c][j], accepted, _ = _hmc_transition(
                        positions[c][j], float(beta), t, chol, gram_inverse,
                        rngs[c][j], step_size, leapfrog_steps,
                    )
                    hmc_accept[c, j] += int(accepted)
            parity = sweep % 2
            for j in range(parity, replicas - 1, 2):
                left_action = action(positions[c][j])
                right_action = action(positions[c][j + 1])
                log_ratio = (betas[j] - betas[j + 1]) * (right_action - left_action)
                swap_total[c, j] += 1
                if math.log(rngs[c][j].uniform()) < min(0.0, float(log_ratio)):
                    positions[c][j], positions[c][j + 1] = positions[c][j + 1], positions[c][j]
                    swap_accept[c, j] += 1
            if sweep >= burnin:
                retained[c, :, sweep - burnin] = [action(x) for x in positions[c]]

    chain_means = retained.mean(axis=2)
    beta_means = chain_means.mean(axis=0)
    beta_ess = np.asarray([
        min(_autocorrelation_ess(retained[c, j]) for c in range(chains))
        for j in range(replicas)
    ])
    chain_log_integrals = np.asarray([
        np.sum(0.5 * (m[:-1] + m[1:]) * np.diff(betas))
        for m in chain_means
    ])
    log_integral = float(chain_log_integrals.mean())
    between_chain_se = float(chain_log_integrals.std(ddof=1) / math.sqrt(chains))
    lower_bound = float(t.shape[0] * math.log(float(ive(0, beta_max))))
    violation = log_integral < lower_bound - 1e-10
    hmc_rates = hmc_accept / total
    swap_rates = swap_accept / np.maximum(1, swap_total)
    return {
        "audit": "Q6_D5_REPLICA_EXCHANGE_TI_PILOT_V1",
        "method": "parallel_tempered_periodic_hmc_with_exact_beta0_heatbath",
        "chains": int(chains),
        "replicas_per_chain": int(replicas),
        "beta_grid": [
            {
                "beta": float(betas[j]),
                "observable_mean": float(beta_means[j]),
                "minimum_chain_ess": float(beta_ess[j]),
                "local_update_acceptance_rates": [float(x) for x in hmc_rates[:, j]],
                "beta_zero_heatbath_refresh_rate": 1.0 if j == 0 else None,
            }
            for j in range(replicas)
        ],
        "swap_acceptance_rates_by_gap": [
            [float(x) for x in swap_rates[:, j]] for j in range(replicas - 1)
        ],
        "chain_log_scaled_integrals": [float(x) for x in chain_log_integrals],
        "log_scaled_integral_trapezoid": log_integral,
        "between_chain_standard_error": between_chain_se,
        "exact_log_lower_bound": lower_bound,
        "lower_bound_margin": float(log_integral - lower_bound),
        "lower_bound_check": "FAIL" if violation else "PASS",
        "status": (
            "REJECTED_EXACT_LOWER_BOUND_VIOLATION" if violation
            else "EMPIRICAL_REPLICA_EXCHANGE_PILOT_NOT_CERTIFIED"
        ),
        "quadrature": "trapezoidal over the replica beta ladder; refinement required",
        "diagnostics": {
            "minimum_ess": float(np.min(beta_ess)),
            "minimum_hmc_acceptance": float(np.min(hmc_rates)),
            "minimum_swap_acceptance": float(np.min(swap_rates)),
            "metric_condition_number": float(np.linalg.cond(gram)),
        },
        "scope": {
            "exact": [
                "adjacent-replica Metropolis exchange ratio",
                "thermodynamic-integration derivative identity",
                "independent-edge Bessel lower bound",
            ],
            "empirical": [
                "independent replica-exchange ladders",
                "HMC and swap acceptance",
                "autocorrelation ESS",
                "between-chain dispersion",
                "trapezoidal TI estimate",
            ],
            "not_claimed": [
                "rigorous mixing-time bound",
                "certified MCMC error",
                "certified TI quadrature error",
                "complete Wilson fibre sum evaluation",
            ],
        },
    }

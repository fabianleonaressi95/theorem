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

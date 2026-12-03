"""Finite-cycle spectral toy model for a time-dependent scale factor.

This is a deliberately limited scalar graph-Laplacian experiment.  It tests
what a static instantaneous spectrum can and cannot say about a putative
H-linear vacuum term.  It is NOT a QCD model, a 4D FLRW discretization, or a
renormalized stress tensor.

For an n-cycle representing a circle of circumference a, the nonzero
eigenvalues are (n/a)^2 * 4 sin^2(pi*k/n), k=1,...,n-1.  Thus
pdet(L_a) = n^2 * (n/a)^(2(n-1)) and the dimensionless one-loop proxy
Gamma = 1/2 sum' log(lambda_k/mu^2) obeys
Delta Gamma = -(n-1) log(a_2/a_1).

The derivative dGamma/dt = -(n-1) H is extensive in the number of graph
degrees of freedom.  It is not an energy density and has no QCD scale.
This is a negative-control result against identifying a raw graph
log-determinant derivative with rho_DE ~ H Lambda_QCD^3.
"""
from __future__ import annotations

import numpy as np


def cycle_laplacian(n: int, circumference: float) -> np.ndarray:
    """Return the scalar Laplacian of an equally spaced periodic n-cycle."""
    if not isinstance(n, int) or n < 3:
        raise ValueError("n must be an integer >= 3")
    if not np.isfinite(circumference) or circumference <= 0:
        raise ValueError("circumference must be finite and positive")
    incidence = np.zeros((n, n), dtype=float)
    for edge in range(n):
        incidence[edge, edge] = -1.0
        incidence[(edge + 1) % n, edge] = 1.0
    inverse_length_squared = (n / circumference) ** 2
    return inverse_length_squared * (incidence @ incidence.T)


def nonzero_spectrum(n: int, circumference: float) -> np.ndarray:
    """Return positive eigenvalues, removing the constant zero mode."""
    eigenvalues = np.linalg.eigvalsh(cycle_laplacian(n, circumference))
    scale = max(1.0, float(np.max(np.abs(eigenvalues))))
    positive = eigenvalues[eigenvalues > 1e-12 * scale]
    if positive.size != n - 1:
        raise ArithmeticError("cycle Laplacian must have exactly one zero mode")
    return positive


def log_pseudodeterminant(n: int, circumference: float) -> float:
    """Stable log product of nonzero eigenvalues."""
    return float(np.sum(np.log(nonzero_spectrum(n, circumference))))


def one_loop_proxy(n: int, circumference: float, mu: float = 1.0) -> float:
    """Dimensionless real-scalar proxy Gamma=(1/2) log pdet(L/mu^2)."""
    if not np.isfinite(mu) or mu <= 0:
        raise ValueError("mu must be finite and positive")
    return 0.5 * float(np.sum(
        np.log(nonzero_spectrum(n, circumference) / (mu * mu))
    ))


def delta_one_loop_proxy(
    n: int, a_initial: float, a_final: float, mu: float = 1.0
) -> float:
    """Return Gamma(a_final)-Gamma(a_initial)."""
    return (
        one_loop_proxy(n, a_final, mu)
        - one_loop_proxy(n, a_initial, mu)
    )


def finite_difference_rate(
    n: int, a_initial: float, a_final: float, delta_t: float, mu: float = 1.0
) -> float:
    """Finite-time rate Delta Gamma / Delta t; not an energy density."""
    if not np.isfinite(delta_t) or delta_t <= 0:
        raise ValueError("delta_t must be finite and positive")
    return delta_one_loop_proxy(n, a_initial, a_final, mu) / delta_t


def hubble_from_scale_factor(
    a_initial: float, a_final: float, delta_t: float
) -> float:
    """Logarithmic mean H = Delta(log a)/Delta t."""
    if min(a_initial, a_final, delta_t) <= 0:
        raise ValueError("scale factors and delta_t must be positive")
    return float(np.log(a_final / a_initial) / delta_t)


def heat_trace(n: int, circumference: float, proper_time: float) -> float:
    """Trace exp(-s L), including the constant zero mode."""
    if not np.isfinite(proper_time) or proper_time < 0:
        raise ValueError("proper_time must be finite and nonnegative")
    # Evaluate the known constant mode exactly instead of retaining a
    # floating-point eigenvalue near zero at large proper_time.
    return float(1.0 + np.sum(
        np.exp(-proper_time * nonzero_spectrum(n, circumference))
    ))


def analytic_delta_gamma(n: int, a_initial: float, a_final: float) -> float:
    """Closed-form determinant difference for the periodic cycle."""
    if n < 3 or min(a_initial, a_final) <= 0:
        raise ValueError("n >= 3 and positive scale factors are required")
    return float(-(n - 1) * np.log(a_final / a_initial))

"""Q6 Equivariant Vector-Valued Cellular Sheaf Diffusion & Sheaf-MPNN Prototype.

Extends the degree-0 bridge (PR #1881) to degrees 0, 1, and 2 on Q6^(2) and Q6^(3)
using ``Q6VectorSheaf``. Implements:
- Matrix-free local Chebyshev spectral filter P_K(L_tilde) for K=1,2,3,...
- Certified spectral upper bounds for orthogonal restriction maps:
    * degree 0: lambda_max <= 12  (2 endpoints * degree 6)
    * degree 1: lambda_max <= 32  (12 + 4 edges/square * 5 squares/edge)
    * degree 2 (2-skeleton): lambda_max <= 20
    * degree 2 (3-skeleton): lambda_max <= 44 (20 + 6 faces/cube * 4 cubes/face)
- Chebyshev-Jackson / Chebyshev-series heat-kernel approximation coefficients
  for e^{-t * lambda} on [0, lambda_max].
- Single-layer Sheaf-MPNN propagation prototype (linear spectral filter +
  channel mixing + ReLU). This is a propagation prototype, not a trained
  deep neural network.
"""
from __future__ import annotations

import numpy as np
from src.q6_vector_sheaf import Q6VectorSheaf


def certified_orthogonal_spectral_bound(
    degree: int,
    include_3_cells: bool = True,
) -> float:
    """Return the exact combinatorial Gershgorin/incidence upper bound for orthogonal restrictions."""
    if degree == 0:
        return 12.0
    if degree == 1:
        return 32.0
    if degree == 2:
        return 44.0 if include_3_cells else 20.0
    raise ValueError("degree must be 0, 1, or 2")


def chebyshev_filter_local(
    sheaf: Q6VectorSheaf,
    degree: int,
    x: np.ndarray,
    coefficients: np.ndarray,
    *,
    lambda_max: float,
) -> np.ndarray:
    """Apply sum_{k=0}^K theta_k T_k(2/lambda_max * Delta_deg - I) x locally."""
    theta = np.asarray(coefficients, dtype=float)
    if theta.ndim != 1 or theta.size == 0:
        raise ValueError("coefficients must be a nonempty 1D array")
    if lambda_max <= 0 or not np.isfinite(lambda_max):
        raise ValueError("lambda_max must be finite and positive")

    def scaled(z: np.ndarray) -> np.ndarray:
        return (2.0 / lambda_max) * sheaf.apply_laplacian_local(degree, z) - z

    z0 = np.asarray(x, dtype=float)
    out = theta[0] * z0
    if theta.size == 1:
        return out
    z1 = scaled(z0)
    out = out + theta[1] * z1
    for k in range(2, theta.size):
        z2 = 2.0 * scaled(z1) - z0
        out = out + theta[k] * z2
        z0, z1 = z1, z2
    return out


def chebyshev_filter_global(
    laplacian: np.ndarray,
    x: np.ndarray,
    coefficients: np.ndarray,
    *,
    lambda_max: float,
) -> np.ndarray:
    """Direct global matrix evaluation of the Chebyshev filter (reference)."""
    theta = np.asarray(coefficients, dtype=float)
    n = laplacian.shape[0]
    A = (2.0 / lambda_max) * laplacian - np.eye(n)
    x_flat = np.asarray(x, dtype=float).reshape(-1)
    z0 = x_flat
    out = theta[0] * z0
    if theta.size == 1:
        return out.reshape(np.asarray(x).shape)
    z1 = A @ z0
    out = out + theta[1] * z1
    for k in range(2, theta.size):
        z2 = 2.0 * (A @ z1) - z0
        out = out + theta[k] * z2
        z0, z1 = z1, z2
    return out.reshape(np.asarray(x).shape)


def chebyshev_heat_coefficients(
    t: float,
    K: int,
    lambda_max: float,
    n_quad: int = 256,
) -> np.ndarray:
    """Compute Chebyshev expansion coefficients of exp(-t * lambda) on [0, lambda_max].

    Uses Gauss-Chebyshev quadrature on u in [-1, 1] with lambda = 0.5 * lambda_max * (u + 1).
    """
    j = np.arange(n_quad)
    u = np.cos(np.pi * (j + 0.5) / n_quad)
    lam = 0.5 * lambda_max * (u + 1.0)
    f_vals = np.exp(-t * lam)
    coeffs = np.zeros(K + 1, dtype=float)
    for k in range(K + 1):
        Tk = np.cos(k * np.arccos(u))
        weight = 1.0 / n_quad if k == 0 else 2.0 / n_quad
        coeffs[k] = weight * float(np.sum(f_vals * Tk))
    return coeffs


def sheaf_mpnn_layer(
    sheaf: Q6VectorSheaf,
    degree: int,
    x: np.ndarray,
    theta: np.ndarray,
    *,
    lambda_max: float,
    w_self: np.ndarray | None = None,
    w_filter: np.ndarray | None = None,
    activation: str = "relu",
) -> np.ndarray:
    """Single-layer Q6 Sheaf-MPNN propagation prototype.

    Computes: sigma( x @ w_self.T + P_K(L_tilde)(x) @ w_filter.T ).
    Note: linear channel weights act pointwise on each r-dimensional stalk.
    """
    r = sheaf.rank
    arr = np.asarray(x, dtype=float)
    filtered = chebyshev_filter_local(
        sheaf, degree, arr, theta, lambda_max=lambda_max
    )
    ws = np.eye(r) if w_self is None else np.asarray(w_self, dtype=float)
    wf = np.eye(r) if w_filter is None else np.asarray(w_filter, dtype=float)
    out = arr @ ws.T + filtered @ wf.T
    if activation == "relu":
        return np.maximum(0.0, out)
    if activation == "linear":
        return out
    raise ValueError(f"unsupported activation: {activation}")

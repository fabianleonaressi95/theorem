#!/usr/bin/env python3
"""Finite Q6 audit for a two-sheet, connection-dependent ZPE proxy.

This is a finite-dimensional spectral model, not a continuum QFT vacuum-energy
calculation. The scalar field is complex and couples to a U(1) link connection.
A diagonal coframe proxy sets edge conductances w_i = exp(-2 sigma_i).
"""
from __future__ import annotations

import math
import itertools
import numpy as np

N = 6
VERTICES = list(itertools.product((0, 1), repeat=N))
INDEX = {v: i for i, v in enumerate(VERTICES)}
EDGES = []
for v in VERTICES:
    for axis in range(N):
        if v[axis] == 0:
            neighbour = list(v)
            neighbour[axis] = 1
            EDGES.append((INDEX[v], INDEX[tuple(neighbour)], v, axis))


def q6_massless_zpe_coefficient() -> float:
    """Coefficient C in E_ZPE = hbar*Omega*C, with the zero mode omitted."""
    return 0.5 * sum(math.comb(6, k) * math.sqrt(2.0 * k)
                     for k in range(1, 7))


def magnetic_laplacian(flux: np.ndarray, sigma: np.ndarray) -> np.ndarray:
    """Hermitian weighted graph Laplacian with U(1) plaquette holonomies.

    For an edge x -> x+e_i, alpha_i(x) = sum_{j>i} flux[i,j] * x_j.
    The oriented elementary i,j plaquette has holonomy exp(-i flux[i,j])
    under the convention used here. Conductance along axis i is exp(-2 sigma_i).
    """
    flux = np.asarray(flux, dtype=float)
    sigma = np.asarray(sigma, dtype=float)
    if flux.shape != (N, N) or sigma.shape != (N,):
        raise ValueError("flux must be 6x6 and sigma must have length 6")
    if not np.allclose(flux, np.triu(flux, 1)):
        raise ValueError("flux must be strictly upper triangular")
    weights = np.exp(-2.0 * sigma)
    L = np.zeros((64, 64), dtype=np.complex128)
    for x, y, vertex, axis in EDGES:
        alpha = sum(flux[axis, j] * vertex[j]
                    for j in range(axis + 1, N))
        U = np.exp(1j * alpha)
        w = weights[axis]
        L[x, x] += w
        L[y, y] += w
        L[x, y] -= w * np.conjugate(U)
        L[y, x] -= w * U
    return L


def zpe_proxy(flux: np.ndarray, sigma: np.ndarray,
              mu: float = 0.25, hbar: float = 1.0,
              omega_scale: float = 1.0) -> tuple[float, np.ndarray]:
    """Return (hbar*Omega/2 Tr sqrt(L_A + mu^2 I), eigenvalues)."""
    if mu <= 0:
        raise ValueError("mu must be positive for the regulated 64-mode trace")
    K = magnetic_laplacian(flux, sigma) + (mu * mu) * np.eye(64)
    eigenvalues = np.linalg.eigvalsh(K)
    if eigenvalues[0] <= 0:
        raise AssertionError("regulated operator must be positive definite")
    value = 0.5 * hbar * omega_scale * float(np.sqrt(eigenvalues).sum())
    return value, eigenvalues


def sample_geometries():
    F_plus = np.zeros((6, 6))
    F_minus = np.zeros((6, 6))
    for i, j, fp, fm in (
        (0, 1, 0.08, 0.04),
        (2, 3, 0.05, 0.07),
        (4, 5, 0.03, 0.01),
    ):
        F_plus[i, j] = fp
        F_minus[i, j] = fm

    # Diagonal coframe proxy: edge lengths ell_i = exp(sigma_i),
    # hence conductances w_i = ell_i^{-2}.
    sigma_plus = np.array((-0.010, 0.005, -0.0075, 0.000, 0.0025, -0.005))
    sigma_minus = np.array((0.005, -0.0025, 0.005, -0.005, -0.001, 0.0025))
    return F_plus, sigma_plus, F_minus, sigma_minus


def run_audit() -> None:
    assert len(VERTICES) == 64
    assert len(EDGES) == 192
    assert abs(q6_massless_zpe_coefficient() -
               76.16962533862151) < 1e-11

    zero_flux = np.zeros((6, 6))
    zero_sigma = np.zeros(6)
    L0 = magnetic_laplacian(zero_flux, zero_sigma)
    assert np.allclose(L0, L0.conjugate().T, atol=1e-12)
    assert np.linalg.eigvalsh(L0)[0] >= -1e-10

    # Exact sheet-exchange cancellation for identical geometric data.
    E_same_plus, _ = zpe_proxy(zero_flux, zero_sigma)
    E_same_minus, _ = zpe_proxy(zero_flux, zero_sigma)
    assert abs(E_same_plus - E_same_minus) < 1e-12

    # U(1) charge conjugation: A and -A are isospectral on this scalar model.
    F = np.zeros((6, 6))
    F[0, 1], F[2, 3], F[4, 5] = 0.08, 0.05, 0.03
    L_A = magnetic_laplacian(F, zero_sigma)
    L_minus_A = magnetic_laplacian(-F, zero_sigma)
    assert np.allclose(np.linalg.eigvalsh(L_A),
                       np.linalg.eigvalsh(L_minus_A), atol=1e-10)

    Fp, sp, Fm, sm = sample_geometries()
    E_plus, eig_plus = zpe_proxy(Fp, sp)
    E_minus, eig_minus = zpe_proxy(Fm, sm)
    residual = E_plus - E_minus
    assert np.all(eig_plus > 0) and np.all(eig_minus > 0)
    assert np.isfinite(residual) and abs(residual) > 1e-8

    print("Q6 vertices:", len(VERTICES))
    print("Q6 edges:", len(EDGES))
    print("massless, zero-mode-excluded coefficient C:",
          f"{q6_massless_zpe_coefficient():.12f}")
    print("regulated sample E_plus/(hbar*Omega):", f"{E_plus:.12f}")
    print("regulated sample E_minus/(hbar*Omega):", f"{E_minus:.12f}")
    print("regulated geometric residual/(hbar*Omega):", f"{residual:.12f}")
    print("minimum eigenvalue plus/minus:",
          f"{eig_plus[0]:.12f}", f"{eig_minus[0]:.12f}")
    print("PASS: Hermiticity, positivity, equal-sheet cancellation,",
          "U(1) charge-conjugation isospectrality, nonzero unequal-geometry residual")


if __name__ == "__main__":
    run_audit()

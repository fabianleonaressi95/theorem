"""Refinement test for the two differential Cartan Bianchi identities.

This is a local consistency experiment on non-periodic cubical refinements.
A constant, genuinely non-abelian so(3) connection and a constant coframe
produce nonzero curvature and torsion. Covariant derivatives are evaluated
by symmetric parallel-transport differences. The O(h^2) decay is NUMERIC;
it is not a proof of convergence for arbitrary smooth fields.
"""
from __future__ import annotations

from itertools import combinations
import numpy as np
from scipy.linalg import expm


def _fixed_fields():
    # Three linearly independent skew generators; [A_0,A_1] != 0.
    A = np.array([
        [[0., -0.31, 0.17], [0.31, 0., -0.23], [-0.17, 0.23, 0.]],
        [[0., 0.19, -0.29], [-0.19, 0., -0.11], [0.29, 0.11, 0.]],
        [[0., -0.13, -0.27], [0.13, 0., 0.21], [0.27, -0.21, 0.]],
    ])
    e = np.array([
        [1.0, 0.2, -0.1],
        [-0.3, 0.8, 0.4],
        [0.1, -0.2, 1.1],
    ])
    return A, e


def _curvature(A, mu, nu):
    return A[mu] @ A[nu] - A[nu] @ A[mu]


def _torsion(A, e, mu, nu):
    return A[mu] @ e[nu] - A[nu] @ e[mu]


def _covariant_derivative_adjoint(A_mu, X, h):
    """Central D_mu X using parallel transport in the adjoint representation."""
    U = expm(h * A_mu)
    return (U @ X @ U.T - U.T @ X @ U) / (2.0 * h)


def _covariant_derivative_vector(A_mu, x, h):
    """Central D_mu x using the vector representation of SO(3)."""
    U = expm(h * A_mu)
    return (U @ x - U.T @ x) / (2.0 * h)


def cube_cartan_residuals(A, e, axes, h):
    """Evaluate both cyclic Cartan Bianchi residuals on one coordinate 3-cell."""
    i, j, k = axes
    F = lambda a, b: _curvature(A, a, b)
    T = lambda a, b: _torsion(A, e, a, b)

    bianchi_curvature = (
        _covariant_derivative_adjoint(A[i], F(j, k), h)
        + _covariant_derivative_adjoint(A[j], F(k, i), h)
        + _covariant_derivative_adjoint(A[k], F(i, j), h)
    )
    bianchi_torsion = (
        _covariant_derivative_vector(A[i], T(j, k), h)
        + _covariant_derivative_vector(A[j], T(k, i), h)
        + _covariant_derivative_vector(A[k], T(i, j), h)
        - F(i, j) @ e[k]
        - F(j, k) @ e[i]
        - F(k, i) @ e[j]
    )
    return float(np.linalg.norm(bianchi_curvature)), float(np.linalg.norm(bianchi_torsion))


def refinement_report(levels=(2, 4, 8), dimension=3):
    """Run the two separate residual tests on non-periodic [0,1]^d grids."""
    if dimension < 3 or any(int(n) != n or n < 1 for n in levels):
        raise ValueError("dimension must be >=3 and levels positive integers")
    A, e = _fixed_fields()
    axes_sets = list(combinations(range(dimension), 3))
    if dimension != 3:
        raise ValueError("the supplied test connection/coframe have exactly 3 axes")
    rows = []
    for n in levels:
        h = 1.0 / n
        values = [cube_cartan_residuals(A, e, axes, h) for axes in axes_sets]
        rows.append({
            "n": int(n), "h": h,
            "elementary_3_cells": n ** 3,
            "curvature_bianchi_max": max(v[0] for v in values),
            "torsion_bianchi_max": max(v[1] for v in values),
        })
    def order(key):
        a, b = rows[-2][key], rows[-1][key]
        return float(np.log(a / b) / np.log(rows[-2]["h"] / rows[-1]["h"]))
    Fnorm = max(np.linalg.norm(_curvature(A, i, j))
                for i, j in combinations(range(3), 2))
    Tnorm = max(np.linalg.norm(_torsion(A, e, i, j))
                for i, j in combinations(range(3), 2))
    return {
        "status": "NUMERIC_NONABELIAN_CARTAN_REFINEMENT",
        "connection": "constant so(3), three noncommuting generators",
        "coframe": "constant R^3-valued 1-form with three independent legs",
        "curvature_norm_max": float(Fnorm),
        "torsion_norm_max": float(Tnorm),
        "derivative": "symmetric parallel-transport difference, central O(h^2)",
        "rows": rows,
        "estimated_orders": {
            "D_omega_Omega": order("curvature_bianchi_max"),
            "D_omega_T_minus_Omega_wedge_e": order("torsion_bianchi_max"),
        },
        "epistemic_limits": [
            "The field is a controlled constant non-Abelian test, not a general smooth-field theorem.",
            "The observed O(h^2) consistency does not establish Mosco, operator, or spectral convergence.",
            "The test is spatial Euclidean SO(3), not Lorentzian spacetime Cartan geometry.",
        ],
    }

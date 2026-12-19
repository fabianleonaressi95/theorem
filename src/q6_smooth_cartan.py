"""Smooth non-Abelian Cartan Bianchi consistency under mesh refinement.

Fields are smooth on the non-periodic unit cube. Curvature and torsion are
constructed from first central differences; their covariant derivatives are
then approximated by a second central stencil with a fixed, distinct step
ratio. Distinct stencil scales avoid an accidental exact cancellation of
commuting difference operators in the curvature identity.

Observed residual decay is NUMERIC consistency evidence, not a general
convergence theorem.
"""
from __future__ import annotations

import numpy as np


_J1 = np.array([[0., 0., 0.], [0., 0., -1.], [0., 1., 0.]])
_J2 = np.array([[0., 0., 1.], [0., 0., 0.], [-1., 0., 0.]])
_J3 = np.array([[0., -1., 0.], [1., 0., 0.], [0., 0., 0.]])


def smooth_fields(x):
    """Return omega_mu(x) in so(3) and coframe legs e_mu(x) in R^3."""
    x0, x1, x2 = np.asarray(x, dtype=float)
    A = np.array([
        (0.25 + 0.12*np.sin(2*np.pi*x1))*_J1
        + 0.08*np.cos(2*np.pi*x2)*_J2,
        (0.21 + 0.10*np.cos(2*np.pi*x2))*_J2
        + 0.07*np.sin(2*np.pi*x0)*_J3,
        (0.19 + 0.09*np.sin(2*np.pi*x0))*_J3
        + 0.11*np.cos(2*np.pi*x1)*_J1,
    ])
    e = np.array([
        [1 + 0.10*np.sin(2*np.pi*x0), 0.15*np.cos(2*np.pi*x1),
         0.08*np.sin(2*np.pi*x2)],
        [0.12*np.cos(2*np.pi*x0), 0.90 + 0.08*np.sin(2*np.pi*x1),
         0.13*np.cos(2*np.pi*x2)],
        [0.09*np.sin(2*np.pi*x1), 0.11*np.cos(2*np.pi*x2),
         1.10 + 0.07*np.sin(2*np.pi*x0)],
    ], dtype=float)
    return A, e


def _central(fun, x, axis, step):
    xp = np.asarray(x, dtype=float).copy()
    xm = np.asarray(x, dtype=float).copy()
    xp[axis] += step
    xm[axis] -= step
    return (np.asarray(fun(xp)) - np.asarray(fun(xm))) / (2.0*step)


def curvature(x, mu, nu, inner_h):
    A, _ = smooth_fields(x)
    d_mu_A_nu = _central(lambda y: smooth_fields(y)[0][nu], x, mu, inner_h)
    d_nu_A_mu = _central(lambda y: smooth_fields(y)[0][mu], x, nu, inner_h)
    return d_mu_A_nu - d_nu_A_mu + A[mu] @ A[nu] - A[nu] @ A[mu]


def torsion(x, mu, nu, inner_h):
    A, e = smooth_fields(x)
    d_mu_e_nu = _central(lambda y: smooth_fields(y)[1][nu], x, mu, inner_h)
    d_nu_e_mu = _central(lambda y: smooth_fields(y)[1][mu], x, nu, inner_h)
    return d_mu_e_nu - d_nu_e_mu + A[mu] @ e[nu] - A[nu] @ e[mu]


def cartan_bianchi_residuals(x, h):
    """Return norms of D_omega Omega and D_omega T - Omega wedge e."""
    A, e = smooth_fields(x)
    outer_h = 0.73*h  # fixed distinct central stencil; both stencils are O(h^2)

    def D_omega_F(axis, mu, nu):
        F0 = curvature(x, mu, nu, h)
        dF = _central(lambda y: curvature(y, mu, nu, h), x, axis, outer_h)
        return dF + A[axis] @ F0 - F0 @ A[axis]

    def D_omega_T(axis, mu, nu):
        T0 = torsion(x, mu, nu, h)
        dT = _central(lambda y: torsion(y, mu, nu, h), x, axis, outer_h)
        return dT + A[axis] @ T0

    # In three dimensions the cyclic components determine the 3-form identities.
    r_omega = (
        D_omega_F(0, 1, 2)
        + D_omega_F(1, 2, 0)
        + D_omega_F(2, 0, 1)
    )
    r_torsion = (
        D_omega_T(0, 1, 2)
        + D_omega_T(1, 2, 0)
        + D_omega_T(2, 0, 1)
        - curvature(x, 0, 1, h) @ e[2]
        - curvature(x, 1, 2, h) @ e[0]
        - curvature(x, 2, 0, h) @ e[1]
    )
    return float(np.linalg.norm(r_omega)), float(np.linalg.norm(r_torsion))


def smooth_refinement_report(levels=(8, 16, 32, 64)):
    """Measure both differential identities at fixed interior points of [0,1]^3."""
    if len(levels) < 2 or any(int(n) != n or n < 4 for n in levels):
        raise ValueError("at least two integer refinement levels n>=4 are required")
    points = (
        np.array([0.31, 0.37, 0.43]),
        np.array([0.47, 0.29, 0.61]),
        np.array([0.63, 0.71, 0.53]),
    )
    rows = []
    for n in levels:
        h = 1.0 / int(n)
        residuals = np.array([cartan_bianchi_residuals(p, h) for p in points])
        rows.append({
            "n": int(n), "h": h, "sample_points": len(points),
            "D_omega_Omega_max": float(residuals[:, 0].max()),
            "D_omega_T_minus_Omega_wedge_e_max": float(residuals[:, 1].max()),
        })

    def observed_order(key):
        a, b = rows[-2][key], rows[-1][key]
        return float(np.log(a / b) / np.log(rows[-2]["h"] / rows[-1]["h"]))

    # Non-degeneracy witnesses at a representative point and scale.
    x = points[0]
    h = 1.0 / int(levels[-1])
    Fnorm = max(np.linalg.norm(curvature(x, i, j, h))
                for i in range(3) for j in range(i+1, 3))
    Tnorm = max(np.linalg.norm(torsion(x, i, j, h))
                for i in range(3) for j in range(i+1, 3))
    return {
        "status": "NUMERIC_SMOOTH_NONABELIAN_CARTAN_REFINEMENT",
        "domain": "non-periodic unit cube [0,1]^3",
        "connection": "smooth spatially varying so(3)-valued one-form",
        "coframe": "smooth spatially varying R^3-valued one-form",
        "curvature_norm_max": float(Fnorm),
        "torsion_norm_max": float(Tnorm),
        "derivative": "nested central differences; outer step 0.73 times inner step",
        "rows": rows,
        "estimated_orders": {
            "D_omega_Omega": observed_order("D_omega_Omega_max"),
            "D_omega_T_minus_Omega_wedge_e": observed_order(
                "D_omega_T_minus_Omega_wedge_e_max"
            ),
        },
        "epistemic_limits": [
            "Numerical consistency for one explicit smooth non-Abelian field pair only.",
            "No general smooth-field convergence theorem is established.",
            "No Hodge/Weitzenboeck operator or spectral convergence is established.",
            "The construction is Euclidean SO(3), not Lorentzian spacetime Cartan geometry.",
        ],
    }

#!/usr/bin/env python3
"""Reproduce the GF1 Kerr horizon-shift BVP of Frolov & Pinedo Soto (2023).

Requires: Python 3, NumPy, SciPy.
This solves their first-order perturbative ODE, not the full nonlocal
gravitational field equations and not a PSU–Anti-Twin throat problem.

Run:
  python scripts/audit_fps_kerr_horizon_shift.py --output research/data/FPS_KERR_HORIZON_SHIFT_GF1_2026-12-13.csv
"""
from __future__ import annotations

import argparse
import csv
import math
from pathlib import Path

import numpy as np
from scipy.integrate import solve_bvp
from scipy.special import erfc


SPINS = (0.0, 0.3, 0.5, 0.7, 0.9)
MUS = (3.0, 4.0)
RESOLUTIONS = (80, 160, 320)
TOL = 1.0e-8
EPS = 1.0e-5


def coefficients(chi: float) -> tuple[float, float, float]:
    """Return b_hat, alpha, beta from FPS Eq. (103), M=1."""
    bhat = math.sqrt(1.0 - chi * chi)
    alpha = bhat * (4 + 7*bhat + 4*bhat**2 + bhat**3) / (4*(1+bhat)**2)
    beta = bhat**2 * (1-bhat**2) / (4*(1+bhat)**2)
    return bhat, alpha, beta


def solve_case(chi: float, mu: float, n: int, tol: float = TOL,
               eps: float = EPS) -> dict:
    """Solve FPS Eq. (103) on theta in [eps, pi/2], using Eq. (106)."""
    bhat, alpha, beta = coefficients(chi)

    # The a -> 0 limit is spherically symmetric and can be solved exactly.
    if abs(chi) < 1.0e-14:
        h = -2.0 * float(erfc(mu))
        return {
            "chi": chi, "mu": mu, "bhat": bhat, "rH_over_M": 1+bhat,
            "alpha": alpha, "beta": beta, "h_pole": h, "h_equator": h,
            "h_min": h, "h_max": h, "nodes": 0,
            "max_rms_residual": 0.0, "max_boundary_residual": 0.0,
            "method": "analytic spherical limit",
        }

    spin = math.sqrt(1.0 - bhat*bhat)
    theta = np.linspace(eps, math.pi/2, n)

    def source(th: np.ndarray) -> np.ndarray:
        x = np.cos(th)
        zeta = 0.5*mu*((1+bhat) + 1j*spin*x)
        f = (mu/(2*bhat))*((1+bhat)**2 + (1-bhat**2)*x*x) * np.real(erfc(zeta)/zeta)
        return (alpha + beta*x*x)*f

    def ode(th: np.ndarray, Y: np.ndarray) -> np.ndarray:
        x = np.cos(th)
        q = alpha + beta*x*x
        return np.vstack((
            Y[1],
            -Y[1]/np.tan(th) + q*Y[0] + source(th),
        ))

    def boundary(Ya: np.ndarray, Yb: np.ndarray) -> np.ndarray:
        x0 = math.cos(eps)
        q0 = alpha + beta*x0*x0
        # FPS Eq. (106): h_x + q h/4 - F/4 = 0;
        # h_x = -h_theta/sin(theta).
        axis = -Ya[1]/math.sin(eps) + q0*Ya[0]/4 - source(np.array([eps]))[0]/4
        equator = Yb[1]
        return np.array([axis, equator])

    Y0 = np.zeros((2, n))
    Y0[0] = -source(theta)/(alpha + beta*np.cos(theta)**2)
    sol = solve_bvp(ode, boundary, theta, Y0, tol=tol, max_nodes=50000)
    if not sol.success:
        raise RuntimeError(f"BVP failed for chi={chi}, mu={mu}: {sol.message}")

    # Evaluate at the regularized pole endpoint and equator.
    grid = np.linspace(eps, math.pi/2, 1001)
    values = sol.sol(grid)[0]
    Ya, Yb = sol.sol(eps), sol.sol(math.pi/2)
    x0 = math.cos(eps)
    q0 = alpha + beta*x0*x0
    axis_res = -Ya[1]/math.sin(eps) + q0*Ya[0]/4 - source(np.array([eps]))[0]/4
    equator_res = Yb[1]
    return {
        "chi": chi, "mu": mu, "bhat": bhat, "rH_over_M": 1+bhat,
        "alpha": alpha, "beta": beta,
        "h_pole": float(values[0]), "h_equator": float(values[-1]),
        "h_min": float(np.min(values)), "h_max": float(np.max(values)),
        "nodes": len(sol.x),
        "max_rms_residual": float(np.max(sol.rms_residuals)),
        "max_boundary_residual": float(max(abs(axis_res), abs(equator_res))),
        "method": "SciPy solve_bvp; GF1; theta half-domain",
        "_grid": grid, "_values": values,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=None)
    parser.add_argument("--eps", type=float, default=EPS)
    parser.add_argument("--tol", type=float, default=TOL)
    args = parser.parse_args()

    rows = []
    for mu in MUS:
        for chi in SPINS:
            solutions = [solve_case(chi, mu, n, args.tol, args.eps)
                         for n in RESOLUTIONS]
            row = {k: v for k, v in solutions[-1].items() if not k.startswith("_")}
            row["nodes_80"] = solutions[0]["nodes"]
            row["nodes_160"] = solutions[1]["nodes"]
            row["nodes_320"] = solutions[2]["nodes"]
            row["max_rms_residual"] = max(s["max_rms_residual"] for s in solutions)
            row["max_boundary_residual"] = max(s["max_boundary_residual"] for s in solutions)
            if chi != 0:
                row["maxdiff_80_160"] = float(np.max(np.abs(
                    solutions[0]["_values"] - solutions[1]["_values"])))
                row["maxdiff_160_320"] = float(np.max(np.abs(
                    solutions[1]["_values"] - solutions[2]["_values"])))
            else:
                row["maxdiff_80_160"] = 0.0
                row["maxdiff_160_320"] = 0.0
            rows.append(row)

    fields = [
        "mu", "chi", "bhat", "rH_over_M", "alpha", "beta",
        "h_pole", "h_equator", "h_min", "h_max",
        "nodes_80", "nodes_160", "nodes_320",
        "maxdiff_80_160", "maxdiff_160_320",
        "max_rms_residual", "max_boundary_residual", "method",
    ]
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)
    writer = csv.DictWriter(__import__("sys").stdout, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)


if __name__ == "__main__":
    main()

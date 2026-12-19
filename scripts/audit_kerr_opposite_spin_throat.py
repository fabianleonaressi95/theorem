#!/usr/bin/env python3
"""Opposite-spin Kerr thin-shell matching benchmark.

This is an exact-GR cut-and-paste thin shell at r=r0, not a smooth
wormhole and not a solution of the FPS nonlocal field equations.
Requires numpy. Units G=c=M=1.
"""
from __future__ import annotations
import argparse
import json
import numpy as np

TANGENT = (0, 2, 3)  # t, theta, phi in (t,r,theta,phi)
J = np.diag([1.0, -1.0, -1.0])  # theta -> pi-theta, phi -> -phi


def kerr_metric(r: float, th: float, a: float) -> np.ndarray:
    s, c = np.sin(th), np.cos(th)
    Sigma = r*r + a*a*c*c
    Delta = r*r - 2*r + a*a
    g = np.zeros((4, 4), dtype=float)
    g[0, 0] = -(1 - 2*r/Sigma)
    g[0, 3] = g[3, 0] = -2*a*r*s*s/Sigma
    g[1, 1] = Sigma/Delta
    g[2, 2] = Sigma
    g[3, 3] = s*s*(r*r+a*a+2*a*a*r*s*s/Sigma)
    return g


def induced_and_K(r: float, th: float, a: float, dr: float):
    g = kerr_metric(r, th, a)
    gp = kerr_metric(r+dr, th, a)
    gm = kerr_metric(r-dr, th, a)
    dg = (gp-gm)/(2*dr)
    Delta = r*r-2*r+a*a
    Sigma = r*r+a*a*np.cos(th)**2
    if Delta <= 0:
        raise ValueError("r0 must lie outside the outer Kerr horizon")
    h = g[np.ix_(TANGENT, TANGENT)]
    K = 0.5*np.sqrt(Delta/Sigma)*dg[np.ix_(TANGENT, TANGENT)]
    return h, K


def one_case(a: float, r0: float, ntheta: int, dr: float):
    ths = np.linspace(1e-4, np.pi-1e-4, ntheta)
    max_h_err = 0.0
    shell_rows = []
    for th in ths:
        hp, Kp = induced_and_K(r0, th, +a, dr)
        hm, Km = induced_and_K(r0, np.pi-th, -a, dr)
        hmp = J.T @ hm @ J
        Kmp = J.T @ Km @ J
        max_h_err = max(max_h_err, float(np.max(np.abs(hp-hmp))))
        # Outward normals on the two retained exteriors are opposite
        # in a single global normal convention: use the sum here.
        Kjump = Kp + Kmp
        invh = np.linalg.inv(hp)
        trK = float(np.trace(invh @ Kjump))
        S = -(Kjump - hp*trK)/(8*np.pi)
        # Coordinate components and a scale-free mixed-tensor norm.
        Smix = invh @ S
        shell_rows.append({
            "theta": float(th),
            "trace_Kjump": trK,
            "S_tt": float(S[0,0]),
            "S_tphi": float(S[0,2]),
            "S_phiphi": float(S[2,2]),
            "max_abs_Smixed": float(np.max(np.abs(Smix))),
        })
    return {
        "a_over_M": a,
        "r0_over_M": r0,
        "r_plus_over_M": 1+np.sqrt(1-a*a),
        "max_induced_metric_pullback_error": max_h_err,
        "max_abs_trace_Kjump": max(abs(x["trace_Kjump"]) for x in shell_rows),
        "max_abs_Smixed": max(x["max_abs_Smixed"] for x in shell_rows),
        "equator": min(shell_rows, key=lambda x: abs(x["theta"]-np.pi/2)),
        "shell_profile": shell_rows,
    }


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--r0", type=float, default=3.0)
    p.add_argument("--spins", type=float, nargs="+", default=[0.3,0.5,0.7,0.9])
    p.add_argument("--n-theta", type=int, default=101)
    p.add_argument("--dr", type=float, default=1e-5)
    p.add_argument("--output")
    args = p.parse_args()
    results = [one_case(a, args.r0, args.n_theta, args.dr) for a in args.spins]
    out = {"model": "GR Kerr cut-and-paste thin shell",
           "identification": "t-=t+, theta-=pi-theta+, phi-=-phi+",
           "normal_convention": "sum of outward-oriented K tensors",
           "results": results}
    rendered = json.dumps(out, indent=2)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(rendered+"\n")
    print(rendered)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Regularity/parity audit for a smooth rotating two-ended throat ansatz.

Geometry only: this script does not solve Einstein or modified field equations.
Units G=c=1. Requires numpy.
"""
from __future__ import annotations
import argparse
import json
import numpy as np


def fields(l, theta, r0, J0):
    r = np.sqrt(r0*r0 + l*l)
    rp = l/r
    rpp = r0*r0/r**3
    Om = 2*J0*l/(r0*r0+l*l)**2
    Omp = 2*J0*(r0*r0-3*l*l)/(r0*r0+l*l)**3
    s = np.sin(theta)
    g = np.zeros((4,4), dtype=float)
    g[0,0] = -1 + r*r*s*s*Om*Om
    g[0,3] = g[3,0] = -r*r*s*s*Om
    g[1,1] = 1
    g[2,2] = r*r
    g[3,3] = r*r*s*s
    return r, rp, rpp, Om, Omp, g


def audit(r0, J0, points):
    if r0 <= 0 or points < 3:
        raise ValueError("Require r0>0 and points>=3")
    L = 100*r0
    ls = np.linspace(-L, L, points)
    ths = np.linspace(0.05, np.pi-0.05, 31)
    max_det_error = 0.0
    max_parity_error = 0.0
    max_g_inverse_radial_error = 0.0
    min_eigenvalue = np.inf
    max_eigenvalue = -np.inf
    for l in ls:
        for th in ths:
            r, rp, rpp, Om, Omp, g = fields(l, th, r0, J0)
            det_exact = -r**4*np.sin(th)**2
            max_det_error = max(max_det_error, abs(np.linalg.det(g)-det_exact))
            gi = np.linalg.inv(g)
            max_g_inverse_radial_error = max(max_g_inverse_radial_error,
                                               abs(gi[1,1]-1.0))
            eig = np.linalg.eigvalsh(g)
            min_eigenvalue = min(min_eigenvalue, float(eig[0]))
            max_eigenvalue = max(max_eigenvalue, float(eig[-1]))
            _, _, _, _, _, gm = fields(-l, th, r0, J0)
            # Even diagonal entries, odd t-phi entry.
            parity = g.copy()
            parity[0,3] *= -1
            parity[3,0] *= -1
            max_parity_error = max(max_parity_error,
                                   float(np.max(np.abs(parity-gm))))
    # Check asymptotic coefficient g_tphi ~ -2 J0 sin^2(theta)/l.
    th = np.pi/2
    asym = []
    for q in (10.0, 30.0, 100.0):
        l = q*r0
        *_, g = fields(l, th, r0, J0)
        asym.append(float(g[0,3]*l/(-2*J0))) if J0 != 0 else asym.append(0.0)
    return {
        "r0": r0, "J0": J0, "sampled_l_range": [-L, L],
        "points": points, "throat": {
            "r_at_0": r0, "r_prime_at_0": 0.0,
            "r_second_at_0": 1.0/r0,
            "Omega_at_0": 0.0, "Omega_prime_at_0": 2*J0/r0**4
        },
        "max_abs_determinant_identity_error": max_det_error,
        "max_abs_parity_error": max_parity_error,
        "max_abs_gll_inverse_error": max_g_inverse_radial_error,
        "coordinate_metric_eigenvalue_range_sampled": [min_eigenvalue,max_eigenvalue],
        "equatorial_asymptotic_ratio_g_tphi_l_over_minus_2J": asym,
        "interpretation": "geometry audit only; no field equations solved"
    }


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--r0", type=float, default=1.0)
    p.add_argument("--J0", type=float, default=0.1)
    p.add_argument("--points", type=int, default=1001)
    p.add_argument("--output")
    a = p.parse_args()
    result = audit(a.r0, a.J0, a.points)
    rendered = json.dumps(result, indent=2)
    if a.output:
        with open(a.output, "w", encoding="utf-8") as f:
            f.write(rendered+"\n")
    print(rendered)


if __name__ == "__main__":
    main()

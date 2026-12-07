#!/usr/bin/env python3
"""Elementary link-subdivision test for CMR-style transport.

Split link t->h (phase theta) at midpoint m:
    U_tm = exp(i alpha theta),  U_mh = exp(i (1-alpha) theta)
Gauge law at barycenters requires a consistent g_m.
Derived rule: chi_m = (1-alpha) chi_t + alpha chi_h makes
    U_tm^g = exp(i alpha (theta + chi_t - chi_h)) = exp(i alpha theta')
hold exactly -- PROVIDED chi_t, chi_h are chosen representatives
with |chi_t - chi_h| < pi.  With winding (differences near +-pi
or beyond), the mean is ambiguous mod pi: g_m -> -g_m flips
U_tm^g by pi.  This script measures that defect.
"""
import json
from pathlib import Path

import numpy as np

rng = np.random.default_rng(7)
out = {}
for alpha in (0.25, 0.5, 0.75):
    res = []
    for _ in range(20000):
        theta = rng.uniform(-np.pi, np.pi)
        chi_t = rng.uniform(-np.pi, np.pi)
        chi_h = rng.uniform(-np.pi, np.pi)
        chi_m = (1 - alpha) * chi_t + alpha * chi_h
        # transformed halves
        th_p = theta + chi_t - chi_h
        U_tm = np.exp(1j * alpha * theta)
        U_mh = np.exp(1j * (1 - alpha) * theta)
        g_t, g_h, g_m = (np.exp(1j * x)
                         for x in (chi_t, chi_h, chi_m))
        U_tm_g = g_t * U_tm * np.conj(g_m)
        U_mh_g = g_m * U_mh * np.conj(g_h)
        # expected: halves of transformed link
        E_tm = np.exp(1j * alpha * th_p)
        E_mh = np.exp(1j * (1 - alpha) * th_p)
        res.append(max(abs(U_tm_g - E_tm), abs(U_mh_g - E_mh)))
    res = np.array(res)
    out[f"alpha={alpha}"] = {
        "max_residual": float(res.max()),
        "mean_residual": float(res.mean()),
        "frac_gt_1e-9": float((res > 1e-9).mean()),
    }
# winding stress: force chi_h - chi_t near +-pi boundary
res = []
for _ in range(20000):
    theta = rng.uniform(-np.pi, np.pi)
    chi_t = 0.0
    chi_h = np.pi * (1 - 1e-6) * rng.choice([-1, 1])
    alpha = 0.5
    chi_m = 0.5 * (chi_t + chi_h)
    th_p = theta + chi_t - chi_h
    U_tm = np.exp(1j * alpha * theta)
    g_t, g_h, g_m = (np.exp(1j * x)
                     for x in (chi_t, chi_h, chi_m))
    U_tm_g = g_t * U_tm * np.conj(g_m)
    E_tm = np.exp(1j * alpha * th_p)
    res.append(abs(U_tm_g - E_tm))
res = np.array(res)
out["winding_stress_alpha0.5"] = {
    "max_residual": float(res.max()),
    "mean_residual": float(res.mean()),
}
Path("audits/Q6_LINK_SUBDIVISION.json").write_text(
    json.dumps(out, indent=2) + "\n")
print(json.dumps(out, indent=2))

#!/usr/bin/env python3
"""T218: audit the gradient-barycenter susceptibility on Q6 barycentric flags.

Checks:
- exact combinatorial count 6! * 2^6 of maximal flags;
- affine nondegeneracy of every maximal-flag simplex (det = +/-1/64);
- the local covariance matrix of a representative simplex is SPD;
- finite-difference verification of dc/dtau = Sigma(tau) g.

This is a local geometric-response audit, NOT a Hodge-star or
Poincare-Lefschetz certificate.
"""
from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent


def flag_vertices(order, bits):
    """Seven barycenters in a maximal flag, as rows in R^6."""
    rows = []
    free = set()
    for k in range(7):
        if k:
            free.add(order[k - 1])
        rows.append([0.5 if a in free else float(bits[a])
                     for a in range(6)])
    return np.asarray(rows, dtype=float)


def softmax_weights(V, tau, g):
    z = tau * (V @ g)
    z -= z.max()
    w = np.exp(z)
    return w / w.sum()


def barycenter(V, w):
    return w @ V


def covariance(V, w):
    c = barycenter(V, w)
    X = V - c
    return (X * w[:, None]).T @ X


def run():
    flag_count = math.factorial(6) * (2 ** 6)
    max_det_error = 0.0
    count = 0
    ones = np.ones(7)

    # Every flag simplex is an isometric image of the canonical one.
    # Enumerate all flags and check the homogeneous determinant.
    for order in itertools.permutations(range(6)):
        for bits in itertools.product((0, 1), repeat=6):
            V = flag_vertices(order, bits)
            H = np.column_stack((ones, V))
            det = abs(float(np.linalg.det(H)))
            max_det_error = max(max_det_error, abs(det - 1.0 / 64.0))
            count += 1

    V = flag_vertices(tuple(range(6)), (0, 0, 0, 0, 0, 0))
    p0 = np.full(7, 1.0 / 7.0)
    S0 = covariance(V, p0)
    eig = np.linalg.eigvalsh(S0)

    g = np.asarray([1., -2., 3., -4., 5., -6.])
    g /= np.linalg.norm(g)
    tau = 0.37
    h = 1e-6
    wp = softmax_weights(V, tau + h, g)
    wm = softmax_weights(V, tau - h, g)
    w0 = softmax_weights(V, tau, g)
    dc = (barycenter(V, wp) - barycenter(V, wm)) / (2 * h)
    Sg = covariance(V, w0) @ g
    rel_err = float(np.linalg.norm(dc - Sg) / np.linalg.norm(Sg))

    assert count == flag_count == 46080
    assert max_det_error < 1e-12
    assert eig[0] > 0
    assert rel_err < 1e-8

    out = {
        "audit": "T218_Q6_barycentric_gradient_barycenter_susceptibility",
        "maximal_flag_count": count,
        "homogeneous_det_abs_exact": "1/64",
        "max_det_abs_error": max_det_error,
        "representative_covariance_denominator": 196,
        "representative_covariance_numerator": [
            [6, 5, 4, 3, 2, 1],
            [5, 10, 8, 6, 4, 2],
            [4, 8, 12, 9, 6, 3],
            [3, 6, 9, 12, 8, 4],
            [2, 4, 6, 8, 10, 5],
            [1, 2, 3, 4, 5, 6],
        ],
        "covariance_eigenvalues": [float(x) for x in eig],
        "finite_difference_relative_error": rel_err,
        "status": "PASS_LOCAL_SUSCEPTIBILITY_ONLY",
        "limitations": [
            "No primal-dual incidence map is constructed by this audit.",
            "No absolute/relative boundary chain certificate is claimed.",
            "No discrete Hodge star or double-star identity is claimed.",
            "PSU anisotropy must be supplied by the independent T209 metric.",
        ],
    }
    path = ROOT / "audits/Q6_T218_GRADIENT_BARYCENTER.json"
    path.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    run()

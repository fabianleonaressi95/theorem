#!/usr/bin/env python3
"""Parameter sweep for H_lambda = L_hamming(Q6) + lambda P_eq.

Uses NumPy only. Numerical spectra are sampled at declared lambda values;
monotonicity of ordered eigenvalues follows separately from the min-max
principle because P_eq is positive semidefinite.
"""
from __future__ import annotations
import json
from pathlib import Path
from collections import Counter
import numpy as np

N = 64
LAMBDAS = [0.0, 0.1, 0.25, 0.5, 1.0, 2.0, 4.0, 8.0, 16.0]


def build_operators():
    L = np.zeros((N, N), dtype=float)
    for x in range(N):
        for bit in range(6):
            y = x ^ (1 << bit)
            L[x, x] += 1.0
            L[x, y] -= 1.0
    P = np.zeros((N, N), dtype=float)
    for l in range(8):
        P[l + 8*l, l + 8*l] = 1.0
    S = np.zeros((N, N), dtype=float)
    for l in range(8):
        for r in range(8):
            S[l + 8*r, r + 8*l] = 1.0
    return L, P, S


def orbit_basis(S):
    eye = np.eye(N)
    even, odd, seen = [], [], set()
    for i in range(N):
        j = int(np.argmax(S[:, i]))
        if i in seen:
            continue
        seen.update((i, j))
        if i == j:
            even.append(eye[:, i])
        else:
            even.append((eye[:, i] + eye[:, j]) / np.sqrt(2.0))
            odd.append((eye[:, i] - eye[:, j]) / np.sqrt(2.0))
    return np.column_stack(even), np.column_stack(odd)


def eig_data(M):
    vals = np.linalg.eigvalsh(M)
    counts = Counter(np.round(vals, 8))
    return {
        "minimum": float(vals[0]),
        "maximum": float(vals[-1]),
        "distinct_rounded_8": len(counts),
        "multiplicities_rounded_8": [
            {"eigenvalue": float(k), "multiplicity": int(counts[k])}
            for k in sorted(counts)
        ],
        "ordered_eigenvalues": [float(x) for x in vals],
    }


def main():
    L, P, S = build_operators()
    Qe, Qo = orbit_basis(S)
    assert Qe.shape == (64, 36) and Qo.shape == (64, 28)
    assert np.allclose(S @ S, np.eye(64))
    assert np.allclose(L @ S, S @ L)
    assert np.allclose(P @ S, S @ P)
    assert np.allclose(Qe.T @ L @ Qo, 0.0, atol=1e-12)
    assert np.allclose(Qe.T @ P @ Qo, 0.0, atol=1e-12)
    # P_eq vanishes identically on the swap-odd subspace.
    assert np.allclose(Qo.T @ P @ Qo, 0.0, atol=1e-12)

    rows = []
    previous = None
    for lam in LAMBDAS:
        H = L + lam * P
        full = eig_data(H)
        even = eig_data(Qe.T @ H @ Qe)
        odd = eig_data(Qo.T @ H @ Qo)
        ordered = np.array(full["ordered_eigenvalues"])
        if previous is not None:
            assert np.all(ordered >= previous - 1e-9)
        previous = ordered
        rows.append({
            "lambda": lam,
            "full": {k: v for k, v in full.items() if k != "ordered_eigenvalues"},
            "swap_even": {k: v for k, v in even.items() if k != "ordered_eigenvalues"},
            "swap_odd": {k: v for k, v in odd.items() if k != "ordered_eigenvalues"},
        })

    report = {
        "status": "NUMERIC",
        "operator": "H_lambda = L_hamming(Q6) + lambda * P_eq",
        "encoding": "index(l,r)=l+8*r",
        "diagonal_projector_rank": 8,
        "swap_even_dimension": 36,
        "swap_odd_dimension": 28,
        "sampled_lambdas": rows,
        "proved_by_structure": [
            "P_eq is positive semidefinite",
            "ordered eigenvalues are nondecreasing in lambda by the min-max principle",
            "P_eq annihilates the swap-odd subspace",
            "the entire swap-odd spectrum is independent of lambda",
            "H_lambda commutes with the eye-swap involution"
        ],
        "not_claimed": [
            "complete classification of all eigenvalue crossings",
            "a perceptual interpretation of eigenvectors",
            "Panum calibration or Vieth-Muller correspondence",
            "Cartan connection, holonomy, or Weitzenbock curvature"
        ]
    }
    out = Path(__file__).with_name("q6_binocular_coupling_lambda_sweep.json")
    out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {out}")
    print("lambda, min, max, distinct")
    for row in rows:
        f = row["full"]
        print(row["lambda"], f["minimum"], f["maximum"], f["distinct_rounded_8"])


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact finite-dimensional audit of Q6 product-space marginal projectors.

Abstract ANOVA/product-space model, NOT a calibrated retinal or perspective
camera model. Coordinates are lexicographic on T x T.
"""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np

N = 8
DIM = N * N
TOL = 1e-10

def rank(a):
    return int(np.linalg.matrix_rank(a, tol=TOL))

def spectrum_counts(a):
    vals, counts = np.unique(np.round(np.linalg.eigvalsh(a), 10), return_counts=True)
    return {f"{float(v):.10g}": int(c) for v, c in zip(vals, counts)}

def main():
    I8 = np.eye(N)
    I64 = np.eye(DIM)
    J8 = np.ones((N, N)) / N
    E_L = np.kron(I8, J8)
    E_R = np.kron(J8, I8)
    P0 = np.kron(J8, J8)
    D = E_L - E_R
    H = D.T @ D
    M = (I64 - E_L) @ (I64 - E_R)
    A_normal = E_L + E_R
    residuals = {
        "E_L_idempotence": float(np.linalg.norm(E_L @ E_L - E_L)),
        "E_R_idempotence": float(np.linalg.norm(E_R @ E_R - E_R)),
        "E_L_self_adjoint": float(np.linalg.norm(E_L.T - E_L)),
        "E_R_self_adjoint": float(np.linalg.norm(E_R.T - E_R)),
        "commutator": float(np.linalg.norm(E_L @ E_R - E_R @ E_L)),
        "product_equals_P0": float(np.linalg.norm(E_L @ E_R - P0)),
        "M_idempotence": float(np.linalg.norm(M @ M - M)),
        "M_self_adjoint": float(np.linalg.norm(M.T - M)),
        "H_formula": float(np.linalg.norm(H - (E_L + E_R - 2 * P0))),
    }
    result = {
        "audit": "Q6_PRODUCT_MARGINAL_PROJECTORS",
        "status": "EXACT_CERTIFICATE",
        "model": {
            "index_set": "T x T, T={0,...,7}", "dimension": DIM,
            "coordinate_order": "lexicographic (a,b)",
            "E_L": "I_8 tensor (J_8/8)", "E_R": "(J_8/8) tensor I_8",
            "P0": "(J_8/8) tensor (J_8/8)",
            "interpretation_boundary": "Abstract product-space marginal operators; not physical retinal projections or a calibrated binocular camera model."
        },
        "ranks": {
            "E_L": rank(E_L), "E_R": rank(E_R), "P0": rank(P0),
            "D=E_L-E_R": rank(D), "H=D^T D": rank(H),
            "M=(I-E_L)(I-E_R)": rank(M), "A_star_A=E_L+E_R": rank(A_normal)
        },
        "spectra": {
            "H": spectrum_counts(H), "M": spectrum_counts(M),
            "A_star_A": spectrum_counts(A_normal)
        },
        "subspace_dimensions": {
            "constant": 1, "first_factor_pure": 7,
            "second_factor_pure": 7, "mixed": 49, "sum": 64
        },
        "residuals": residuals,
        "assertions": {
            "all_residuals_below_tolerance": all(v < TOL for v in residuals.values()),
            "H_rank_14": rank(H) == 14, "M_rank_49": rank(M) == 49,
            "H_spectrum_0_50_1_14": spectrum_counts(H) == {"0": 50, "1": 14},
            "M_spectrum_0_15_1_49": spectrum_counts(M) == {"0": 15, "1": 49},
            "A_spectrum_0_49_1_14_2_1": spectrum_counts(A_normal) == {"0": 49, "1": 14, "2": 1}
        },
        "conclusion": "The 1+7+7+49 decomposition is exactly realized by the product space. The mixed 49-dimensional subspace is annihilated by both marginal averaging operators and is the range of M. This is an algebraic statement, not yet an optical/physiological identification."
    }
    if not all(result["assertions"].values()):
        raise SystemExit("FAIL: one or more exact-structure checks failed")
    out = Path("audits/Q6_PRODUCT_MARGINAL_PROJECTORS.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True))
    print(f"PASS: wrote {out}")

if __name__ == "__main__":
    main()

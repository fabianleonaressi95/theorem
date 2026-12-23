#!/usr/bin/env python3
"""Passaggio 1: FEEC degree-1 operator reconstruction & spectral comparison of A and B.

Uses the exact archive edge frames Y_A = B_1 Q_t J_A and Y_B = B_1 Q_t J_B
and constructs:
  G_s = Y_s^T M_1 Y_s,   K_s = Y_s^T A_1 Y_s   (s in {A, B})
for both:
  1. Combinatorial FEEC inner product (M_1 = I_192, A_1 = L_1 = D_0 D_0^T + D_1^T D_1)
  2. Length-weighted geometric edge metric (M_1^{geo} = diag(1 / ||dx_e||^2))
and decomposes K_s into exact (gradient D_0 D_0^T) and coexact (curl D_1^T D_1) parts.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import zipfile
from pathlib import Path

import numpy as np
from scipy.linalg import eigh
import sympy as sp

REPO = Path(__file__).resolve().parents[2]
if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))

from scripts.audit_t245_fibonacci_q6_triplets import (
    EXPECTED_A13_SHA256,
    EXPECTED_RGS_SHA256,
)
from scripts.audits import rgs_q6_oh16_stabilizer_classification as base


def build_archive_hodge_operators(Adj: np.ndarray, edges: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Build exact integer D0 (192x64) and D1 (240x192) aligned to archive edge list."""
    D0 = np.zeros((192, 64), dtype=np.int64)
    edge_lookup: dict[tuple[int, int], tuple[int, int]] = {}
    for eidx, (i, j) in enumerate(edges[:, :2]):
        ii, jj = int(i), int(j)
        D0[eidx, ii] = -1
        D0[eidx, jj] = 1
        lo, hi = (ii, jj) if ii < jj else (jj, ii)
        edge_lookup[(lo, hi)] = (eidx, 1 if ii < jj else -1)

    squares = []
    seen_vsets = set()
    for u in range(64):
        nbrs = np.nonzero(Adj[u])[0]
        for a_idx in range(len(nbrs)):
            for b_idx in range(a_idx + 1, len(nbrs)):
                v1, v2 = int(nbrs[a_idx]), int(nbrs[b_idx])
                common = [int(w) for w in np.nonzero(Adj[v1] & Adj[v2])[0] if w != u]
                if len(common) == 1:
                    w = common[0]
                    vset = frozenset((u, v1, w, v2))
                    if vset not in seen_vsets:
                        seen_vsets.add(vset)
                        squares.append((u, v1, w, v2))

    if len(squares) != 240:
        raise AssertionError(f"expected 240 squares from Q6_adjacency, got {len(squares)}")

    D1 = np.zeros((240, 192), dtype=np.int64)
    for fi, cyc in enumerate(squares):
        for a, b in zip(cyc, cyc[1:] + cyc[:1]):
            lo, hi = (a, b) if a < b else (b, a)
            eidx, orient = edge_lookup[(lo, hi)]
            sgn = (1 if a < b else -1) * orient
            D1[fi, eidx] += sgn

    if not np.array_equal(D1 @ D0, np.zeros((240, 64), dtype=np.int64)):
        raise AssertionError("D1 @ D0 != 0 on archive edge/square orientation")
    return D0, D1


def _generalized_spectrum_summary(K: np.ndarray, G: np.ndarray) -> dict[str, object]:
    Ks = 0.5 * (K + K.T)
    Gs = 0.5 * (G + G.T)
    ev_G = np.linalg.eigvalsh(Gs)
    ev_K = np.linalg.eigvalsh(Ks)
    ev_gen = eigh(Ks, Gs, eigvals_only=True)
    return {
        "gram_eigenvalues": [float(x) for x in ev_G],
        "stiffness_eigenvalues": [float(x) for x in ev_K],
        "generalized_eigenvalues": [float(x) for x in ev_gen],
        "generalized_trace": float(np.sum(ev_gen)),
        "generalized_det": float(np.prod(ev_gen)),
    }


def run_feec_ab_comparison(rgs_bundle: Path, a13_bundle: Path) -> dict[str, object]:
    rgs_hash = hashlib.sha256(rgs_bundle.read_bytes()).hexdigest()
    a13_hash = hashlib.sha256(a13_bundle.read_bytes()).hexdigest()
    if rgs_hash != EXPECTED_RGS_SHA256 or a13_hash != EXPECTED_A13_SHA256:
        raise ValueError("archive SHA-256 mismatch")

    with zipfile.ZipFile(rgs_bundle) as z:
        JA = np.load(z.open("J_A.npy"), allow_pickle=False)
        JB = np.load(z.open("J_B.npy"), allow_pickle=False)
    with zipfile.ZipFile(a13_bundle) as z:
        m = np.load(z.open(base.MATRIX_NPZ), allow_pickle=False)
        f = np.load(z.open(base.FIBRE_NPZ), allow_pickle=False)
        X = m["X_Oh_reconstructed"]
        Q = m["Q_tangent"]
        Adj = m["Q6_adjacency"]
        edges = f["edges"].astype(int)

    D0_int, D1_int = build_archive_hodge_operators(Adj, edges)
    D0 = D0_int.astype(float)
    D1 = D1_int.astype(float)

    B = np.zeros((192, 192), dtype=float)
    edge_lengths = np.zeros(192, dtype=float)
    for eidx, (i, j) in enumerate(edges[:, :2]):
        dx = X[j] - X[i]
        B[eidx, 3 * i:3 * i + 3] = dx
        B[eidx, 3 * j:3 * j + 3] = dx
        edge_lengths[eidx] = float(np.linalg.norm(dx))

    YA = B @ (Q @ JA)
    YB = B @ (Q @ JB)

    # Exact dyadic check for Y_s^T Y_s and Y_s^T L1 Y_s
    Qz, k_q = base.dyadic_int(Q)
    Jz, k_j = base.dyadic_int(np.column_stack((JA, JB)))
    Xz, k_x = base.dyadic_int(X)
    Zz = Qz @ Jz
    Bz = np.zeros((192, 192), dtype=object)
    for eidx, (i, j) in enumerate(edges[:, :2]):
        for c in range(3):
            dx_int = int(Xz[j, c] - Xz[i, c])
            Bz[eidx, 3 * i + c] = dx_int
            Bz[eidx, 3 * j + c] = dx_int
    Yz = Bz @ Zz
    scale_exp = k_q + k_j + k_x  # Y = Yz / 2^scale_exp

    def exact_3x3_str(M_int: np.ndarray, denom_exp: int) -> list[list[str]]:
        denom = sp.Integer(1 << denom_exp)
        return [
            [str(sp.Rational(int(M_int[i, j]), denom)) for j in range(3)]
            for i in range(3)
        ]

    L1_grad_int = D0_int @ D0_int.T
    L1_curl_int = D1_int.T @ D1_int
    L1_comb_int = L1_grad_int + L1_curl_int

    L1_grad = L1_grad_int.astype(float)
    L1_curl = L1_curl_int.astype(float)
    L1_comb = L1_comb_int.astype(float)

    # Geometric inverse-squared-length edge weights
    w_len = 1.0 / (edge_lengths ** 2)
    M1_geo = np.diag(w_len)
    A1_geo_grad = M1_geo @ L1_grad @ M1_geo
    A1_geo_curl = M1_geo @ L1_curl @ M1_geo
    A1_geo = A1_geo_grad + A1_geo_curl

    sectors = {}
    for label, Y_fl, col_slice in [("A", YA, slice(0, 3)), ("B", YB, slice(3, 6))]:
        Y_int = Yz[:, col_slice]
        G_int = Y_int.T @ Y_int
        K_int = Y_int.T @ L1_comb_int @ Y_int
        Kg_int = Y_int.T @ L1_grad_int @ Y_int
        Kc_int = Y_int.T @ L1_curl_int @ Y_int

        G_comb = Y_fl.T @ Y_fl
        K_comb = Y_fl.T @ L1_comb @ Y_fl
        Kg_comb = Y_fl.T @ L1_grad @ Y_fl
        Kc_comb = Y_fl.T @ L1_curl @ Y_fl

        G_geo = Y_fl.T @ M1_geo @ Y_fl
        K_geo = Y_fl.T @ A1_geo @ Y_fl
        Kg_geo = Y_fl.T @ A1_geo_grad @ Y_fl
        Kc_geo = Y_fl.T @ A1_geo_curl @ Y_fl

        tr_grad = float(np.sum(eigh(Kg_comb, G_comb, eigvals_only=True)))
        tr_curl = float(np.sum(eigh(Kc_comb, G_comb, eigvals_only=True)))
        sectors[label] = {
            "exact_matrices_over_Q": {
                "G_comb": exact_3x3_str(G_int, 2 * scale_exp),
                "K_comb": exact_3x3_str(K_int, 2 * scale_exp),
                "K_grad": exact_3x3_str(Kg_int, 2 * scale_exp),
                "K_curl": exact_3x3_str(Kc_int, 2 * scale_exp),
            },
            "combinatorial_feec": {
                "total_L1": _generalized_spectrum_summary(K_comb, G_comb),
                "gradient_D0D0T": _generalized_spectrum_summary(Kg_comb, G_comb),
                "curl_D1TD1": _generalized_spectrum_summary(Kc_comb, G_comb),
                "curl_to_grad_trace_ratio": tr_curl / tr_grad,
            },
            "geometric_length_weighted_feec": {
                "total_L1_geo": _generalized_spectrum_summary(K_geo, G_geo),
                "gradient_geo": _generalized_spectrum_summary(Kg_geo, G_geo),
                "curl_geo": _generalized_spectrum_summary(Kc_geo, G_geo),
            },
        }

    return {
        "title": "T245 Passaggio 1: FEEC Degree-1 Spectral Comparison of Sectors A and B",
        "epistemic_classification": {
            "archive_sha256_and_D1D0_zero": "EXACT_CERTIFICATE",
            "exact_3x3_G_K_matrices_over_Q": "EXACT_CERTIFICATE",
            "generalized_eigenvalues_and_ratios": "NUMERIC",
            "bochner_forman_and_harmonic_bridge": "OPEN (Passaggi 2-4)",
        },
        "archive_sha256": {
            "188D_FINAL_BUNDLE.zip": rgs_hash,
            "A13_RGS_PSU_QLG_KAGGLE_BUNDLE.zip": a13_hash,
        },
        "edge_length_stats": {
            "min": float(edge_lengths.min()),
            "max": float(edge_lengths.max()),
            "mean": float(edge_lengths.mean()),
        },
        "sectors": sectors,
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--rgs-bundle", type=Path, required=True)
    ap.add_argument("--a13-bundle", type=Path, required=True)
    ap.add_argument("--output", type=Path, default=REPO / "reports" / "T245_FEEC_AB_SPECTRAL_COMPARISON.json")
    args = ap.parse_args()
    res = run_feec_ab_comparison(args.rgs_bundle, args.a13_bundle)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(res, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    for s in ("A", "B"):
        c = res["sectors"][s]["combinatorial_feec"]
        print(f"Sector {s}:")
        print("  total_L1 gen_eig:", c["total_L1"]["generalized_eigenvalues"])
        print("  grad     gen_eig:", c["gradient_D0D0T"]["generalized_eigenvalues"])
        print("  curl     gen_eig:", c["curl_D1TD1"]["generalized_eigenvalues"])
        print("  curl/grad trace ratio:", c["curl_to_grad_trace_ratio"])
    print("wrote", args.output)


if __name__ == "__main__":
    main()

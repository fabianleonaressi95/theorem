#!/usr/bin/env python3
"""Test whether the continuum Q6 Klein-four action lifts to the RGS 188D tangent.

The RGS seed uses a 64-point embedded geometry. A Q6 bit translation lifts
geometrically only if it is induced by an orthogonal transformation of R^3.
The audit derives the tangent basis from the hash-checked seed constraints;
it does not identify this basis with the archived K0 coordinate basis.
"""
from __future__ import annotations

import itertools
import json
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import null_space

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.rgs_seed_64_reconstruction import load_rgs_seed_data  # noqa: E402


H_MASKS = {"identity": 0, "antitwin": 7, "q6_antipode": 63, "product": 56}


def signed_permutation_matrices():
    matrices = []
    for perm in itertools.permutations(range(3)):
        for signs in itertools.product((-1.0, 1.0), repeat=3):
            T = np.zeros((3, 3))
            for row, col in enumerate(perm):
                T[row, col] = signs[row]
            matrices.append(T)
    return matrices


def best_orthogonal_fit(X, Y):
    # Minimize ||X R - Y||_F over O(3), with T=R^T in x' = T x.
    u, _, vt = np.linalg.svd(X.T @ Y)
    R = u @ vt
    T = R.T
    return T, float(np.linalg.norm(X @ R - Y, ord="fro"))


def build_report():
    X = load_rgs_seed_data().coordinates
    if X.shape != (64, 3):
        raise AssertionError(f"Unexpected seed shape: {X.shape}")

    signed = signed_permutation_matrices()
    rows = []
    for name, mask in H_MASKS.items():
        p = np.arange(64, dtype=np.int64) ^ mask
        Y = X[p]
        gram = X @ X.T
        gram_residual = gram - gram[np.ix_(p, p)]
        exact_T = None
        exact_residual = float("inf")
        for T in signed:
            residual = float(np.linalg.norm(Y - X @ T.T, ord="fro"))
            if residual < exact_residual:
                exact_residual, exact_T = residual, T
        fit_T, procrustes_residual = best_orthogonal_fit(X, Y)
        rows.append({
            "element": name,
            "bit_xor_mask": mask,
            "is_q6_graph_automorphism": True,
            "signed_coordinate_permutation_lift": exact_residual < 1e-10,
            "best_signed_permutation_fro_residual": exact_residual,
            "best_O3_procrustes_fro_residual": procrustes_residual,
            "orthogonal_invariant_gram_residual_max": float(np.max(np.abs(gram_residual))),
            "orthogonal_invariant_gram_residual_fro": float(np.linalg.norm(gram_residual, ord="fro")),
            "exact_spatial_matrix": exact_T.tolist() if exact_residual < 1e-10 else None,
            "best_O3_matrix": fit_T.tolist(),
        })

    # Reconstruct the 188D tangent space from its actual geometric constraints.
    C = np.zeros((4, 192))
    C[0, 0::3] = 1.0
    C[1, 1::3] = 1.0
    C[2, 2::3] = 1.0
    C[3, :] = X.reshape(-1)
    Q = null_space(C)
    if Q.shape != (192, 188):
        raise AssertionError(f"Unexpected tangent basis shape: {Q.shape}")

    # The Anti-Twin mask 7 is exactly the central inversion X -> -X.
    p_at = np.arange(64, dtype=np.int64) ^ 7
    Pi_at = np.zeros((64, 64))
    Pi_at[p_at, np.arange(64)] = 1.0
    D_ambient = -np.kron(Pi_at, np.eye(3))
    R_at = Q.T @ D_ambient @ Q

    axis = np.array([1.0, np.sqrt(2.0), np.sqrt(3.0)])
    axis /= np.linalg.norm(axis)
    V = np.zeros((192, 64))
    for i, x in enumerate(X):
        normal = np.cross(x, axis)
        norm = np.linalg.norm(normal)
        if norm < 1e-10:
            raise AssertionError(f"Degenerate feature normal at vertex {i}")
        V[3*i:3*i+3, i] = normal / norm
    A_raw = Q.T @ V
    u, singular_values, vt = np.linalg.svd(A_raw, full_matrices=False)
    if singular_values.min() < 1e-10:
        raise AssertionError("Geometric feature map is rank deficient")
    A = u @ vt

    residuals = {
        "Q_orthonormality_fro": float(np.linalg.norm(Q.T @ Q - np.eye(188), ord="fro")),
        "ambient_tangent_invariance_fro": float(np.linalg.norm(D_ambient @ Q - Q @ R_at, ord="fro")),
        "R_AT_orthogonality_fro": float(np.linalg.norm(R_at.T @ R_at - np.eye(188), ord="fro")),
        "R_AT_involution_fro": float(np.linalg.norm(R_at @ R_at - np.eye(188), ord="fro")),
        "R_AT_symmetry_fro": float(np.linalg.norm(R_at - R_at.T, ord="fro")),
        "feature_frame_orthogonality_fro": float(np.linalg.norm(A.T @ A - np.eye(64), ord="fro")),
        "R_AT_A_minus_A_Pi_AT_fro": float(np.linalg.norm(R_at @ A - A @ Pi_at, ord="fro")),
    }

    by_name = {row["element"]: row for row in rows}
    return {
        "schema": "q6-rgs-klein-four-tangent-lift/v1",
        "classification": "one geometric C2 lift proved numerically; full Klein-four geometric lift obstructed",
        "seed_sha256": "6a158cb30a671a5c994d8ab223e9283b57ac703808041d46e67f286126e419cf",
        "tangent_dimensions": {"ambient": 192, "tangent": 188, "Q6_labels": 64},
        "group": "H = {xor 0, xor 7, xor 63, xor 56} on six-bit labels",
        "elements": rows,
        "geometric_lift": {
            "antitwin_xor_7": "exact central inversion T=-I in O(3); induced 188D tangent action constructed",
            "q6_antipode_xor_63": "no orthogonal O(3) map sends every RGS seed point X_i to X_(i xor 63)",
            "product_xor_56": "no orthogonal O(3) map sends every RGS seed point X_i to X_(i xor 56)",
            "full_H_lift": False,
        },
        "antitwin_188d_action_residuals": residuals,
        "antitwin_feature_singular_values_min": float(singular_values.min()),
        "checks": {
            "antitwin_has_exact_signed_permutation_lift": by_name["antitwin"]["signed_coordinate_permutation_lift"],
            "q6_antipode_has_no_O3_lift": by_name["q6_antipode"]["orthogonal_invariant_gram_residual_max"] > 1e-6,
            "product_has_no_O3_lift": by_name["product"]["orthogonal_invariant_gram_residual_max"] > 1e-6,
            "antitwin_tangent_action_orthogonal": residuals["R_AT_orthogonality_fro"] < 1e-9,
            "antitwin_tangent_action_involutive": residuals["R_AT_involution_fro"] < 1e-9,
            "antitwin_feature_intertwining": residuals["R_AT_A_minus_A_Pi_AT_fro"] < 1e-9,
            "full_H_geometric_lift_correctly_rejected": not (
                by_name["q6_antipode"]["signed_coordinate_permutation_lift"]
                and by_name["product"]["signed_coordinate_permutation_lift"]
            ),
        },
        "interpretation": [
            "The continuum Q6 Klein-four action is valid on the abstract Q6 square 2-skeleton.",
            "Its Anti-Twin generator (xor 7) agrees with the RGS seed's geometric central inversion and lifts to the 188D tangent.",
            "The Q6 graph antipode (xor 63) is not the RGS coordinate inversion (xor 7); neither xor 63 nor xor 56 is induced by an orthogonal spatial symmetry of the recovered RGS seed.",
            "Therefore no full Klein-four action on the RGS 188D tangent is claimed. An arbitrary extension on the 124D complement would not repair this geometric obstruction.",
            "The audit reconstructs Q_tangent from the hash-checked seed constraints. It does not certify that archived K0, P_G, Z_A or Z_S use this same coordinate basis."
        ],
    }


if __name__ == "__main__":
    report = build_report()
    print(json.dumps(report, indent=2))
    if not all(report["checks"].values()):
        raise SystemExit("Q6/RGS Klein-four tangent-lift audit failed")

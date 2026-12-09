"""Resolve the archived RGS Q6 residual geometry into A, B and mixed blocks.

The numerical replay delegates the geometry and FEEC assembly to the audited
PR #959 implementation. This layer only splits its 6x6 Gram matrices into
the first three archived columns (A), last three (B), and A/B cross blocks.
"""
from __future__ import annotations
import argparse
import json
import numpy as np

from scripts.audit_rgs_q6_triplet_residual_geometry import audit_residual_geometry


def split_gram_blocks(matrix):
    """Summarize AA, BB diagonal blocks and mixed AB/BA blocks of a 6x6 Gram."""
    G = np.asarray(matrix, dtype=float)
    if G.shape != (6, 6):
        raise ValueError(f"expected a 6x6 Gram matrix, got {G.shape}")
    return {
        "A_trace": float(np.trace(G[:3, :3])),
        "B_trace": float(np.trace(G[3:, 3:])),
        "A_to_B_frobenius": float(np.linalg.norm(G[:3, 3:], "fro")),
        "B_to_A_frobenius": float(np.linalg.norm(G[3:, :3], "fro")),
    }


def resolve_ab_decomposition(base_report):
    """Extract A/B source energies and parent-face interaction blocks."""
    rows = []
    for row in base_report["rows"]:
        edge = row["edge_source_split"]
        grams = edge["gram_blocks"]
        Gcc = np.asarray(grams["coarse_1_skeleton"]["coarse_1_skeleton"])
        Gff = np.asarray(grams["face_interior"]["face_interior"])
        Gcf = np.asarray(grams["coarse_1_skeleton"]["face_interior"])
        cc, ff, cf = (split_gram_blocks(G) for G in (Gcc, Gff, Gcf))
        A_norm2 = cc["A_trace"] + ff["A_trace"] + 2.0 * cf["A_trace"]
        B_norm2 = cc["B_trace"] + ff["B_trace"] + 2.0 * cf["B_trace"]
        if min(A_norm2, B_norm2) < -1e-9:
            raise AssertionError("a projected residual squared norm became negative")

        parent = row["parent_face_intersections"]
        parent_out = {}
        for category, item in parent["categories"].items():
            parent_out[category] = split_gram_blocks(item["cross_gram_sum"])
        self_blocks = split_gram_blocks(parent["self_gram_sum"])
        rows.append({
            "n": int(row["n"]),
            "total_residual_squared_norm": float(row["Rperp_M0_norm_squared"]),
            "edge_source_split": {
                "coarse_1_skeleton": cc,
                "face_interior": ff,
                "coarse_face_interference": cf,
                "A_residual_squared_norm": float(A_norm2),
                "B_residual_squared_norm": float(B_norm2),
            },
            "parent_face_intersections": {
                "self_energy": {"A": self_blocks["A_trace"], "B": self_blocks["B_trace"]},
                **parent_out,
            },
            "edge_reconstruction_error": float(edge["reconstruction_error"]),
        })
        if abs(A_norm2 + B_norm2 - row["Rperp_M0_norm_squared"]) > 1e-8:
            raise AssertionError("A/B residual energies do not reconstruct the six-column norm")
    return {
        "title": "A/B-resolved geometric decomposition of the archived RGS Q6 triplet residual",
        "status": "FINITE_LEVEL_NUMERICALLY_REPLAYED; NO CONTINUUM CLAIM",
        "definition": base_report["definition"],
        "provenance": base_report["provenance"],
        "conventions": {
            "A": "first three archived columns Y_A",
            "B": "last three archived columns Y_B",
            "energy": "Each triplet squared norm is coarse self-energy + face-interior self-energy + twice the coarse/face cross trace.",
            "mixed_blocks": "A-to-B and B-to-A Gram blocks are cross-subspace couplings; they do not enter the trace norm of the concatenated six-column residual.",
            "parent_pairs": "Parent-face interaction traces are unordered-pair sums."
        },
        "rows": rows,
        "interpretation": {
            "source_interference": "Compare A_residual_squared_norm and B_residual_squared_norm: negative coarse/face terms within both triplets identify within-triplet cancellation.",
            "mixed_coupling": "Nonzero A/B Frobenius blocks show that the two archived triplet subspaces are not Gram-orthogonal in these source decompositions.",
            "scope": "Finite levels only; no continuum convergence or separate 12+24 cellwise IVM claim."
        }
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--rgs-bundle", required=True)
    parser.add_argument("--a13-bundle", required=True)
    parser.add_argument("--n", type=int, nargs="+", default=[2, 3, 4])
    args = parser.parse_args()
    base = audit_residual_geometry(args.rgs_bundle, args.a13_bundle, tuple(args.n))
    print(json.dumps(resolve_ab_decomposition(base), indent=2))

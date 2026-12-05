"""Archive replay retaining the full A/B codifferential-defect block.

The joint eigenproblem is generalized in sector-whitened coordinates. This is
important: the archived A and B sectors are not exactly orthogonal in the
fine-level FEEC metric. The residual metric overlap S is retained rather than
silently treating the direct sum as Euclidean-orthogonal.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigh
from scipy.sparse.linalg import splu


def _sym(A):
    A = np.asarray(A, dtype=float)
    return 0.5 * (A + A.T)


def _invsqrt_spd(G, floor=1e-12):
    values, vectors = np.linalg.eigh(_sym(G))
    if values.min() <= floor:
        raise ValueError(f"non-positive sector Gram: {values.min()}")
    return (vectors / np.sqrt(values)[None, :]) @ vectors.T


def track_cross_block_singular_channels(levels, degeneracy_tolerance=1e-7):
    """Match left/right SVD channels across levels in one fixed sector basis.

    Each C must be expressed in the same sector-whitened A/B coordinates.
    Matching maximizes the mean absolute left/right singular-vector overlap;
    absolute overlaps remove arbitrary SVD signs. Near-degenerate singular
    values are flagged because individual channels inside a degenerate cluster
    are not uniquely identifiable.
    """
    from scipy.optimize import linear_sum_assignment

    decompositions = []
    for row in sorted(levels, key=lambda item: int(item["n"])):
        C = np.asarray(row["cross_block_whitened"], dtype=float)
        if C.shape != (3, 3):
            raise ValueError("cross blocks must be 3x3")
        U, singular, Vh = np.linalg.svd(C, full_matrices=True)
        scale = max(float(singular[0]), 1e-30)
        relative_gaps = np.diff(singular) / scale
        decompositions.append({
            "n": int(row["n"]),
            "singular_values_descending": singular.tolist(),
            "left_vectors_columns": U,
            "right_vectors_columns": Vh.T,
            "rank": int(np.count_nonzero(singular > 1e-11)),
            "minimum_relative_adjacent_gap": (
                float(np.min(np.abs(relative_gaps))) if len(relative_gaps) else 0.0
            ),
        })

    transitions = []
    excluded_transitions = []
    for left, right in zip(decompositions[:-1], decompositions[1:]):
        identifiable = (
            left["rank"] == 3 and right["rank"] == 3
            and left["minimum_relative_adjacent_gap"] > degeneracy_tolerance
            and right["minimum_relative_adjacent_gap"] > degeneracy_tolerance
        )
        if not identifiable:
            excluded_transitions.append({
                "from_n": left["n"], "to_n": right["n"],
                "reason": "rank-deficient or singular-value-degenerate endpoint",
            })
            continue
        UL, UR = left["left_vectors_columns"], right["left_vectors_columns"]
        VL, VR = left["right_vectors_columns"], right["right_vectors_columns"]
        overlap_left = np.abs(UL.T @ UR)
        overlap_right = np.abs(VL.T @ VR)
        score = 0.5 * (overlap_left + overlap_right)
        source_idx, target_idx = linear_sum_assignment(-score)
        matches = []
        for i, j in zip(source_idx, target_idx):
            ol, or_ = float(overlap_left[i, j]), float(overlap_right[i, j])
            matches.append({
                "from_channel": int(i + 1),
                "to_channel": int(j + 1),
                "from_singular_value": float(left["singular_values_descending"][i]),
                "to_singular_value": float(right["singular_values_descending"][j]),
                "left_absolute_overlap": ol,
                "right_absolute_overlap": or_,
                "left_angle_degrees": float(np.degrees(np.arccos(np.clip(ol, 0.0, 1.0)))),
                "right_angle_degrees": float(np.degrees(np.arccos(np.clip(or_, 0.0, 1.0)))),
                "mean_absolute_overlap": 0.5 * (ol + or_),
            })
        transitions.append({
            "from_n": left["n"],
            "to_n": right["n"],
            "channel_assignment": matches,
            "all_channels_identifiable_at_gap_tolerance": True,
            "minimum_mean_channel_overlap": float(min(
                item["mean_absolute_overlap"] for item in matches
            )),
            "mean_channel_overlap": float(np.mean([
                item["mean_absolute_overlap"] for item in matches
            ])),
        })

    return {
        "coordinate_convention": (
            "SVD vectors are computed directly from C_n in the common "
            "sector-whitened A/B coordinates; no level-dependent principal-axis "
            "basis is inserted before comparing directions."
        ),
        "matching_rule": (
            "Hungarian assignment maximizing the mean of absolute left and "
            "right singular-vector overlaps; absolute values quotient SVD sign flips."
        ),
        "degeneracy_tolerance": float(degeneracy_tolerance),
        "levels": [{
            "n": item["n"],
            "rank": item["rank"],
            "singular_values_descending": item["singular_values_descending"],
            "minimum_relative_adjacent_gap": item["minimum_relative_adjacent_gap"],
        } for item in decompositions],
        "adjacent_level_transport": transitions,
        "excluded_adjacent_transitions": excluded_transitions,
        "interpretation_limit": (
            "Finite-level directional stability only; this does not establish "
            "a continuum limit, a physical channel, or asymptotic convergence."
        ),
    }


def analyze_joint_sector_operator(G, H, zero_tolerance=1e-11):
    """Analyze H x=lambda G x while preserving the named A/B sector split.

    G is the coarse triplet metric and H=(RY)^T M0f (RY). Each sector is
    whitened by its own diagonal Gram block. The off-diagonal metric overlap
    S is retained, giving Gs=[[I,S],[S.T,I]]. Joint modes solve Hs z=lambda
    Gs z and are Gs-normalized. Their A/B diagonal contributions and metric
    interference term sum to one; these are not probabilities.
    """
    G, H = _sym(G), _sym(H)
    if G.shape != (6, 6) or H.shape != (6, 6):
        raise ValueError("G and H must be 6x6")
    WA, WB = _invsqrt_spd(G[:3, :3]), _invsqrt_spd(G[3:, 3:])
    T = np.zeros((6, 6))
    T[:3, :3], T[3:, 3:] = WA, WB
    S = WA @ G[:3, 3:] @ WB
    Gs = np.block([[np.eye(3), S], [S.T, np.eye(3)]])
    Hs = _sym(T @ H @ T)
    values, vectors = eigh(Hs, Gs)
    values = np.maximum(values, 0.0)

    A, B, C = Hs[:3, :3], Hs[3:, 3:], Hs[:3, 3:]
    UA, evalA = None, None
    evalA, UA = np.linalg.eigh(A)
    evalB, UB = np.linalg.eigh(B)
    Cprincipal = UA.T @ C @ UB
    Uc, cross_singular, Vhc = np.linalg.svd(Cprincipal, full_matrices=True)

    mode_rows = []
    for k, value in enumerate(values):
        z = vectors[:, k]
        za, zb = z[:3], z[3:]
        a = float(za @ za)
        b = float(zb @ zb)
        interference = float(2.0 * za @ S @ zb)
        residual = Hs @ z - value * (Gs @ z)
        residual_scale = max(
            np.linalg.norm(Hs, "fro") * np.linalg.norm(z)
            + abs(value) * np.linalg.norm(Gs, "fro") * np.linalg.norm(z),
            1e-30,
        )
        identifiable = bool(value > zero_tolerance)
        mode_rows.append({
            "mode_index_ascending": int(k),
            "eigenvalue": float(value),
            "singular_value": float(np.sqrt(value)),
            "A_diagonal_metric_contribution": a if identifiable else None,
            "B_diagonal_metric_contribution": b if identifiable else None,
            "AB_metric_interference_contribution": interference if identifiable else None,
            "normalization_check": (a + b + interference) if identifiable else None,
            "A_principal_axis_component_weights": (
                (UA.T @ za) ** 2).tolist() if identifiable else None,
            "B_principal_axis_component_weights": (
                (UB.T @ zb) ** 2).tolist() if identifiable else None,
            "joint_eigenvector_identifiable": identifiable,
            "relative_generalized_eigen_residual": (
                float(np.linalg.norm(residual) / residual_scale)),
        })

    Gorth = vectors.T @ Gs @ vectors
    joint_eigenvalues = values.tolist()
    cross_norm = float(np.linalg.norm(C, "fro"))
    denominator = float(np.sqrt(max(np.trace(A), 0.0) * max(np.trace(B), 0.0)))
    return {
        "joint_rank": int(np.count_nonzero(values > zero_tolerance)),
        "joint_eigenvalues_ascending": joint_eigenvalues,
        "joint_singular_values_descending": np.sqrt(values[::-1]).tolist(),
        "joint_trace": float(np.sum(values)),
        "joint_trace_square": float(np.sum(values ** 2)),
        "joint_determinant": float(np.prod(values)),
        "joint_eigenvectors_sector_whitened_columns": vectors.tolist(),
        "joint_generalized_eigen_residual_max": float(max(
            (row["relative_generalized_eigen_residual"] for row in mode_rows),
            default=0.0)),
        "joint_G_orthonormality_frobenius_defect": float(
            np.linalg.norm(Gorth - np.eye(6), "fro")),
        "sector_whitened_joint_operator": Hs.tolist(),
        "sector_whitened_joint_metric": Gs.tolist(),
        "sector_whitened_metric_cross_block": S.tolist(),
        "A_block": A.tolist(),
        "B_block": B.tolist(),
        "A_principal_eigenvalues": evalA.tolist(),
        "A_principal_axes_columns": UA.tolist(),
        "B_principal_eigenvalues": evalB.tolist(),
        "B_principal_axes_columns": UB.tolist(),
        "cross_block_whitened": C.tolist(),
        "cross_block_frobenius": cross_norm,
        "cross_block_relative_geometric_mean_sector_trace": (
            cross_norm / denominator if denominator > zero_tolerance else 0.0),
        "cross_block_singular_values_descending": cross_singular.tolist(),
        "cross_block_left_singular_vectors_in_principal_basis": Uc.tolist(),
        "cross_block_right_singular_vectors_in_principal_basis": Vhc.T.tolist(),
        "cross_block_left_singular_vectors_sector_whitened": (UA @ Uc).tolist(),
        "cross_block_right_singular_vectors_sector_whitened": (UB @ Vhc.T).tolist(),
        "cross_block_in_sector_principal_axes": Cprincipal.tolist(),
        "joint_mode_sector_contributions_ascending": mode_rows,
        "limits": [
            "The sector contributions use the diagonal sector metric terms plus an explicit A/B metric-interference term; they are not probabilities.",
            "At a zero eigenvalue the eigenspace is not identifiable, so no mode-mixing interpretation is assigned.",
            "Eigenvector and principal-axis signs are arbitrary.",
        ],
    }


def audit_archived_joint_ab_replay(rgs_bundle, a13_bundle, n_values=(1, 2, 3, 4, 5, 6, 7, 8),
                                   source_report=None):
    from scripts.audit_rgs_q6_anisotropic_triplets import _load_archives
    from scripts.audit_q6_feec_commuting_prolongation import build_commuting_prolongations
    from scripts.audit_q6_feec_mass_isometry import assemble_l2_masses

    archive, Q, _, _, hashes = _load_archives(rgs_bundle, a13_bundle)
    JA = np.asarray(archive["J_A"], dtype=float)
    JB = np.asarray(archive["J_B"], dtype=float)
    Y = np.column_stack((Q @ JA, Q @ JB))
    coarse, _, _, _, _ = build_commuting_prolongations(1)
    M0c, M1c, _ = assemble_l2_masses(coarse)
    G = _sym(Y.T @ (M1c @ Y))
    d0c = coarse.d0.astype(float)
    delta_c = splu(M0c.tocsc()).solve(d0c.T @ (M1c @ Y))

    source_levels = {}
    if source_report:
        source = json.loads(Path(source_report).read_text(encoding="utf-8"))
        source_levels = {int(row["n"]): row for row in source["levels"]}

    rows = []
    for n in n_values:
        _, fine, P0, P1, _ = build_commuting_prolongations(int(n))
        I0 = P0.astype(float) / (int(n) ** 2)
        I1 = P1.astype(float) / (int(n) ** 2)
        M0f, M1f, _ = assemble_l2_masses(fine)
        Yf = I1 @ Y
        delta_f = splu(M0f.tocsc()).solve(
            fine.d0.astype(float).T @ (M1f @ Yf))
        remainder = delta_f - I0 @ delta_c
        H = _sym(remainder.T @ (M0f @ remainder))
        row = {"n": int(n), **analyze_joint_sector_operator(G, H)}
        row["cell_counts"] = list(fine.cell_counts)
        if int(n) in source_levels:
            src = source_levels[int(n)]
            expected = np.asarray(src["singular_values_descending"], dtype=float)
            actual = np.asarray(row["joint_singular_values_descending"], dtype=float)
            row["source_report_singular_value_max_abs_difference"] = float(
                np.max(np.abs(expected - actual)))
            row["source_report_cross_frobenius_abs_difference"] = abs(
                float(src["AB_cross_frobenius"]) - row["cross_block_frobenius"])
        rows.append(row)

    compared_rows = [
        row for row in rows
        if "source_report_singular_value_max_abs_difference" in row
        and "source_report_cross_frobenius_abs_difference" in row
    ]
    source_comparison_ok = bool(compared_rows) and all(
        max(row["source_report_singular_value_max_abs_difference"],
            row["source_report_cross_frobenius_abs_difference"]) < 1e-7
        for row in compared_rows
    )
    return {
        "title": "RGS-Q6 full A/B codifferential-defect block and joint modes",
        "status": "ARCHIVE_REPLAYED_FULL_BLOCKS_AND_JOINT_MODES; FINITE_LEVEL_ONLY",
        "archive_hashes": hashes,
        "definition": {
            "defect": "R = delta_f I1 - I0 delta_c",
            "restricted_map": "R Y6, Y6=[Q_tangent J_A | Q_tangent J_B]",
            "quadratic_form": "H=(R Y6)^T M0f (R Y6)",
            "coarse_gram": "G=Y6^T M1c Y6",
            "sector_whitening": "W_A=G_AA^{-1/2}, W_B=G_BB^{-1/2}",
            "sector_metric": "Gs=[[I,S],[S.T,I]], S=W_A G_AB W_B",
            "joint_problem": "Hs z=lambda Gs z, z.T Gs z=1",
            "cross_block": "C=(W_A H_AB W_B); singular values and SVD vectors are reported",
            "sector_contributions": "A=||z_A||^2, B=||z_B||^2, interference=2 z_A.T S z_B; A+B+interference=1",
        },
        "levels": rows,
        "cross_channel_transport": track_cross_block_singular_channels(rows),
        "source_reconciliation": {
            "source_report_supplied": bool(source_report),
            "source_report_covered_levels": sorted(source_levels),
            "replayed_levels_compared": [int(row["n"]) for row in compared_rows],
            "all_compared_levels_within_1e_7": source_comparison_ok,
            "note": "Levels absent from the source report are not counted as reconciled.",
        },
        "all_source_reconciliations_within_1e_7": source_comparison_ok,
        "epistemic_limits": [
            "Only the six archived triplet directions are analyzed.",
            "Only the explicitly requested finite refinement levels are computed; no continuum convergence or renormalization law is inferred.",
            "At n=1 the defect vanishes, so its six-dimensional zero eigenspace has no identifiable joint modes.",
            "Sector contributions are a metric decomposition with an explicit interference term, not probabilities.",
        ],
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--rgs-bundle", required=True)
    parser.add_argument("--a13-bundle", required=True)
    parser.add_argument("--source-report")
    parser.add_argument("--n", nargs="+", type=int, default=[1, 2, 3, 4, 5, 6, 7, 8])
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    report = audit_archived_joint_ab_replay(
        args.rgs_bundle, args.a13_bundle, tuple(args.n), args.source_report)
    rendered = json.dumps(report, indent=2, allow_nan=False)
    Path(args.output).write_text(rendered + chr(10), encoding="utf-8")
    print(rendered)


if __name__ == "__main__":
    main()

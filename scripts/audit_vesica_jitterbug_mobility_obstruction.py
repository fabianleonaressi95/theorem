"""Audit the one-dimensional internal mobility of the HEUREKA M_O linkage.

The full 120x120 revolute Jacobian has six global SE(3) null modes plus
the branch tangent. We remove SE(3) by restricting J to the orthogonal
complement of its six rigid-motion columns, then compute the reduced
right nullity and singular gap to the nearest independent internal motion.

This tests whether a second infinitesimal admissible direction exists.
It does not define a connection or curvature; on a one-dimensional
configuration branch every curvature two-form restricts to zero.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit_vesica_jitterbug_revolute_jacobian import (
    branch_tangent,
    jacobian_at,
    skew,
)
from scripts.audit_vesica_jitterbug_mt_revolute_jacobian import (
    branch_tangent as mt_branch_tangent,
    jacobian_at as mt_jacobian_at,
)


SAMPLES = [
    0.25,
    (3.0 - np.sqrt(5.0)) / 2.0,
    0.5,
    (np.sqrt(5.0) - 1.0) / 2.0,
    0.75,
]


def rigid_motion_matrix(poses, body_ids):
    """Six global translation/rotation twists in the 120D body-twist space."""
    G = np.zeros((120, 6), dtype=float)
    for i, body_id in enumerate(body_ids):
        origin = poses[body_id][0]
        G[6*i:6*i+3, 0:3] = np.eye(3)
        G[6*i:6*i+3, 3:6] = -skew(origin)
        G[6*i+3:6*i+6, 3:6] = np.eye(3)
    return G


def audit_sample(t: float) -> dict:
    J, poses, body_ids = jacobian_at(float(t))
    G = rigid_motion_matrix(poses, body_ids)
    q, _ = np.linalg.qr(G, mode="complete")
    Z = q[:, 6:]  # orthonormal basis modulo global SE(3)
    Jq = J @ Z

    _, singular_values, vh = np.linalg.svd(Jq, full_matrices=True)
    tolerance = max(Jq.shape) * np.finfo(float).eps * singular_values[0] * 100.0
    rank = int(np.sum(singular_values > tolerance))
    reduced_nullity = int(Z.shape[1] - rank)
    total_rank = int(np.linalg.matrix_rank(J, tol=tolerance))
    total_nullity = int(J.shape[1] - total_rank)

    branch, _, _ = branch_tangent(float(t))
    branch_reduced = Z @ (Z.T @ branch)
    branch_norm = float(np.linalg.norm(branch_reduced))
    branch_unit = branch_reduced / max(branch_norm, 1e-30)

    internal = Z @ vh[-1]
    internal /= max(float(np.linalg.norm(internal)), 1e-30)
    alignment = abs(float(branch_unit @ internal))
    branch_residual = float(np.linalg.norm(J @ branch_reduced) / max(branch_norm, 1e-30))

    if reduced_nullity == 1 and len(singular_values) >= 2:
        second_direction = Z @ vh[-2]
        second_direction /= np.linalg.norm(second_direction)
        second_direction_residual = float(np.linalg.norm(J @ second_direction))
        nearest_nonzero_singular = float(singular_values[-2])
        null_singular = float(singular_values[-1])
    else:
        second_direction_residual = None
        nearest_nonzero_singular = None
        null_singular = float(singular_values[-1])

    return {
        "t": float(t),
        "full_jacobian_shape": list(J.shape),
        "full_rank": total_rank,
        "full_nullity": total_nullity,
        "global_SE3_rank": int(np.linalg.matrix_rank(G)),
        "quotient_coordinate_dimension": int(Z.shape[1]),
        "quotient_jacobian_rank": rank,
        "internal_nullity_after_SE3_quotient": reduced_nullity,
        "quotient_rank_tolerance": float(tolerance),
        "smallest_quotient_singular_value": null_singular,
        "nearest_nonzero_quotient_singular_value": nearest_nonzero_singular,
        "second_independent_direction_constraint_residual": second_direction_residual,
        "branch_tangent_norm_after_SE3_quotient": branch_norm,
        "branch_tangent_constraint_residual": branch_residual,
        "branch_tangent_alignment_with_unique_internal_kernel": alignment,
        "one_internal_dof": bool(
            total_nullity == 7
            and np.linalg.matrix_rank(G) == 6
            and reduced_nullity == 1
            and branch_norm > 1e-8
            and alignment > 1.0 - 1e-8
            and branch_residual < 2e-7
        ),
    }



def audit_mt_sample(lam: float) -> dict:
    """Apply the same SE(3)-quotient test to the separate tetrahedral M_T branch."""
    J, poses, body_ids = mt_jacobian_at(float(lam))
    G = rigid_motion_matrix(poses, body_ids)
    q, _ = np.linalg.qr(G, mode="complete")
    Z = q[:, 6:]
    Jq = J @ Z
    _, singular_values, vh = np.linalg.svd(Jq, full_matrices=True)
    tolerance = max(Jq.shape) * np.finfo(float).eps * singular_values[0] * 100.0
    rank = int(np.sum(singular_values > tolerance))
    reduced_nullity = int(Z.shape[1] - rank)
    total_rank = int(np.linalg.matrix_rank(J, tol=tolerance))
    total_nullity = int(J.shape[1] - total_rank)

    branch, tangent_ids = mt_branch_tangent(float(lam))
    if tangent_ids != body_ids:
        raise AssertionError("M_T body ordering changed")
    branch_reduced = Z @ (Z.T @ branch)
    branch_norm = float(np.linalg.norm(branch_reduced))
    branch_unit = branch_reduced / max(branch_norm, 1e-30)
    internal = Z @ vh[-1]
    internal /= max(float(np.linalg.norm(internal)), 1e-30)
    alignment = abs(float(branch_unit @ internal))
    branch_residual = float(np.linalg.norm(J @ branch_reduced) / max(branch_norm, 1e-30))

    if reduced_nullity == 1 and len(singular_values) >= 2:
        second_direction = Z @ vh[-2]
        second_direction /= np.linalg.norm(second_direction)
        second_residual = float(np.linalg.norm(J @ second_direction))
        gap = float(singular_values[-2])
    else:
        second_residual = None
        gap = None

    return {
        "lambda": float(lam),
        "full_rank": total_rank,
        "full_nullity": total_nullity,
        "global_SE3_rank": int(np.linalg.matrix_rank(G)),
        "quotient_coordinate_dimension": int(Z.shape[1]),
        "quotient_jacobian_rank": rank,
        "internal_nullity_after_SE3_quotient": reduced_nullity,
        "nearest_nonzero_quotient_singular_value": gap,
        "second_independent_direction_constraint_residual": second_residual,
        "branch_tangent_constraint_residual": branch_residual,
        "branch_tangent_alignment_with_unique_internal_kernel": alignment,
        "one_internal_dof": bool(
            total_nullity == 7 and np.linalg.matrix_rank(G) == 6
            and reduced_nullity == 1 and branch_norm > 1e-8
            and alignment > 1.0 - 1e-8 and branch_residual < 2e-7
        ),
    }


def audit() -> dict:
    samples = [audit_sample(t) for t in SAMPLES]
    mt_lambdas = [0.1, 0.2, 1.0 / 3.0, 0.4, 0.49]
    mt_samples = [audit_mt_sample(x) for x in mt_lambdas]
    mt_endpoint_lambdas = [0.499, 0.4999, 0.49999]
    mt_endpoint_samples = [audit_mt_sample(x) for x in mt_endpoint_lambdas]
    accepted = all(
        x["one_internal_dof"]
        and x["nearest_nonzero_quotient_singular_value"] is not None
        and x["nearest_nonzero_quotient_singular_value"] > 1e-3
        for x in samples + mt_samples
    ) and all(
        x["one_internal_dof"]
        and x["nearest_nonzero_quotient_singular_value"] is not None
        and x["nearest_nonzero_quotient_singular_value"] > 1e-7
        for x in mt_endpoint_samples
    ) and all(
        mt_endpoint_samples[i+1]["nearest_nonzero_quotient_singular_value"]
        < mt_endpoint_samples[i]["nearest_nonzero_quotient_singular_value"]
        for i in range(len(mt_endpoint_samples)-1)
    )
    return {
        "status": "PASS" if accepted else "FAIL",
        "model": "ideal Stachel HEUREKA: separate octahedral M_O and tetrahedral M_T branches, each with 8 panels, 12 binary DAP links, 24 revolute joints",
        "method": (
            "QR quotient by the six global SE(3) twist modes; SVD of J restricted "
            "to the orthogonal complement; compare its unique null vector with "
            "the independently finite-differenced M_O branch tangent"
        ),
        "interpretation": (
            "The constrained M_O model has one internal infinitesimal direction "
            "at the audited configurations. A second independent admissible "
            "internal tangent is absent; the nearest independent direction has "
            "a nonzero linearized constraint residual."
        ),
        "curvature_scope": (
            "A two-form curvature restricts identically to zero on a one-dimensional "
            "base. A nontrivial curvature audit requires a genuinely two-dimensional "
            "admissible configuration family, not a second parameter appended off-constraint."
        ),
        "epistemic_status": (
            "NUMERICAL_INFINITESIMAL_MOBILITY_AUDIT_AT_FIVE_M_O_CONFIGURATIONS; "
            "NOT_A_GLOBAL_FINITE_MOBILITY_PROOF; NO_NONZERO_CURVATURE_CLAIM"
        ),
        "M_O_samples": samples,
        "M_T_samples": mt_samples,
        "M_T_endpoint_approach_samples": mt_endpoint_samples,
        "branch_comparison": "Both separately audited branches have one internal infinitesimal DOF at their sampled configurations; they are two one-dimensional branches, not a two-dimensional smooth admissible family.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--t", type=float, default=None)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()
    report = audit() if args.t is None else {"status": "PASS", "M_O_samples": [audit_sample(args.t)]}
    if args.t is not None and not report["M_O_samples"][0]["one_internal_dof"]:
        report["status"] = "FAIL"
    rendered = json.dumps(report, indent=2)
    if args.output:
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    if report["status"] != "PASS":
        raise SystemExit("HEUREKA quotient mobility obstruction audit failed")


if __name__ == "__main__":
    main()

"""Identify the complete nullspace of the 20-body/24-hinge Stachel Jacobian.

The test compares the full numerical kernel with the span of six global SE(3)
motions and the independently reconstructed Stachel branch tangent. It does
not infer the kernel dimension from the branch tangent alone.
"""
from __future__ import annotations

import json
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit_vesica_jitterbug_revolute_jacobian import (
    branch_tangent, jacobian_at,
)


def skew(x: np.ndarray) -> np.ndarray:
    x, y, z = np.asarray(x, dtype=float)
    return np.array([[0.0, -z, y], [z, 0.0, -x], [-y, x, 0.0]])


def global_rigid_modes(poses, body_ids) -> np.ndarray:
    modes = np.zeros((120, 6), dtype=float)
    for i, body_id in enumerate(body_ids):
        origin = poses[body_id][0]
        modes[6*i:6*i+3, :3] = np.eye(3)
        modes[6*i:6*i+3, 3:] = -skew(origin)
        modes[6*i+3:6*i+6, 3:] = np.eye(3)
    return modes


def orthonormal_columns(matrix: np.ndarray, tolerance: float = 1e-10) -> np.ndarray:
    u, singular, _ = np.linalg.svd(matrix, full_matrices=False)
    if singular.size == 0:
        return np.zeros((matrix.shape[0], 0))
    rank = int(np.sum(singular > tolerance * singular[0]))
    return u[:, :rank]


def audit_sample(t: float) -> dict:
    J, poses, body_ids = jacobian_at(t)
    _, singular, vh = np.linalg.svd(J, full_matrices=True)
    rank_tol = max(J.shape) * np.finfo(float).eps * singular[0] * 100.0
    rank = int(np.sum(singular > rank_tol))
    nullity = J.shape[1] - rank
    numerical_kernel = vh[rank:].T

    tangent, _, tangent_ids = branch_tangent(t)
    if tangent_ids != body_ids:
        raise AssertionError("body ordering differs between Jacobian and branch tangent")
    expected_generators = np.column_stack((global_rigid_modes(poses, body_ids), tangent))
    expected_basis = orthonormal_columns(expected_generators)
    kernel_basis = orthonormal_columns(numerical_kernel)

    if expected_basis.shape[1] != 7:
        raise AssertionError(
            f"expected six independent SE(3) modes plus one branch mode; "
            f"got dimension {expected_basis.shape[1]}"
        )
    if kernel_basis.shape[1] != nullity:
        raise AssertionError("SVD kernel basis dimension disagrees with computed nullity")

    overlap = expected_basis.T @ kernel_basis
    cosines = np.linalg.svd(overlap, compute_uv=False)
    projector_defect = float(
        np.linalg.norm(
            expected_basis @ expected_basis.T - kernel_basis @ kernel_basis.T,
            ord="fro",
        ) / np.sqrt(2.0 * max(nullity, 1))
    )
    expected_residual = float(
        np.linalg.norm(J @ expected_basis, ord="fro")
        / max(np.linalg.norm(J, ord="fro"), 1e-30)
    )
    kernel_residual = float(
        np.linalg.norm(J @ kernel_basis, ord="fro")
        / max(np.linalg.norm(kernel_basis, ord="fro"), 1e-30)
    )
    min_principal_cosine = float(np.min(cosines)) if cosines.size else 0.0
    identified = (
        rank == 113 and nullity == 7
        and min_principal_cosine > 1.0 - 2e-5
        and projector_defect < 2e-5
        and expected_residual < 2e-5
        and kernel_residual < 2e-5
    )
    return {
        "t": float(t),
        "jacobian_shape": list(J.shape),
        "rank_tolerance": float(rank_tol),
        "rank": rank,
        "nullity": nullity,
        "expected_generator_count": 7,
        "expected_generator_rank": int(expected_basis.shape[1]),
        "numerical_kernel_rank": int(kernel_basis.shape[1]),
        "principal_cosines_expected_vs_kernel": cosines.tolist(),
        "minimum_principal_cosine": min_principal_cosine,
        "normalized_projector_frobenius_defect": projector_defect,
        "expected_generators_relative_residual": expected_residual,
        "numerical_kernel_relative_residual": kernel_residual,
        "identifies_kernel_as_SE3_plus_Stachel": bool(identified),
        "smallest_nonzero_singular_value": float(singular[rank-1]),
        "largest_null_singular_value": float(singular[rank]) if rank < len(singular) else 0.0,
    }


def audit() -> dict:
    samples = [0.25, (3.0 - np.sqrt(5.0))/2.0, 0.5,
               (np.sqrt(5.0) - 1.0)/2.0, 0.75]
    reports = [audit_sample(t) for t in samples]
    return {
        "status": "PASS" if all(x["identifies_kernel_as_SE3_plus_Stachel"] for x in reports) else "FAIL",
        "model": "20 rigid bodies (8 triangular panels + 12 DAP sectors), 24 ideal revolute joints",
        "question": "Does the entire 120x120 Jacobian kernel contain only six global rigid motions and the known Stachel branch tangent?",
        "interpretation": (
            "At the sampled configurations, the numerical kernel is compared as a "
            "subspace—not merely by checking that one known tangent lies in it—with "
            "the seven-dimensional span of global SE(3) generators and the reconstructed "
            "Stachel branch tangent."
        ),
        "scope": (
            "A finite-sample numerical local-rank/subspace audit of the declared ideal "
            "hinge model. It is not a global rigidity theorem, does not exclude singular "
            "configurations between samples, and does not validate a physical/CAD assembly."
        ),
        "epistemic_status": "NUMERICALLY_VERIFIED_KERNEL_IDENTIFICATION_AT_FIVE_SAMPLES; NOT GLOBAL MOBILITY PROOF",
        "samples": reports,
    }


def main() -> None:
    report = audit()
    print(json.dumps(report, indent=2))
    if report["status"] != "PASS":
        raise SystemExit("full Jacobian kernel identification failed")


if __name__ == "__main__":
    main()

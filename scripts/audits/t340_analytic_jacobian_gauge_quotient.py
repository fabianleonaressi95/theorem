#!/usr/bin/env python3
"""T340: analytic differential and SE(3)-gauge quotient audit for T323.

Builds the 120x120 instantaneous revolute-constraint Jacobian directly from
rigid-body twists and frozen body-local hinge data. Unlike T337/T338, this
does not finite-difference the constraint map to construct its Jacobian.
The geometry and SVD are still floating-point; this is not an exact-rank
certificate or a proof of integrability of every tangent direction.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit_vesica_jitterbug_revolute_jacobian import (
    branch_tangent,
    configuration,
)
from scripts.audits.t323_nonlinear_se20_constraint_map import (
    body_local_joint_data,
    nonlinear_constraints,
)

SAMPLES = (0.25, 0.5, 0.75)
RANK_FACTOR = 100.0


def unit(x):
    x = np.asarray(x, dtype=float)
    n = float(np.linalg.norm(x))
    if n < 1.0e-14:
        raise ValueError("cannot normalize a zero vector")
    return x / n


def skew(x):
    a, b, c = np.asarray(x, dtype=float)
    return np.array([[0.0, -c, b], [c, 0.0, -a], [-b, a, 0.0]])


def analytic_revolute_jacobian(poses, body_ids, records):
    """Five exact-form differential rows per hinge, evaluated numerically.

    Twist convention: [world velocity of body origin, world angular velocity].
    Rows are 3 point-coincidence equations and 2 relative-angular equations.
    """
    index = {body: i for i, body in enumerate(body_ids)}
    rows = []
    max_point_gap = 0.0
    max_axis_sine = 0.0
    for rec in records:
        panel, dap = rec["panel_id"], rec["dap_id"]
        op, Rp = poses[panel]
        od, Rd = poses[dap]
        op, Rp = np.asarray(op), np.asarray(Rp)
        od, Rd = np.asarray(od), np.asarray(Rd)
        pp = op + Rp @ rec["panel_point"]
        pd = od + Rd @ rec["dap_point"]
        rp, rd = pp - op, pd - od
        ap = unit(Rp @ rec["panel_axis"])
        ad = unit(Rd @ rec["dap_axis"])
        axis = unit(ap + ad)
        max_point_gap = max(max_point_gap, float(np.linalg.norm(pp-pd)))
        max_axis_sine = max(max_axis_sine, float(np.linalg.norm(np.cross(ap, ad))))

        ref = np.array([1.0, 0.0, 0.0])
        if abs(float(axis @ ref)) > 0.8:
            ref = np.array([0.0, 1.0, 0.0])
        q1 = unit(np.cross(axis, ref))
        q2 = unit(np.cross(axis, q1))

        block = np.zeros((5, 120), dtype=float)
        ip, idap = 6*index[panel], 6*index[dap]
        block[0:3, ip:ip+3] = np.eye(3)
        block[0:3, ip+3:ip+6] = -skew(rp)
        block[0:3, idap:idap+3] = -np.eye(3)
        block[0:3, idap+3:idap+6] = skew(rd)
        block[3, ip+3:ip+6] = q1
        block[3, idap+3:idap+6] = -q1
        block[4, ip+3:ip+6] = q2
        block[4, idap+3:idap+6] = -q2
        rows.append(block)
    return np.vstack(rows), max_point_gap, max_axis_sine


def global_se3_generators(poses, body_ids):
    """Six infinitesimal global rigid motions in body-origin twist coordinates."""
    G = np.zeros((6*len(body_ids), 6), dtype=float)
    for i, body in enumerate(body_ids):
        origin = np.asarray(poses[body][0], dtype=float)
        G[6*i:6*i+3, 0:3] = np.eye(3)
        G[6*i:6*i+3, 3:6] = -skew(origin)
        G[6*i+3:6*i+6, 3:6] = np.eye(3)
    return G


def numerical_rank_and_kernel(J):
    _, singular, vh = np.linalg.svd(J, full_matrices=True)
    threshold = max(J.shape) * np.finfo(float).eps * float(singular[0]) * RANK_FACTOR
    rank = int(np.sum(singular > threshold))
    return rank, singular, vh[rank:, :], threshold


def quotient_internal_direction(null_basis, gauge_basis):
    # The nullspace contains the six-dimensional global SE(3) orbit.
    # Its orthogonal complement to that orbit should be one-dimensional.
    # SVD returns a row-basis (7, 120); transpose it to column
    # vectors before projecting away the six-dimensional gauge subspace.
    kernel_basis = null_basis.T
    residual = kernel_basis - gauge_basis @ (gauge_basis.T @ kernel_basis)
    u, s, _ = np.linalg.svd(residual, full_matrices=False)
    if len(s) != 7 or s[0] < 1.0e-8 or s[1] > 1.0e-7 * s[0]:
        raise AssertionError(f"kernel/gauge quotient is not one-dimensional: {s}")
    direction = u[:, 0]
    return direction / np.linalg.norm(direction), s


def audit_sample(t, body_ids, records):
    poses, _ = configuration(t)
    F = nonlinear_constraints(poses, body_ids, records)
    J, point_gap, axis_sine = analytic_revolute_jacobian(poses, body_ids, records)
    rank, singular, null_basis, threshold = numerical_rank_and_kernel(J)
    if rank != 113 or null_basis.shape != (7, 120):
        raise AssertionError(f"expected rank/nullity 113/7, got {rank}/{120-rank}")

    G = global_se3_generators(poses, body_ids)
    Qg, _ = np.linalg.qr(G)
    gauge_residual = float(np.linalg.norm(J @ Qg, ord=2))
    internal, quotient_singular = quotient_internal_direction(null_basis, Qg)

    # T321's explicit M_O branch derivative is sampled by a centered difference.
    # This tests that its non-rigid tangent agrees with the unique quotient
    # direction; the Jacobian itself above is analytic-form, not FD-built.
    tangent, _, tangent_ids = branch_tangent(t, eps=2.0e-6)
    if tangent_ids != body_ids:
        raise AssertionError("body ordering mismatch in branch tangent")
    coeff, *_ = np.linalg.lstsq(G, tangent, rcond=None)
    branch_nonrigid = tangent - G @ coeff
    branch_norm = float(np.linalg.norm(branch_nonrigid))
    if branch_norm < 1.0e-8:
        raise AssertionError("sampled M_O branch tangent collapsed into global gauge")
    branch_unit = branch_nonrigid / branch_norm
    alignment = abs(float(branch_unit @ internal))
    branch_residual = float(np.linalg.norm(J @ branch_unit) / max(np.linalg.norm(J, ord=2), 1.0))

    return {
        "t": t,
        "constraint_inf_norm": float(np.linalg.norm(F, ord=np.inf)),
        "analytic_form_jacobian_shape": list(J.shape),
        "numerical_rank": rank,
        "numerical_nullity": 120-rank,
        "rank_threshold": threshold,
        "smallest_retained_singular_value": float(singular[rank-1]),
        "largest_discarded_singular_value": float(singular[rank]),
        "global_SE3_generator_count": 6,
        "global_SE3_basis_residual_spectral_norm": gauge_residual,
        "non_gauge_kernel_dimension": 1,
        "kernel_gauge_quotient_singular_values": quotient_singular.tolist(),
        "max_hinge_point_gap": point_gap,
        "max_hinge_axis_cross_norm": axis_sine,
        "M_O_branch_tangent_nonrigid_norm": branch_norm,
        "M_O_branch_tangent_alignment_with_quotient_direction": alignment,
        "M_O_branch_tangent_relative_jacobian_residual": branch_residual,
    }


def audit():
    body_ids, records = body_local_joint_data(0.5)
    if len(body_ids) != 20 or len(records) != 24:
        raise AssertionError("T323 model cardinalities changed")
    samples = [audit_sample(t, body_ids, records) for t in SAMPLES]
    checks = {
        "all_constraint_residuals_below_2e-8": all(x["constraint_inf_norm"] < 2e-8 for x in samples),
        "rank_113_nullity_7_at_all_samples": all(x["numerical_rank"] == 113 and x["numerical_nullity"] == 7 for x in samples),
        "six_global_SE3_modes_annihilated": all(x["global_SE3_basis_residual_spectral_norm"] < 2e-8 for x in samples),
        "one_dimensional_non_gauge_quotient": all(x["non_gauge_kernel_dimension"] == 1 for x in samples),
        "MO_branch_tangent_matches_quotient": all(x["M_O_branch_tangent_alignment_with_quotient_direction"] > 0.999 for x in samples),
        "MO_branch_tangent_is_kernel_direction": all(x["M_O_branch_tangent_relative_jacobian_residual"] < 2e-6 for x in samples),
    }
    return {
        "status": "PASS" if all(checks.values()) else "FAIL",
        "audit": "T340 analytic-form Jacobian and SE(3) gauge quotient",
        "model": "20 rigid bodies, 24 revolute joints, 120 scalar constraints",
        "differential": "closed-form rigid-body twist derivative evaluated at floating-point poses",
        "rank_status": "NUMERIC_SVD_RANK_NOT_EXACT_CERTIFICATE",
        "checks": checks,
        "samples": samples,
        "interpretation": (
            "At the tested regular M_O configurations, the analytic-form "
            "instantaneous constraint Jacobian has numerical rank 113. Its "
            "seven-dimensional numerical kernel contains the six global SE(3) "
            "gauge directions and one non-gauge direction. The sampled M_O "
            "branch tangent aligns with that quotient direction. This is a "
            "local regular-branch compatibility result only; it does not prove "
            "that every tangent direction integrates, classify singular strata, "
            "or connect M_O to M_T."
        ),
        "epistemic_status": (
            "ANALYTIC_FORM_DIFFERENTIAL; NUMERIC_POSE_EVALUATION_AND_SVD; "
            "LOCAL_MO_BRANCH_TANGENT_COMPATIBILITY; GLOBAL_INTEGRABILITY_OPEN"
        ),
    }


if __name__ == "__main__":
    report = audit()
    print(json.dumps(report, indent=2))
    if report["status"] != "PASS":
        raise SystemExit("T340 analytic Jacobian/gauge quotient audit failed")

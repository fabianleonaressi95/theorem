#!/usr/bin/env python3
"""Full finite-pose curve audit for Stachel's M_O HEUREKA branch.

This lifts the source-derived analytical face/DAP construction to 20 rigid
body poses in SE(3), checks all 24 revolute incidences, and checks that the
analytic branch tangent belongs to the instantaneous Jacobian kernel.
It does NOT claim a continuation from M_O to M_T.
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
    configuration, jacobian_at, branch_tangent, audit_sample
)


def unit(x):
    x = np.asarray(x, dtype=float)
    n = float(np.linalg.norm(x))
    if n < 1e-14:
        raise ValueError("zero vector in pose frame")
    return x / n


def pose_residuals(t):
    poses, joints = configuration(float(t))
    point_errors, axis_errors = [], []
    for rec in joints:
        op, Rp = poses[rec["panel_id"]]
        od, Rd = poses[rec["dap_id"]]
        pp = op + Rp @ rec["panel_local_point"]
        pd = od + Rd @ rec["dap_local_point"]
        ap = unit(Rp @ rec["panel_local_axis"])
        ad = unit(Rd @ rec["dap_local_axis"])
        target = unit(rec["world_axis"])
        point_errors.append(float(np.linalg.norm(pp-pd)))
        axis_errors.append(max(
            float(np.linalg.norm(ap-target)),
            float(np.linalg.norm(ad-target)),
            float(np.linalg.norm(ap-ad)),
        ))

    side_errors = []
    # Each panel pose is recovered from the source triangle; verify its three
    # local edge lengths are all the prescribed unit bar length.
    from scripts.audit_vesica_jitterbug_stachel_reconstruction import reconstruct
    source = reconstruct(float(t))
    for data in source["face_geometry"].values():
        v = np.asarray(data["vertices"], dtype=float)
        for k in range(3):
            side_errors.append(abs(float(np.linalg.norm(v[(k+1)%3]-v[k]))-1.0))

    return {
        "t": float(t),
        "body_count": len(poses),
        "revolute_incidence_count": len(joints),
        "max_joint_point_residual": max(point_errors),
        "max_joint_axis_direction_residual": max(axis_errors),
        "max_panel_unit_side_residual": max(side_errors),
    }


def pose_step(a, b):
    pa, _ = configuration(float(a))
    pb, _ = configuration(float(b))
    max_translation = 0.0
    max_rotation_frobenius = 0.0
    for key in pa:
        oa, Ra = pa[key]
        ob, Rb = pb[key]
        max_translation = max(max_translation, float(np.linalg.norm(ob-oa)))
        max_rotation_frobenius = max(
            max_rotation_frobenius, float(np.linalg.norm(Rb-Ra, ord="fro"))
        )
    return max_translation, max_rotation_frobenius


def audit():
    # Dense deterministic sweep over the physical open M_O parameter interval.
    count = 1001
    ts = np.linspace(0.001, 0.999, count)
    reports = [pose_residuals(t) for t in ts]
    max_point = max(x["max_joint_point_residual"] for x in reports)
    max_axis = max(x["max_joint_axis_direction_residual"] for x in reports)
    max_side = max(x["max_panel_unit_side_residual"] for x in reports)

    max_dt = float(ts[1]-ts[0])
    step_translations, step_rotations = [], []
    for a, b in zip(ts[:-1], ts[1:]):
        dt, dr = pose_step(a, b)
        step_translations.append(dt)
        step_rotations.append(dr)

    tangent_samples = [0.125, 0.25, 0.375, 0.5, 0.625, 0.75, 0.875]
    tangent_reports = [audit_sample(t) for t in tangent_samples]
    tangent_ok = all(
        x["rank"] == 113 and x["nullity"] == 7
        and x["branch_tangent_relative_constraint_residual"] < 2e-5
        and x["branch_tangent_after_SE3_quotient_relative_residual"] < 2e-5
        for x in tangent_reports
    )
    pose_ok = (
        all(x["body_count"] == 20 and x["revolute_incidence_count"] == 24 for x in reports)
        and max_point < 1e-10 and max_axis < 1e-10 and max_side < 1e-10
    )
    return {
        "status": "PASS" if pose_ok and tangent_ok else "FAIL",
        "model": "full 20-body Stachel M_O finite-pose curve",
        "parameter_domain_audited": [float(ts[0]), float(ts[-1])],
        "dense_pose_samples": count,
        "bodies": 20,
        "revolute_incidences": 24,
        "scalar_revolute_constraints": 120,
        "max_joint_point_residual": max_point,
        "max_joint_axis_direction_residual": max_axis,
        "max_panel_unit_side_residual": max_side,
        "max_translation_step_between_adjacent_samples": max(step_translations),
        "max_rotation_frobenius_step_between_adjacent_samples": max(step_rotations),
        "finite_difference_parameter_step": max_dt,
        "tangent_rank_checks": tangent_reports,
        "all_tangent_checks_rank_113_nullity_7_and_kernel_residual_pass": tangent_ok,
        "interpretation": (
            "The source-derived analytical M_O construction lifts to a continuous "
            "finite curve of 20 rigid-body poses satisfying all 24 revolute incidences. "
            "The sampled residuals and tangent checks are numerical regressions; the "
            "existence of the M_O curve follows from the explicit analytical pose "
            "construction. No M_O-to-M_T continuation is established."
        ),
        "epistemic_status": "ANALYTIC_M_O_POSE_FAMILY; NUMERIC_DENSE_REGRESSION; M_O_TO_M_T_CONTINUATION_OPEN"
    }


if __name__ == "__main__":
    result = audit()
    print(json.dumps(result, indent=2))
    if result["status"] != "PASS":
        raise SystemExit("T321 full M_O pose-curve audit failed")

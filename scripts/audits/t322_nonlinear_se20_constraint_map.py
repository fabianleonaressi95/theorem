#!/usr/bin/env python3
"""Nonlinear SE(3)^20 revolute-constraint map for Stachel's M_O mechanism.

T322 freezes the body-local hinge data at one reference pose and evaluates the
actual finite-pose constraint map F: SE(3)^20 -> R^120. It checks that the
T321 analytical M_O family lies in this one fixed configuration variety.
This is a formulation and local-rank regression, not a global M_O-to-M_T solve.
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

from scripts.audit_vesica_jitterbug_revolute_jacobian import configuration


def unit(x):
    x = np.asarray(x, dtype=float)
    n = float(np.linalg.norm(x))
    if n < 1e-14:
        raise ValueError("zero vector")
    return x / n


def body_local_joint_data(t_ref=0.5):
    poses, joints = configuration(float(t_ref))
    records = []
    for j in joints:
        records.append({
            "panel_id": j["panel_id"],
            "dap_id": j["dap_id"],
            "panel_point": np.asarray(j["panel_local_point"], dtype=float),
            "dap_point": np.asarray(j["dap_local_point"], dtype=float),
            "panel_axis": unit(j["panel_local_axis"]),
            "dap_axis": unit(j["dap_local_axis"]),
        })
    body_ids = sorted(poses, key=lambda x: (x[0], x[1]))
    return body_ids, records


def nonlinear_constraints(poses, body_ids, records):
    """Return 120 residuals: 3 point + 2 revolute-axis equations per joint."""
    out = []
    for j in records:
        op, Rp = poses[j["panel_id"]]
        od, Rd = poses[j["dap_id"]]
        pp = op + Rp @ j["panel_point"]
        pd = od + Rd @ j["dap_point"]
        ap = unit(Rp @ j["panel_axis"])
        ad = unit(Rd @ j["dap_axis"])
        cross = np.cross(ap, ad)
        # The panel's first two body-frame axes span the plane perpendicular
        # to its hinge axis; these are the two independent angular equations.
        q1, q2 = Rp[:, 0], Rp[:, 1]
        out.extend((pp-pd).tolist())
        out.extend((float(cross @ q1), float(cross @ q2)))
    return np.asarray(out, dtype=float)


def local_data_drift(t, ref_records):
    _, joints = configuration(float(t))
    if len(joints) != len(ref_records):
        raise AssertionError("joint ordering/count changed")
    errors = []
    for a, b in zip(ref_records, joints):
        errors.extend([
            np.linalg.norm(a["panel_point"]-b["panel_local_point"]),
            np.linalg.norm(a["dap_point"]-b["dap_local_point"]),
            min(np.linalg.norm(a["panel_axis"]-b["panel_local_axis"]),
                np.linalg.norm(a["panel_axis"]+b["panel_local_axis"])),
            min(np.linalg.norm(a["dap_axis"]-b["dap_local_axis"]),
                np.linalg.norm(a["dap_axis"]+b["dap_local_axis"])),
        ])
    return float(max(errors))


def exp_so3(w):
    w = np.asarray(w, dtype=float)
    theta = float(np.linalg.norm(w))
    if theta < 1e-14:
        return np.eye(3) + skew(w)
    K = skew(w/theta)
    return np.eye(3) + math.sin(theta)*K + (1.0-math.cos(theta))*(K@K)


def skew(x):
    a,b,c = np.asarray(x, dtype=float)
    return np.array([[0.0,-c,b],[c,0.0,-a],[-b,a,0.0]])


def perturb_pose_vector(poses, body_ids, k, amount):
    changed = dict(poses)
    body = body_ids[k//6]
    component = k%6
    origin, rotation = poses[body]
    origin = np.asarray(origin, dtype=float).copy()
    rotation = np.asarray(rotation, dtype=float).copy()
    if component < 3:
        origin[component] += amount
    else:
        w = np.zeros(3)
        w[component-3] = amount
        rotation = exp_so3(w) @ rotation
    changed[body] = (origin, rotation)
    return changed


def finite_difference_jacobian(poses, body_ids, records, eps=2e-6):
    J = np.zeros((120, 120), dtype=float)
    for k in range(120):
        plus = perturb_pose_vector(poses, body_ids, k, eps)
        minus = perturb_pose_vector(poses, body_ids, k, -eps)
        J[:, k] = (
            nonlinear_constraints(plus, body_ids, records)
            - nonlinear_constraints(minus, body_ids, records)
        )/(2.0*eps)
    return J


def audit():
    body_ids, records = body_local_joint_data(0.5)
    ts = [0.125, 0.25, 0.375, 0.5, 0.625, 0.75, 0.875]
    residuals, local_drifts, ranks = [], [], []
    for t in ts:
        poses, joints = configuration(t)
        F = nonlinear_constraints(poses, body_ids, records)
        residuals.append(float(np.linalg.norm(F, ord=np.inf)))
        local_drifts.append(local_data_drift(t, records))
        J = finite_difference_jacobian(poses, body_ids, records)
        singular = np.linalg.svd(J, compute_uv=False)
        tol = max(J.shape)*np.finfo(float).eps*float(singular[0])*100.0
        ranks.append(int(np.sum(singular > tol)))
    passed = (
        len(body_ids) == 20 and len(records) == 24
        and max(residuals) < 2e-9
        and max(local_drifts) < 2e-9
        and ranks == [113]*len(ts)
    )
    return {
        "status": "PASS" if passed else "FAIL",
        "model": "fixed-local-data nonlinear revolute constraints on SE(3)^20",
        "body_count": len(body_ids),
        "revolute_joint_count": len(records),
        "scalar_constraint_count": 5*len(records),
        "reference_parameter": 0.5,
        "parameter_samples": ts,
        "max_constraint_inf_norm": max(residuals),
        "max_body_local_joint_data_drift": max(local_drifts),
        "finite_difference_jacobian_ranks": ranks,
        "expected_rank": 113,
        "interpretation": (
            "The same fixed body-local hinge points and axis directions define "
            "one nonlinear 120-equation configuration variety, and all sampled "
            "T321 M_O poses lie on it. Finite-difference ranks are numerical. "
            "This does not establish a path from M_O to M_T or exclude other "
            "connected components/singular strata."
        ),
        "epistemic_status": "ANALYTIC_FIXED_LOCAL_MODEL_FROM_T321_POSES; NUMERIC_RESIDUAL_AND_RANK_REGRESSION; GLOBAL_CONTINUATION_OPEN"
    }


if __name__ == "__main__":
    result = audit()
    print(json.dumps(result, indent=2))
    if result["status"] != "PASS":
        raise SystemExit("T322 nonlinear SE(3)^20 constraint-map audit failed")

"""Full 20-body / 24-revolute-joint Jacobian audit along Stachel's M_T branch.

The ideal body geometry is imported from the analytical tetrahedral M_T
reconstruction. The audit checks the instantaneous revolute constraints and
the finite-difference tangent of the prescribed branch. It is not CAD or
physical metrology.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit_vesica_jitterbug_stachel_mt_reconstruction import reconstruct


def unit(x):
    x = np.asarray(x, dtype=float)
    n = float(np.linalg.norm(x))
    if n < 1e-14:
        raise ValueError("cannot normalize zero vector")
    return x / n


def skew(x):
    x, y, z = np.asarray(x, dtype=float)
    return np.array([[0.0, -z, y], [z, 0.0, -x], [-y, x, 0.0]])


def configuration(lam: float):
    source = reconstruct(lam)
    poses = {}
    panel_frames = {}
    for panel_id, data in source["panels"].items():
        vertices = np.asarray(data["vertices"], dtype=float)
        origin = vertices.mean(axis=0)
        e1 = unit(vertices[1] - vertices[0])
        normal = unit(data["geometric_outward_normal"])
        e2 = unit(np.cross(normal, e1))
        rotation = np.column_stack((e1, e2, normal))
        poses[("panel", panel_id)] = (origin, rotation)
        panel_frames[panel_id] = (origin, rotation)

    records = []
    for joint_index, joint in enumerate(source["joints"]):
        p = np.asarray(joint["point"], dtype=float)
        axis_data = joint["axes"]
        d0 = unit(axis_data[0]["direction"])
        d1 = unit(axis_data[1]["direction"])
        cosine = float(np.clip(d0 @ d1, -1.0, 1.0))
        sine = float(np.sqrt(max(0.0, 1.0 - cosine * cosine)))
        if sine < 1e-10:
            raise ValueError("DAP axes unexpectedly parallel")
        e2 = unit((d1 - cosine * d0) / sine)
        e3 = unit(np.cross(d0, e2))
        dap_rotation = np.column_stack((d0, e2, e3))
        dap_id = ("dap", joint_index)
        poses[dap_id] = (p, dap_rotation)

        for axis in axis_data:
            panel_id = axis["panel_id"]
            panel_origin, panel_rotation = panel_frames[panel_id]
            panel_local_point = panel_rotation.T @ (p - panel_origin)
            panel_local_axis = unit(
                panel_rotation.T @ np.asarray(axis["direction"], dtype=float)
            )
            dap_local_point = dap_rotation.T @ (p - p)
            dap_local_axis = unit(
                dap_rotation.T @ np.asarray(axis["direction"], dtype=float)
            )
            records.append({
                "panel_id": ("panel", panel_id),
                "dap_id": dap_id,
                "point": p,
                "panel_local_point": panel_local_point,
                "dap_local_point": dap_local_point,
                "panel_local_axis": panel_local_axis,
                "dap_local_axis": dap_local_axis,
                "world_axis": unit(axis["direction"]),
            })
    return poses, records


def joint_rows(poses, record, body_index):
    panel_id, dap_id = record["panel_id"], record["dap_id"]
    op, _ = poses[panel_id]
    od, _ = poses[dap_id]
    p = record["point"]
    rp, rd = p - op, p - od
    axis = unit(record["world_axis"])

    reference = np.array([1.0, 0.0, 0.0])
    if abs(float(axis @ reference)) > 0.8:
        reference = np.array([0.0, 1.0, 0.0])
    q1 = unit(np.cross(axis, reference))
    q2 = unit(np.cross(axis, q1))

    J = np.zeros((5, 120), dtype=float)
    ip = 6 * body_index[panel_id]
    idap = 6 * body_index[dap_id]
    J[0:3, ip:ip+3] = np.eye(3)
    J[0:3, ip+3:ip+6] = -skew(rp)
    J[0:3, idap:idap+3] = -np.eye(3)
    J[0:3, idap+3:idap+6] = skew(rd)
    J[3, ip+3:ip+6] = q1
    J[3, idap+3:idap+6] = -q1
    J[4, ip+3:ip+6] = q2
    J[4, idap+3:idap+6] = -q2
    return J


def jacobian_at(lam: float):
    poses, records = configuration(lam)
    body_ids = sorted(poses, key=lambda x: (x[0], x[1]))
    body_index = {body_id: i for i, body_id in enumerate(body_ids)}
    J = np.vstack([joint_rows(poses, rec, body_index) for rec in records])
    if J.shape != (120, 120):
        raise AssertionError(f"expected 120x120 Jacobian, got {J.shape}")
    return J, poses, body_ids


def rotation_vector(R):
    c = float(np.clip((np.trace(R) - 1.0) / 2.0, -1.0, 1.0))
    theta = float(np.arccos(c))
    vee = np.array([
        R[2, 1] - R[1, 2],
        R[0, 2] - R[2, 0],
        R[1, 0] - R[0, 1],
    ])
    if theta < 1e-8:
        return 0.5 * vee
    return (theta / (2.0 * np.sin(theta))) * vee


def branch_tangent(lam: float, eps: float = 2e-6):
    _, minus, ids_minus = jacobian_at(lam - eps)
    _, plus, ids_plus = jacobian_at(lam + eps)
    if ids_minus != ids_plus:
        raise AssertionError("body ordering changed along M_T")
    tangent = np.zeros(120)
    for i, body_id in enumerate(ids_minus):
        om, Rm = minus[body_id]
        op, Rp = plus[body_id]
        tangent[6*i:6*i+3] = (op - om) / (2.0 * eps)
        tangent[6*i+3:6*i+6] = rotation_vector(Rp @ Rm.T) / (2.0 * eps)
    return tangent, ids_minus


def audit_sample(lam: float):
    J, poses, body_ids = jacobian_at(lam)
    singular_values = np.linalg.svd(J, compute_uv=False)
    smax = float(singular_values[0])
    tol = max(J.shape) * np.finfo(float).eps * smax * 100.0
    rank = int(np.sum(singular_values > tol))
    nullity = int(J.shape[1] - rank)

    tangent, tangent_ids = branch_tangent(lam)
    if tangent_ids != body_ids:
        raise AssertionError("body ordering changed between Jacobian and tangent")
    tangent_residual = float(
        np.linalg.norm(J @ tangent) / max(np.linalg.norm(tangent), 1e-30)
    )

    G = np.zeros((120, 6))
    for i, body_id in enumerate(body_ids):
        origin = poses[body_id][0]
        G[6*i:6*i+3, 0:3] = np.eye(3)
        G[6*i:6*i+3, 3:6] = -skew(origin)
        G[6*i+3:6*i+6, 3:6] = np.eye(3)
    global_coeff, *_ = np.linalg.lstsq(G, tangent, rcond=None)
    nonrigid = tangent - G @ global_coeff
    nonrigid_norm = float(np.linalg.norm(nonrigid))
    nonrigid_residual = float(
        np.linalg.norm(J @ nonrigid) / max(nonrigid_norm, 1e-30)
    )

    return {
        "lambda": float(lam),
        "edge_division_ratio": f"{lam:.12g}:{1.0-lam:.12g}",
        "jacobian_shape": list(J.shape),
        "body_count": len(body_ids),
        "joint_count": 24,
        "scalar_constraint_count": 120,
        "rank_tolerance": tol,
        "rank": rank,
        "nullity": nullity,
        "singular_values_smallest_12": singular_values[-12:].tolist(),
        "smallest_nonzero_singular_value": (
            float(singular_values[rank-1]) if rank else 0.0
        ),
        "largest_numerical_null_singular_value": (
            float(singular_values[rank]) if rank < len(singular_values) else 0.0
        ),
        "branch_tangent_relative_constraint_residual": tangent_residual,
        "branch_tangent_nonrigid_norm": nonrigid_norm,
        "branch_tangent_after_SE3_quotient_relative_residual": nonrigid_residual,
        "matches_one_internal_dof": nullity == 7 and nonrigid_norm > 1e-7,
    }


def audit():
    samples = [0.1, 0.2, 1.0 / 3.0, 0.4, 0.49]
    reports = [audit_sample(x) for x in samples]
    return {
        "status": "PASS" if all(
            x["branch_tangent_relative_constraint_residual"] < 2e-5
            and x["branch_tangent_after_SE3_quotient_relative_residual"] < 2e-5
            and x["matches_one_internal_dof"]
            for x in reports
        ) else "FAIL",
        "model": "Stachel HEUREKA tetrahedral branch M_T: 8 panels + 12 DAP bodies + 24 revolute joints",
        "coordinates": "120 body-twist coordinates; 120 scalar revolute-joint constraints",
        "interpretation": (
            "Rank/nullity are numerical instantaneous-constraint diagnostics. "
            "The finite-difference M_T tangent is checked against the revolute "
            "constraint Jacobian. No endpoint branch matching, physical validation, "
            "or curvature is established."
        ),
        "epistemic_status": "IDEAL_STACHEL_GEOMETRY; INSTANTANEOUS_JACOBIAN_NUMERICALLY_AUDITED; NOT_CAD_OR_PHYSICAL_VALIDATION",
        "samples": reports,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lambda", dest="lam", type=float, default=None)
    parser.add_argument("--all-samples", action="store_true")
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()
    report = audit() if args.all_samples or args.lam is None else audit_sample(args.lam)
    rendered = json.dumps(report, indent=2)
    if args.output:
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    if report["status"] == "FAIL":
        raise SystemExit("M_T revolute Jacobian audit failed")
    if "matches_one_internal_dof" in report and not report["matches_one_internal_dof"]:
        raise SystemExit("M_T Jacobian does not exhibit one internal DOF")


if __name__ == "__main__":
    main()

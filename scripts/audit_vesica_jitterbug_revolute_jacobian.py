"""Full 20-body / 24-revolute-joint Jacobian audit for Stachel's HEUREKA M_O branch.

Bodies: 8 rigid triangular face-links + 12 rigid binary DAP sectors.
Each revolute joint contributes 5 instantaneous constraints: 3 point-velocity
coincidence constraints and 2 relative-angular-velocity constraints transverse
to the common axis. The resulting Jacobian is 120 x 120.

Twists use [velocity of body origin, world angular velocity]. This is a
kinematic constraint audit of the ideal analytical construction, not a CAD,
load, or dynamic model.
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

from scripts.audit_vesica_jitterbug_stachel_reconstruction import reconstruct


def unit(x):
    x = np.asarray(x, dtype=float)
    n = float(np.linalg.norm(x))
    if n < 1e-14:
        raise ValueError("cannot normalize zero vector")
    return x / n


def skew(x):
    x, y, z = np.asarray(x, dtype=float)
    return np.array([[0.0, -z, y], [z, 0.0, -x], [-y, x, 0.0]])


def face_key(value):
    if isinstance(value, str):
        value = json.loads(value)
    return tuple(int(x) for x in value)


def configuration(t: float):
    source = reconstruct(t)
    faces = {face_key(k): v for k, v in source["face_geometry"].items()}
    joints = source["joints"]
    poses = {}
    panel_frames = {}

    for face, data in faces.items():
        vertices = np.asarray(data["vertices"], dtype=float)
        origin = vertices.mean(axis=0)
        e1 = unit(vertices[1] - vertices[0])
        normal = unit(data["outward_normal"])
        e2 = unit(np.cross(normal, e1))
        rotation = np.column_stack((e1, e2, normal))
        poses[("panel", face)] = (origin, rotation)
        panel_frames[face] = (origin, rotation)

    joint_records = []
    for j_index, joint in enumerate(joints):
        p = np.asarray(joint["point"], dtype=float)
        axis_data = joint["axes"]
        d0 = unit(axis_data[0]["direction"])
        d1 = unit(axis_data[1]["direction"])
        cosine = float(np.clip(d0 @ d1, -1.0, 1.0))
        sine = float(np.sqrt(max(0.0, 1.0 - cosine*cosine)))
        if sine < 1e-10:
            raise ValueError("DAP axes unexpectedly parallel")
        e2 = unit((d1 - cosine*d0) / sine)
        e3 = unit(np.cross(d0, e2))
        dap_rotation = np.column_stack((d0, e2, e3))
        dap_id = ("dap", j_index)
        poses[dap_id] = (p, dap_rotation)

        for axis in axis_data:
            face = face_key(axis["face"])
            panel_origin, panel_rotation = panel_frames[face]
            panel_local_point = panel_rotation.T @ (p - panel_origin)
            panel_local_axis = unit(panel_rotation.T @ np.asarray(axis["direction"], dtype=float))
            dap_local_point = dap_rotation.T @ (p - p)
            dap_local_axis = unit(dap_rotation.T @ np.asarray(axis["direction"], dtype=float))
            joint_records.append({
                "panel_id": ("panel", face),
                "dap_id": dap_id,
                "point": p,
                "panel_local_point": panel_local_point,
                "dap_local_point": dap_local_point,
                "panel_local_axis": panel_local_axis,
                "dap_local_axis": dap_local_axis,
                "world_axis": unit(axis["direction"]),
            })

    return poses, joint_records


def _joint_rows(poses, record, body_index):
    panel_id, dap_id = record["panel_id"], record["dap_id"]
    op, Rp = poses[panel_id]
    od, Rd = poses[dap_id]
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

    # Point-velocity coincidence: v_p + omega_p x r_p = v_d + omega_d x r_d.
    J[0:3, ip:ip+3] = np.eye(3)
    J[0:3, ip+3:ip+6] = -skew(rp)
    J[0:3, idap:idap+3] = -np.eye(3)
    J[0:3, idap+3:idap+6] = skew(rd)

    # A revolute joint permits relative angular velocity only along its axis.
    J[3, ip+3:ip+6] = q1
    J[3, idap+3:idap+6] = -q1
    J[4, ip+3:ip+6] = q2
    J[4, idap+3:idap+6] = -q2
    return J


def jacobian_at(t: float):
    poses, joints = configuration(t)
    body_ids = sorted(poses, key=lambda x: (x[0], x[1]))
    body_index = {body_id: i for i, body_id in enumerate(body_ids)}
    rows = [_joint_rows(poses, rec, body_index) for rec in joints]
    J = np.vstack(rows)
    if J.shape != (120, 120):
        raise AssertionError(f"expected 120x120 Jacobian, got {J.shape}")
    return J, poses, body_ids


def rotation_vector(R):
    # Stable SO(3) logarithm for small finite-difference increments.
    c = float(np.clip((np.trace(R) - 1.0) / 2.0, -1.0, 1.0))
    theta = float(np.arccos(c))
    vee = np.array([R[2, 1] - R[1, 2], R[0, 2] - R[2, 0], R[1, 0] - R[0, 1]])
    if theta < 1e-8:
        return 0.5 * vee
    return (theta / (2.0 * np.sin(theta))) * vee


def branch_tangent(t: float, eps: float = 2e-6):
    _, minus, ids_minus = jacobian_at(t - eps)
    _, plus, ids_plus = jacobian_at(t + eps)
    if ids_minus != ids_plus:
        raise AssertionError("body ordering changed along M_O")
    tangent = np.zeros(120)
    origins = {}
    for i, body_id in enumerate(ids_minus):
        om, Rm = minus[body_id]
        op, Rp = plus[body_id]
        origins[body_id] = 0.5 * (om + op)
        tangent[6*i:6*i+3] = (op - om) / (2.0 * eps)
        relative = Rp @ Rm.T
        tangent[6*i+3:6*i+6] = rotation_vector(relative) / (2.0 * eps)
    return tangent, origins, ids_minus


def audit_sample(t: float):
    J, poses, body_ids = jacobian_at(t)
    singular_values = np.linalg.svd(J, compute_uv=False)
    smax = float(singular_values[0])
    tol = max(J.shape) * np.finfo(float).eps * smax * 100.0
    rank = int(np.sum(singular_values > tol))
    nullity = int(J.shape[1] - rank)

    tangent, origins, tangent_ids = branch_tangent(t)
    tangent_residual = float(np.linalg.norm(J @ tangent) / max(np.linalg.norm(tangent), 1e-30))

    # Remove the six global SE(3) modes from the path tangent.
    G = np.zeros((120, 6))
    for i, body_id in enumerate(body_ids):
        origin = poses[body_id][0]
        G[6*i:6*i+3, 0:3] = np.eye(3)
        G[6*i:6*i+3, 3:6] = -skew(origin)
        G[6*i+3:6*i+6, 3:6] = np.eye(3)
    global_coeff, *_ = np.linalg.lstsq(G, tangent, rcond=None)
    nonrigid = tangent - G @ global_coeff
    nonrigid_norm = float(np.linalg.norm(nonrigid))
    nonrigid_residual = float(np.linalg.norm(J @ nonrigid) / max(nonrigid_norm, 1e-30))

    return {
        "t": float(t),
        "jacobian_shape": list(J.shape),
        "body_count": len(body_ids),
        "joint_count": 24,
        "scalar_constraint_count": 120,
        "rank_tolerance": tol,
        "rank": rank,
        "nullity": nullity,
        "singular_values_largest_10": singular_values[:10].tolist(),
        "singular_values_smallest_12": singular_values[-12:].tolist(),
        "smallest_nonzero_singular_value": float(singular_values[rank-1]) if rank else 0.0,
        "largest_numerical_null_singular_value": float(singular_values[rank]) if rank < len(singular_values) else 0.0,
        "branch_tangent_relative_constraint_residual": tangent_residual,
        "branch_tangent_nonrigid_norm": nonrigid_norm,
        "branch_tangent_after_SE3_quotient_relative_residual": nonrigid_residual,
        "expected_special_mobility_check": {
            "expected_total_nullity_if_one_internal_dof": 7,
            "observed_total_nullity": nullity,
            "matches_one_internal_dof": nullity == 7 and nonrigid_norm > 1e-7,
        },
    }


def audit():
    samples = [0.25, (3.0-np.sqrt(5.0))/2.0, 0.5,
               (np.sqrt(5.0)-1.0)/2.0, 0.75]
    reports = [audit_sample(t) for t in samples]
    return {
        "status": "PASS" if all(
            x["branch_tangent_relative_constraint_residual"] < 2e-5
            and x["branch_tangent_after_SE3_quotient_relative_residual"] < 2e-5
            for x in reports
        ) else "FAIL",
        "model": "Stachel HEUREKA octahedral branch M_O: 8 triangular links + 12 binary DAP links + 24 revolute joints",
        "coordinates": "120 body-twist coordinates; 120 scalar revolute-joint constraints",
        "rank_interpretation": (
            "For a one-internal-DOF mechanism, the expected Jacobian nullity is 7: "
            "six global SE(3) rigid-body modes plus one internal branch tangent. "
            "The special mobility is supported only if rank=113/nullity=7 and the "
            "non-rigid branch tangent lies in the Jacobian kernel."
        ),
        "epistemic_status": "IDEAL_STACHEL_GEOMETRY; INSTANTANEOUS_JACOBIAN_NUMERICALLY_AUDITED; NOT_CAD_OR_PHYSICAL_VALIDATION",
        "samples": reports,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--t", type=float, default=None)
    parser.add_argument("--all-samples", action="store_true")
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()
    report = audit() if args.all_samples or args.t is None else audit_sample(args.t)
    rendered = json.dumps(report, indent=2)
    if args.output:
        args.output.write_text(rendered + "\\n", encoding="utf-8")
    print(rendered)
    if report["status"] == "FAIL":
        raise SystemExit("HEUREKA revolute Jacobian audit failed")
    if "matches_one_internal_dof" in report and not report["expected_special_mobility_check"]["matches_one_internal_dof"]:
        raise SystemExit("Jacobian does not exhibit the expected one-internal-DOF nullity")


if __name__ == "__main__":
    main()

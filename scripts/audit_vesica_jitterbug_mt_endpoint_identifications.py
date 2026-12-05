"""Compare labelled and identified rigid-body models at the M_T endpoint."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit_vesica_jitterbug_mt_endpoint_rank import endpoint_data, _unit
from scripts.audit_vesica_jitterbug_mt_revolute_jacobian import skew


def _joint_rows(n_dof, poses, record, body_index):
    panel_id, dap_id = record["panel_id"], record["dap_id"]
    op, od, p = poses[panel_id][0], poses[dap_id][0], record["point"]
    rp, rd = p - op, p - od
    axis = _unit(record["world_axis"])
    reference = np.array([1.0, 0.0, 0.0])
    if abs(float(axis @ reference)) > 0.8:
        reference = np.array([0.0, 1.0, 0.0])
    q1 = _unit(np.cross(axis, reference))
    q2 = _unit(np.cross(axis, q1))
    J = np.zeros((5, n_dof), dtype=float)
    ip, idap = 6 * body_index[panel_id], 6 * body_index[dap_id]
    J[0:3, ip:ip+3] = np.eye(3)
    J[0:3, ip+3:ip+6] = -skew(rp)
    J[0:3, idap:idap+3] = -np.eye(3)
    J[0:3, idap+3:idap+6] = skew(rd)
    J[3, ip+3:ip+6], J[3, idap+3:idap+6] = q1, -q1
    J[4, ip+3:ip+6], J[4, idap+3:idap+6] = q2, -q2
    return J


def assemble_variant(weld_panels=False, merge_dap_pairs=False):
    panels, joints = endpoint_data()
    face_order = sorted({tuple(panel["face"]) for panel in panels.values()})
    panel_map, poses, records = {}, {}, []

    for pid, panel in panels.items():
        face_id = tuple(panel["face"])
        body_id = ("panel", f"F{face_order.index(face_id)}") if weld_panels else pid
        panel_map[pid] = body_id
        if body_id not in poses:
            tri = np.asarray(panel["vertices"], dtype=float)
            origin = tri.mean(axis=0)
            e1 = _unit(tri[1] - tri[0])
            normal = _unit(panel["normal"])
            e2 = _unit(np.cross(normal, e1))
            poses[body_id] = (origin, np.column_stack((e1, e2, normal)))

    for ji, joint in enumerate(joints):
        if merge_dap_pairs:
            dap_id = ("dap", f"E{joint['edge'][0]}-{joint['edge'][1]}")
        else:
            dap_id = ("dap", ji)
        p = np.asarray(joint["point"], dtype=float)
        if dap_id not in poses:
            d0, d1 = (_unit(x) for x in joint["axes"])
            cosine = float(np.clip(d0 @ d1, -1.0, 1.0))
            sine = float(np.sqrt(max(0.0, 1.0 - cosine*cosine)))
            e2 = _unit((d1 - cosine*d0) / sine)
            e3 = _unit(np.cross(d0, e2))
            poses[dap_id] = (p, np.column_stack((d0, e2, e3)))
        for panel_id, axis in zip(joint["panels"], joint["axes"]):
            records.append({
                "panel_id": panel_map[panel_id],
                "dap_id": dap_id,
                "point": p,
                "world_axis": _unit(axis),
            })

    body_ids = sorted(poses, key=lambda x: (x[0], x[1]))
    index = {body: i for i, body in enumerate(body_ids)}
    n_dof = 6 * len(body_ids)
    J = np.vstack([_joint_rows(n_dof, poses, rec, index) for rec in records])

    G = np.zeros((n_dof, 6))
    for i, body in enumerate(body_ids):
        origin = poses[body][0]
        G[6*i:6*i+3, :3] = np.eye(3)
        G[6*i:6*i+3, 3:] = -skew(origin)
        G[6*i+3:6*i+6, 3:] = np.eye(3)
    Q, _ = np.linalg.qr(G, mode="complete")
    Z = Q[:, 6:]
    singular_values = np.linalg.svd(J @ Z, compute_uv=False)
    tolerance = max(J.shape) * np.finfo(float).eps * singular_values[0] * 100.0
    quotient_rank = int(np.sum(singular_values > tolerance))
    full_rank = int(np.linalg.matrix_rank(J, tol=tolerance))
    return {
        "body_count": len(body_ids),
        "panel_body_count": sum(body[0] == "panel" for body in body_ids),
        "DAP_body_count": sum(body[0] == "dap" for body in body_ids),
        "jacobian_shape": list(J.shape),
        "quotient_dimension": int(Z.shape[1]),
        "quotient_rank": quotient_rank,
        "internal_nullity": int(Z.shape[1] - quotient_rank),
        "full_rank": full_rank,
        "full_nullity": int(n_dof - full_rank),
        "rank_tolerance": float(tolerance),
        "smallest_quotient_singular_values": singular_values[-8:].tolist(),
    }


def audit():
    variants = {
        "labelled_reference": assemble_variant(False, False),
        "panel_pairs_welded": assemble_variant(True, False),
        "panel_pairs_and_DAP_pairs_welded": assemble_variant(True, True),
    }
    return {
        "status": "PASS" if (
            variants["labelled_reference"]["internal_nullity"] == 3
            and all(v["quotient_rank"] + v["internal_nullity"] == v["quotient_dimension"]
                    for v in variants.values())
            and all(v["full_rank"] + v["full_nullity"] == 6 * v["body_count"]
                    for v in variants.values())
        ) else "FAIL",
        "model_scope": "alternative ideal rigid-body identifications at M_T lambda=1/2",
        "variants": variants,
        "interpretation": (
            "Panel welding identifies the coincident complementary panel bodies. "
            "DAP-pair welding additionally identifies the two coincident DAP bodies "
            "on each tetrahedron edge while retaining all hinge incidences, including "
            "coincident duplicate hinge constraints. Each row is a separate ideal "
            "constraint model; none is selected as the physical endpoint without an "
            "independent construction specification."
        ),
        "epistemic_status": "NUMERICAL_LINEARIZED_RANK_COMPARISON_OF_DECLARED_IDENTIFICATION_MODELS",
    }


if __name__ == "__main__":
    report = audit()
    print(json.dumps(report, indent=2))
    if report["status"] != "PASS":
        raise SystemExit("endpoint identification comparison failed")

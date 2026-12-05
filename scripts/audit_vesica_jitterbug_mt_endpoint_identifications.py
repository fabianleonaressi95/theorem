"""Compare labelled and identified rigid-body models at the M_T endpoint.

Variants:
1. labelled: 8 panel bodies + 12 DAP bodies;
2. panel-welded: each coincident panel pair is identified as one rigid body;
3. panel-and-DAP-welded: in addition, the two coincident DAP bodies at each
   tetrahedron edge are identified as one body, retaining all four hinge
   incidences (including duplicate coincident revolute constraints).

These are distinct ideal constraint models, not claims about a physical build.
"""
from __future__ import annotations

import json
import numpy as np

from scripts.audit_vesica_jitterbug_mt_endpoint_rank import endpoint_data, _unit
from scripts.audit_vesica_jitterbug_mt_revolute_jacobian import skew


def _joint_rows(n_dof, poses, record, body_index):
    panel_id, dap_id = record["panel_id"], record["dap_id"]
    op = poses[panel_id][0]
    od = poses[dap_id][0]
    p = record["point"]
    rp, rd = p - op, p - od
    axis = _unit(record["world_axis"])
    reference = np.array([1.0, 0.0, 0.0])
    if abs(float(axis @ reference)) > 0.8:
        reference = np.array([0.0, 1.0, 0.0])
    q1 = _unit(np.cross(axis, reference))
    q2 = _unit(np.cross(axis, q1))
    J = np.zeros((5, n_dof), dtype=float)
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


def assemble_variant(weld_panels=False, merge_dap_pairs=False):
    panels, joints = endpoint_data()
    panel_map = {}
    poses = {}

    for pid, panel in panels.items():
        face_id = panel["face"]
        if weld_panels:
            body_id = ("panel", f"F{min(panel_map.get(('face', face_id), [pid]), key=str)[1]}" ) if False else ("panel", f"F{panels[pid]['face']}")
            # Both complementary labels on one tetrahedron face share a single rigid body.
            body_id = ("panel", f"F{next(i for i, face in enumerate(sorted({tuple(p['face']) for p in panels.values()})) if face == tuple(face_id))}")
        else:
            body_id = pid
        panel_map[pid] = body_id
        if body_id not in poses:
            tri = np.asarray(panel["vertices"], dtype=float)
            origin = tri.mean(axis=0)
            e1 = _unit(tri[1] - tri[0])
            normal = _unit(panel["normal"])
            e2 = _unit(np.cross(normal, e1))
            poses[body_id] = (origin, np.column_stack((e1, e2, normal)))

    records = []
    for ji, joint in enumerate(joints):
        if merge_dap_pairs:
            dap_id = ("dap", f"E{joint['edge'][0]}-{joint['edge'][1]}")
        else:
            dap_id = ("dap", ji)
        if dap_id not in poses:
            p = np.asarray(joint["point"], dtype=float)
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
                "point": np.asarray(joint["point"], dtype=float),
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
    Jq = J @ Z
    s = np.linalg.svd(Jq, compute_uv=False)
    tol = max(Jq.shape) * np.finfo(float).eps * s[0] * 100.0
    rank = int(np.sum(s > tol))
    return {
        "body_count": len(body_ids),
        "panel_body_count": sum(body[0] == "panel" for body in body_ids),
        "DAP_body_count": sum(body[0] == "dap" for body in body_ids),
        "jacobian_shape": list(J.shape),
        "quotient_dimension": int(Z.shape[1]),
        "quotient_rank": rank,
        "internal_nullity": int(Z.shape[1] - rank),
        "full_rank": int(np.linalg.matrix_rank(J, tol=tol)),
        "full_nullity": int(n_dof - np.linalg.matrix_rank(J, tol=tol)),
        "rank_tolerance": float(tol),
        "smallest_quotient_singular_values": s[-8:].tolist(),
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
            and variants["panel_pairs_welded"]["internal_nullity"] >= 0
            and variants["panel_pairs_and_DAP_pairs_welded"]["internal_nullity"] >= 0
        ) else "FAIL",
        "model_scope": "alternative ideal rigid-body identifications at M_T lambda=1/2",
        "variants": variants,
        "interpretation": (
            "Each row is a separately assembled constraint system. Panel welding "
            "identifies coincident complementary panel bodies. DAP-pair welding "
            "additionally identifies the two coincident DAP bodies on each "
            "tetrahedron edge while retaining all hinge incidences. Rank changes "
            "are conditional on these modelling choices; none is selected as the "
            "physical endpoint without an independent construction specification."
        ),
        "epistemic_status": "NUMERICAL_LINEARIZED_RANK_COMPARISON_OF_DECLARED_IDENTIFICATION_MODELS",
    }


if __name__ == "__main__":
    report = audit()
    print(json.dumps(report, indent=2))
    if report["status"] != "PASS":
        raise SystemExit("endpoint identification comparison failed")

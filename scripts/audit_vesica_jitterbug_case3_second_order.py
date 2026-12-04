"""Reconstruct local HEUREKA panel/DAP frames and test second-order compatibility.

The DAP is modelled from Stachel's construction as a rigid binary sector:
its two revolute axes intersect at the shared DAP point and meet at angle
pi-phi, with cosine 1/3. Each panel-side revolute axis is its outward normal.
The script compares the nonlinear closure Jacobian with the legacy tangent
matrix before evaluating the left-nullspace Hessian obstruction.
"""
from __future__ import annotations
import json
import sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit_vesica_jitterbug_case3_lift_jacobian import (
    PANEL_LABELS, NORMAL_NODE, THETA, exact_candidate_points,
    _assemble_mechanical_jacobian, _skew,
)
from scripts.audit_vesica_jitterbug_case3_panel_lift import panel_incidence
from scripts.audit_vesica_jitterbug_stachel_case3_graph import configuration, COS_BAR

C = COS_BAR
S = float(np.sqrt(1.0 - C*C))
DAP_AXIS_1 = np.array([0.0, 0.0, 1.0])
DAP_AXIS_2 = np.array([S, 0.0, C])


def unit(x):
    x = np.asarray(x, dtype=float)
    return x / np.linalg.norm(x)


def exp_so3(w):
    theta = float(np.linalg.norm(w))
    W = _skew(w)
    if theta < 1e-10:
        return np.eye(3) + W + 0.5 * (W @ W)
    return np.eye(3) + np.sin(theta)/theta * W + (1-np.cos(theta))/theta**2 * (W @ W)


def make_initial_frames():
    """Return all 20 poses and 24 local panel/DAP attachment frames."""
    points = exact_candidate_points()
    names = ("A", "B", "C", "D", "E", "F")
    graph = configuration(THETA, THETA)
    normals = {panel: graph[names.index(NORMAL_NODE[label])]
               for panel, label in PANEL_LABELS.items()}
    edges, incident = panel_incidence()
    edge_index = {edge: i for i, edge in enumerate(edges)}

    poses = {}
    panel_local_points = {}
    for panel in PANEL_LABELS:
        ids = [edge_index[e] for e in incident[panel]]
        tri = points[ids]
        origin = tri.mean(axis=0)
        e1 = unit(tri[1] - origin)
        e3 = unit(normals[panel])
        e2 = unit(np.cross(e3, e1))
        R = np.column_stack((e1, e2, e3))
        poses[("panel", panel)] = (R, origin)
        panel_local_points[panel] = {
            edge: R.T @ (points[edge_index[edge]] - origin)
            for edge in incident[panel]
        }

    attachments = []
    for edge in edges:
        fa, fb = edge
        n1, n2 = unit(normals[fa]), unit(normals[fb])
        # Orthonormal frame carrying the canonical intersecting DAP axes
        # (z, S*x + C*z) onto the two panel normals.
        w1 = n1
        w2 = unit(n2 - C*w1)
        w3 = unit(np.cross(w1, w2))
        U = np.column_stack((DAP_AXIS_1, np.array([1.0, 0.0, 0.0]),
                             np.array([0.0, 1.0, 0.0])))
        W = np.column_stack((w1, w2, w3))
        R_dap = W @ U.T
        x = points[edge_index[edge]]
        dap_id = ("dap", edge)
        poses[dap_id] = (R_dap, x)
        for panel, dap_axis in ((fa, DAP_AXIS_1), (fb, DAP_AXIS_2)):
            attachments.append({
                "panel_id": ("panel", panel),
                "dap_id": dap_id,
                "panel_point": panel_local_points[panel][edge],
                "dap_point": np.zeros(3),
                "panel_axis": np.array([0.0, 0.0, 1.0]),
                "dap_axis": dap_axis.copy(),
                "world_axis": normals[panel].copy(),
            })
    body_ids = sorted(poses, key=lambda item: (item[0], item[1]))
    return poses, body_ids, attachments, normals, edges


def residual_from_poses(poses, body_ids, attachments):
    """120 scalar nonlinear revolute closure residuals."""
    out = []
    for a in attachments:
        Rp, pp = poses[a["panel_id"]]
        Rd, pd = poses[a["dap_id"]]
        xp = pp + Rp @ a["panel_point"]
        xd = pd + Rd @ a["dap_point"]
        ap = Rp @ a["panel_axis"]
        ad = Rd @ a["dap_axis"]
        axis = unit(a["world_axis"])
        ref = np.array([1.0, 0.0, 0.0])
        if abs(float(axis @ ref)) > 0.8:
            ref = np.array([0.0, 1.0, 0.0])
        q1 = unit(np.cross(axis, ref))
        q2 = unit(np.cross(axis, q1))
        out.extend(xp - xd)
        out.extend([float(q1 @ np.cross(ap, ad)),
                    float(q2 @ np.cross(ap, ad))])
    return np.asarray(out, dtype=float)


def retract(poses, body_ids, z, t):
    """Chart retraction: p(t)=p+t*v; R(t)=Exp(t*omega)R."""
    moved = {}
    for i, bid in enumerate(body_ids):
        v = z[6*i:6*i+3]
        w = z[6*i+3:6*i+6]
        R, p = poses[bid]
        moved[bid] = (exp_so3(t*w) @ R, p + t*v)
    return moved


def numeric_jacobian(poses, body_ids, attachments, step=2e-6):
    n = 6 * len(body_ids)
    J = np.zeros((len(attachments)*5, n))
    zero = np.zeros(n)
    for k in range(n):
        d = zero.copy()
        d[k] = step
        fp = residual_from_poses(retract(poses, body_ids, d, 1.0), body_ids, attachments)
        fm = residual_from_poses(retract(poses, body_ids, d, -1.0), body_ids, attachments)
        J[:, k] = (fp - fm) / (2.0 * step)
    return J


def analytic_jacobian(poses, body_ids, attachments):
    """Exact derivative of the implemented 5-residual revolute closure blocks.

    Translation/rotation increments are world-frame twists:
      dx = v + omega x (x - body_origin).
    At aligned hinge axes, differentiating the cross-product residual gives
    -P_perp(omega_panel - omega_DAP); q1,q2 span that plane.
    At the aligned hinge axes, differentiating the cross-product residual
    gives -P_perp(omega_panel - omega_DAP); q1,q2 span that plane.
    """
    body_index = {bid: i for i, bid in enumerate(body_ids)}
    J = np.zeros((5 * len(attachments), 6 * len(body_ids)))
    for k, a in enumerate(attachments):
        ip = 6 * body_index[a["panel_id"]]
        idap = 6 * body_index[a["dap_id"]]
        Rp, pp = poses[a["panel_id"]]
        Rd, pd = poses[a["dap_id"]]
        xp = pp + Rp @ a["panel_point"]
        xd = pd + Rd @ a["dap_point"]
        rp, rd = xp - pp, xd - pd
        axis = unit(a["world_axis"])
        ref = np.array([1.0, 0.0, 0.0])
        if abs(float(axis @ ref)) > 0.8:
            ref = np.array([0.0, 1.0, 0.0])
        q1 = unit(np.cross(axis, ref))
        q2 = unit(np.cross(axis, q1))
        row = 5 * k
        J[row:row+3, ip:ip+3] = np.eye(3)
        J[row:row+3, ip+3:ip+6] = -_skew(rp)
        J[row:row+3, idap:idap+3] = -np.eye(3)
        J[row:row+3, idap+3:idap+6] = _skew(rd)
        # d(a_panel x a_DAP) = -P_perp(omega_panel - omega_DAP).
        J[row+3, ip+3:ip+6] = -q1
        J[row+3, idap+3:idap+6] = q1
        J[row+4, ip+3:ip+6] = -q2
        J[row+4, idap+3:idap+6] = q2
    return J


def rigid_modes(poses, body_ids):
    G = np.zeros((6*len(body_ids), 6))
    for i, bid in enumerate(body_ids):
        R, p = poses[bid]
        G[6*i:6*i+3, :3] = np.eye(3)
        G[6*i:6*i+3, 3:] = -_skew(p)
        G[6*i+3:6*i+6, 3:] = np.eye(3)
    return G



def analytic_directional_hessian(poses, body_ids, attachments, z):
    """Exact second directional derivative of all closure residuals along z.

    Uses p(t)=p0+t*v and R(t)=Exp(t*[omega])R0. For a world attachment
    vector r, r'(0)=omega x r and r''(0)=omega x (omega x r).
    The last two residuals are fixed transverse components of a_p x a_d.
    """
    body_index = {bid: i for i, bid in enumerate(body_ids)}
    out = np.zeros(5 * len(attachments), dtype=float)
    for k, a in enumerate(attachments):
        ip = 6 * body_index[a["panel_id"]]
        idap = 6 * body_index[a["dap_id"]]
        Rp, pp = poses[a["panel_id"]]
        Rd, pd = poses[a["dap_id"]]
        rp = Rp @ a["panel_point"]
        rd = Rd @ a["dap_point"]
        wp = z[ip+3:ip+6]
        wd = z[idap+3:idap+6]

        # Second derivative of xp(t)-xd(t).
        out[5*k:5*k+3] = (
            np.cross(wp, np.cross(wp, rp))
            - np.cross(wd, np.cross(wd, rd))
        )

        ap = Rp @ a["panel_axis"]
        ad = Rd @ a["dap_axis"]
        axis = unit(a["world_axis"])
        ref = np.array([1.0, 0.0, 0.0])
        if abs(float(axis @ ref)) > 0.8:
            ref = np.array([0.0, 1.0, 0.0])
        q1 = unit(np.cross(axis, ref))
        q2 = unit(np.cross(axis, q1))

        app = np.cross(wp, ap)
        adp = np.cross(wd, ad)
        app2 = np.cross(wp, app)
        adp2 = np.cross(wd, adp)
        cross_second = (
            np.cross(app2, ad)
            + 2.0 * np.cross(app, adp)
            + np.cross(ap, adp2)
        )
        out[5*k+3] = float(q1 @ cross_second)
        out[5*k+4] = float(q2 @ cross_second)
    return out

def second_order_test():
    poses, body_ids, attachments, normals, edges = make_initial_frames()
    F0 = residual_from_poses(poses, body_ids, attachments)
    J_old, _, old_ids = _assemble_mechanical_jacobian(
        exact_candidate_points(), normals, edges,
        {p: [e for e in edges if p in e] for p in PANEL_LABELS}
    )
    J_numeric = numeric_jacobian(poses, body_ids, attachments)
    J = analytic_jacobian(poses, body_ids, attachments)
    numeric_gap = float(np.linalg.norm(J_numeric - J) / max(1.0, np.linalg.norm(J)))
    numeric_s = np.linalg.svd(J_numeric, compute_uv=False)
    numeric_tol = max(1e-9, numeric_s[0] * 1e-9)
    numeric_rank = int(np.sum(numeric_s > numeric_tol))
    s = np.linalg.svd(J, compute_uv=False)
    tol = max(1e-9, s[0] * 1e-9)
    rank = int(np.sum(s > tol))
    U, sv, Vh = np.linalg.svd(J, full_matrices=True)
    null_basis = Vh[rank:].T
    G = rigid_modes(poses, body_ids)
    Gq, _ = np.linalg.qr(G)
    projected = null_basis - Gq @ (Gq.T @ null_basis)
    pu, ps, _ = np.linalg.svd(projected, full_matrices=False)
    internal = pu[:, 0]
    # Remove tiny gauge leakage and normalize.
    internal -= Gq @ (Gq.T @ internal)
    internal /= np.linalg.norm(internal)
    tangent_residual = float(np.linalg.norm(J @ internal))

    # Compare row spaces and direct entries of independently assembled first derivatives.
    legacy_signed = J_old.copy()
    for row in range(0, len(legacy_signed), 5):
        legacy_signed[row+3:row+5, :] *= -1.0
    direct_jacobian_gap = float(np.linalg.norm(J - legacy_signed) / max(1.0, np.linalg.norm(J)))
    body_order_match = bool(body_ids == old_ids)
    old_s = np.linalg.svd(J_old, compute_uv=False)
    old_rank = int(np.sum(old_s > max(1e-9, old_s[0]*1e-9)))
    _, _, Vho = np.linalg.svd(J_old, full_matrices=True)
    _, _, Vhn = np.linalg.svd(J, full_matrices=True)
    Vo = Vho[:old_rank, :].T
    Vn = Vhn[:rank, :].T
    row_projector_gap = float(np.linalg.norm(
        Vo @ Vo.T - Vn @ Vn.T
    ))

    # Directional Hessian by central second difference along the chart line.
    # Report step refinement; no acceleration is included in this chart.
    # Exact directional Hessian in the same body-twist chart, independently
    # checked against central second differences at three step sizes.
    Hvv_analytic = analytic_directional_hessian(
        poses, body_ids, attachments, internal
    )
    left = U[:, rank:]
    analytic_obstruction = left.T @ Hvv_analytic
    hessian_projections = {}
    for h in (2e-3, 1e-3, 5e-4):
        fp = residual_from_poses(retract(poses, body_ids, internal, h), body_ids, attachments)
        fm = residual_from_poses(retract(poses, body_ids, internal, -h), body_ids, attachments)
        Hvv = (fp - 2.0*F0 + fm) / (h*h)
        left = U[:, rank:]
        obstruction = left.T @ Hvv
        hessian_projections[str(h)] = {
            "norm_Hvv": float(np.linalg.norm(Hvv)),
            "norm_left_null_projection": float(np.linalg.norm(obstruction)),
            "max_abs_left_null_component": float(np.max(np.abs(obstruction))),
        Hvv_fd = (fp - 2.0*F0 + fm) / (h*h)
        obstruction_fd = left.T @ Hvv_fd
        hessian_projections[str(h)] = {
            "norm_Hvv": float(np.linalg.norm(Hvv_fd)),
            "norm_left_null_projection": float(np.linalg.norm(obstruction_fd)),
            "max_abs_left_null_component": float(np.max(np.abs(obstruction_fd))),
            "analytic_vs_fd_relative_gap": float(
                np.linalg.norm(Hvv_analytic - Hvv_fd)
                / max(1.0, np.linalg.norm(Hvv_analytic))
            ),
        }

    return {
        "status": "PASS" if (np.linalg.norm(F0) < 1e-10 and rank == 113
                              and tangent_residual < 1e-6 and row_projector_gap < 1e-5
                              and direct_jacobian_gap < 1e-8) else "FAIL",
        "model": {
            "bodies": len(body_ids), "revolute_joints": len(attachments),
            "scalar_constraints": len(F0),
            "DAP_axes_intersect_at_joint_centre": True,
            "DAP_axis_dot_product": C,
            "panel_joint_axis_is_outward_normal": True,
            "local_DAP_axis_pair": [DAP_AXIS_1.tolist(), DAP_AXIS_2.tolist()],
        },
        "closure": {"residual_norm": float(np.linalg.norm(F0)),
                    "max_abs_residual": float(np.max(np.abs(F0)))},
        "jacobian": {
            "shape": list(J.shape), "rank": rank, "nullity": int(J.shape[1]-rank),
            "numeric_finite_difference_rank": numeric_rank,
            "analytic_vs_numeric_relative_gap": numeric_gap,
            "singular_values": s.tolist(), "legacy_rank": old_rank,
            "row_space_projector_gap": row_projector_gap,
            "direct_signed_jacobian_relative_gap": direct_jacobian_gap,
            "analytic_derivative": True,
            "body_order_matches_legacy": body_order_match,
            "internal_tangent_residual": tangent_residual,
            "projected_nullspace_singular_values": ps.tolist(),
        },
        "second_order": {
            "chart": "p(t)=p0+t*v; R(t)=Exp(t*omega)*R0",
            "left_nullity": int(J.shape[0]-rank),
            "directional_hessian": hessian_projections,
            "interpretation": (
                "A stable nonzero left-null projection is a second-order obstruction "
                "for this explicitly reconstructed rigid-sector model. A zero result "
                "passes only this necessary test and does not prove finite mobility."
            "analytic_directional_hessian": True,
            "analytic_norm_Hvv": float(np.linalg.norm(Hvv_analytic)),
            "analytic_left_null_projection_norm": float(np.linalg.norm(analytic_obstruction)),
            "analytic_max_abs_left_null_component": float(np.max(np.abs(analytic_obstruction))),
            "directional_hessian": hessian_projections,
            "interpretation": (
                "A nonzero left-null projection of the analytic directional Hessian "
                "obstructs a C2 finite-motion branch with this tangent in the stated "
                "ideal rigid-sector model. It does not prove global rigidity or exclude "
                "branches at other configurations."
            ),
        },
        "epistemic_limits": [
            "The binary DAP sector is reconstructed from the two intersecting axes and their fixed angle; no extra thickness or offset is included.",
            "The result is conditional on the ideal HEUREKA joint interpretation in Stachel's construction.",
            "Directional finite differences are numerical; step refinement and precision sensitivity must be inspected.",
            "The directional Hessian is analytic, but the internal tangent and left-null basis are computed by floating-point SVD; no interval enclosure for these subspaces is claimed.",
            "No finite continuation, collision clearance, load, or thickness validation is claimed.",
        ],
    }


def main():
    report = second_order_test()
    print(json.dumps(report, indent=2))
    if report["status"] != "PASS":
        raise SystemExit("Case-3 local-frame/Hessian gate failed")


if __name__ == "__main__":
    main()

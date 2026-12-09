"""Body-and-pin constraint Jacobian for the eight-panel Jitterbug assembly.

Each triangular panel is treated as a rigid body (6 twist coordinates).
Each of the 12 shared vertices imposes equality of the two incident-panel
point velocities (3 scalar constraints). This tests whether the actual
rigid-panel/point-joint assembly, without an imposed T-symmetry reduction,
has infinitesimal mechanisms beyond global Euclidean motions.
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

from audits.jitterbug_panel_frames import build_panel_frame_field, panel_incidence
from scripts.audit_vesica_jitterbug_kinematic_connection import skew


def build_body_pin_jacobian(vertices: np.ndarray, centroids: np.ndarray,
                            triangles: dict, vertex_panels: dict) -> np.ndarray:
    """Return the 36x48 velocity-constraint Jacobian for 8 rigid panels/12 pins."""
    panel_labels = list(triangles)
    pidx = {lab: i for i, lab in enumerate(panel_labels)}
    rows = []
    for jid, incident in vertex_panels.items():
        if len(incident) != 2:
            raise ValueError(f"joint {jid} must be incident to exactly two panels")
        a, b = incident
        ia, ib = pidx[tuple(a)], pidx[tuple(b)]
        x = vertices[int(jid)]
        ra = x - centroids[ia]
        rb = x - centroids[ib]
        block = np.zeros((3, 6 * len(panel_labels)))
        block[:, 6 * ia:6 * ia + 3] = np.eye(3)
        block[:, 6 * ia + 3:6 * ia + 6] = -skew(ra)
        block[:, 6 * ib:6 * ib + 3] = -np.eye(3)
        block[:, 6 * ib + 3:6 * ib + 6] = skew(rb)
        rows.append(block)
    return np.vstack(rows)


def global_rigid_modes(centroids: np.ndarray) -> np.ndarray:
    """Six exact infinitesimal global Euclidean motions in body-twist coordinates."""
    modes = []
    for axis in np.eye(3):
        z = np.zeros((len(centroids), 6))
        z[:, :3] = axis
        modes.append(z.reshape(-1))
    for axis in np.eye(3):
        z = np.zeros((len(centroids), 6))
        z[:, :3] = np.cross(axis, centroids)
        z[:, 3:] = axis
        modes.append(z.reshape(-1))
    return np.column_stack(modes)


def audit(ds: float = 0.02) -> dict:
    field = build_panel_frame_field(ds=ds)
    W, C = field["vertices"], field["centroids"]
    labels = [tuple(x) for x in field["labels"]]
    triangles = {lab: tuple(int(v) for v in field["triangles"][lab])
                 for lab in labels}
    incidence = panel_incidence()
    vertex_panels = {int(j): tuple(tuple(p) for p in ps)
                     for j, ps in incidence["vertex_panels"].items()}

    sample_ids = sorted(set([0, len(W) // 4, len(W) // 2,
                             3 * len(W) // 4, len(W) - 1]))
    records = []
    min_sv = []
    max_global_mode_residual = 0.0
    for k in sample_ids:
        J = build_body_pin_jacobian(W[k], C[k], triangles, vertex_panels)
        singular = np.linalg.svd(J, compute_uv=False)
        tol = max(J.shape) * np.finfo(float).eps * singular[0]
        rank = int(np.sum(singular > tol))
        nullity = J.shape[1] - rank
        G = global_rigid_modes(C[k])
        global_resid = float(np.linalg.norm(J @ G))
        max_global_mode_residual = max(max_global_mode_residual, global_resid)
        records.append({
            "sample_index": int(k),
            "rank": rank,
            "nullity": nullity,
            "infinitesimal_internal_mechanism_dimension_lower_bound": int(nullity - 6),
            "smallest_reported_singular_value": float(singular[-1]),
            "rank_tolerance": float(tol),
            "global_rigid_mode_residual": global_resid,
        })
        min_sv.append(float(singular[-1]))

    # The tangent to the computed path must satisfy the body-pin constraints.
    # It is obtained from the independently audited panel centroid/angular
    # velocities; differentiation is with respect to pseudo-arclength.
    dC = np.gradient(C, ds, axis=0, edge_order=2)
    dW = np.gradient(W, ds, axis=0, edge_order=2)
    R = field["rotations"]
    dR = np.gradient(R, ds, axis=0, edge_order=2)
    tangent_residuals = []
    for k in sample_ids:
        z = np.zeros((len(labels), 6))
        for p, lab in enumerate(labels):
            ids = list(triangles[lab])
            q = W[k, ids] - C[k, p]
            u = dW[k, ids] - dC[k, p]
            A = np.vstack([-skew(qi) for qi in q])
            omega, *_ = np.linalg.lstsq(A, u.reshape(-1), rcond=None)
            z[p, :3] = dC[k, p]
            z[p, 3:] = omega
        J = build_body_pin_jacobian(W[k], C[k], triangles, vertex_panels)
        tangent_residuals.append(float(np.linalg.norm(J @ z.reshape(-1))))

    ranks = [r["rank"] for r in records]
    nullities = [r["nullity"] for r in records]
    passed = (len(set(ranks)) == 1 and len(set(nullities)) == 1
              and min(nullities) >= 6
              and max_global_mode_residual < 1e-10
              and max(tangent_residuals) < 2e-3)
    return {
        "status": "PASS" if passed else "FAIL",
        "model": "8 rigid triangular bodies, 12 shared spherical/point joints, 48 twist unknowns, 36 scalar velocity constraints",
        "parameters": {"ds": ds, "path_samples": int(len(W)),
                       "sample_indices": sample_ids},
        "counts": {"rigid_bodies": 8, "shared_point_joints": 12,
                   "twist_unknowns": 48, "scalar_constraints": 36},
        "sample_results": records,
        "rank_range": [min(ranks), max(ranks)],
        "nullity_range": [min(nullities), max(nullities)],
        "internal_mechanism_dimension_lower_bound_range": [
            min(nullities) - 6, max(nullities) - 6
        ],
        "max_global_rigid_mode_residual": max_global_mode_residual,
        "max_path_tangent_constraint_residual": max(tangent_residuals),
        "interpretation": (
            "The Jacobian is for the unconstrained body-and-point-joint assembly; "
            "any nullity beyond six includes internal infinitesimal mechanisms. "
            "This is a local first-order count, not a proof of finite mobility, "
            "stability, or a physical connection. The Gray continuation tangent "
            "is checked against the constraints but its symmetry-reduced path "
            "does not by itself remove the other mechanisms."
        ),
        "epistemic_status": "NUMERICALLY_AUDITED_BODY_PIN_CONSTRAINT_JACOBIAN; NOT A DYNAMIC OR VARIATIONAL SELECTION LAW",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ds", type=float, default=0.02)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()
    report = audit(ds=args.ds)
    rendered = json.dumps(report, indent=2)
    if args.output:
        args.output.write_text(rendered + chr(10), encoding="utf-8")
    print(rendered)
    if report["status"] != "PASS":
        raise SystemExit("body-pin constraint audit failed")


if __name__ == "__main__":
    main()

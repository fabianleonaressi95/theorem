"""Kinematic angular-velocity audit at the Vesica/Jitterbug point-joint cycle.

Differentiate the actual Gray continuation, reconstruct each rigid panel's
spatial angular velocity from its three vertex trajectories, and test the
shared-joint velocity constraint. The audit also computes the local nullity
of that constraint: point-joint coincidence alone does not determine the
relative angular velocity.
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
from scripts.audit_vesica_c6_jitterbug_panel_cycle import VESICA_CYCLE


def skew(v):
    x, y, z = np.asarray(v, dtype=float)
    return np.array([[0.0, -z, y], [z, 0.0, -x], [-y, x, 0.0]])


def vee(S):
    A = 0.5 * (np.asarray(S) - np.asarray(S).T)
    return np.array([A[2, 1], A[0, 2], A[1, 0]])


def audit(ds: float = 0.02) -> dict:
    field = build_panel_frame_field(ds=ds)
    W = field["vertices"]
    C = field["centroids"]
    R = field["rotations"]
    labels = [tuple(x) for x in field["labels"]]
    tris = field["triangles"]
    label_index = {lab: i for i, lab in enumerate(labels)}
    incidence = panel_incidence()
    panel_vertices = {tuple(k): tuple(v) for k, v in incidence["panel_vertices"].items()}

    # The continuation parameter is its pseudo-arclength step, not physical time.
    dW = np.gradient(W, ds, axis=0, edge_order=2)
    dC = np.gradient(C, ds, axis=0, edge_order=2)
    dR = np.gradient(R, ds, axis=0, edge_order=2)

    omegas = np.empty((len(W), len(labels), 3))
    fit_residuals = []
    frame_omega_residuals = []
    predicted_joint_velocities = np.empty((len(W), len(labels), 3, 3))

    for p, lab in enumerate(labels):
        ids = list(tris[lab])
        for k in range(len(W)):
            q = W[k, ids] - C[k, p]
            u = dW[k, ids] - dC[k, p]
            # u_i = omega x q_i = -[q_i]_x omega
            A = np.vstack([-skew(qi) for qi in q])
            b = u.reshape(-1)
            omega, *_ = np.linalg.lstsq(A, b, rcond=None)
            omegas[k, p] = omega
            fit = (A @ omega).reshape(3, 3)
            fit_residuals.append(float(np.linalg.norm(fit - u)))
            for local, vertex_id in enumerate(ids):
                predicted_joint_velocities[k, p, local] = (
                    dC[k, p] + np.cross(omega, W[k, vertex_id] - C[k, p])
                )
            # Independent frame derivative: Rdot R^T is the spatial angular velocity.
            Om = dR[k, p] @ R[k, p].T
            frame_omega_residuals.append(float(np.linalg.norm(vee(Om) - omega)))

    joint_mismatch = []
    relative_omega_norms = []
    local_ranks = []
    local_nullities = []
    cycle_records = []

    for a_lab, b_lab in zip(VESICA_CYCLE, VESICA_CYCLE[1:] + VESICA_CYCLE[:1]):
        ia, ib = label_index[tuple(a_lab)], label_index[tuple(b_lab)]
        shared = sorted(set(panel_vertices[tuple(a_lab)]) & set(panel_vertices[tuple(b_lab)]))
        if len(shared) != 1:
            raise AssertionError(f"Expected one shared point joint: {a_lab}, {b_lab}: {shared}")
        jid = int(shared[0])
        la = list(tris[tuple(a_lab)]).index(jid)
        lb = list(tris[tuple(b_lab)]).index(jid)
        for k in range(len(W)):
            va = predicted_joint_velocities[k, ia, la]
            vb = predicted_joint_velocities[k, ib, lb]
            joint_mismatch.append(float(np.linalg.norm(va - vb)))
            relative_omega_norms.append(float(np.linalg.norm(omegas[k, ib] - omegas[k, ia])))

            # With centroid velocities fixed by the observed path, joint-velocity
            # equality is A [omega_a, omega_b] = dC_b-dC_a.
            ra = W[k, jid] - C[k, ia]
            rb = W[k, jid] - C[k, ib]
            Arel = np.hstack([-skew(ra), skew(rb)])
            singular = np.linalg.svd(Arel, compute_uv=False)
            rank = int(np.sum(singular > max(Arel.shape) * np.finfo(float).eps * singular[0]))
            local_ranks.append(rank)
            local_nullities.append(6 - rank)
        cycle_records.append({
            "from_panel": list(a_lab), "to_panel": list(b_lab),
            "shared_joint_id": jid,
            "rank_range": [int(min(local_ranks)), int(max(local_ranks))],
            "relative_angular_velocity_max": float(max(
                np.linalg.norm(omegas[k, ib] - omegas[k, ia]) for k in range(len(W))
            )),
        })

    accepted = (
        max(fit_residuals) < 1e-3
        and max(frame_omega_residuals) < 1e-3
        and max(joint_mismatch) < 1e-3
        and min(local_ranks) == 3
        and max(local_ranks) == 3
    )
    return {
        "status": "PASS" if accepted else "FAIL",
        "classification": "KINEMATICALLY_RECONSTRUCTED_SPATIAL_ANGULAR_VELOCITY_ON_NUMERICAL_GRAY_PATH",
        "parameter_warning": "Derivatives are with respect to the numerical pseudo-arclength continuation parameter, not physical time.",
        "parameters": {"ds": ds, "path_samples": int(len(W))},
        "residuals": {
            "max_rigid_panel_velocity_fit": float(max(fit_residuals)),
            "max_frame_derivative_vs_vertex_fit": float(max(frame_omega_residuals)),
            "max_shared_joint_velocity_mismatch": float(max(joint_mismatch)),
        },
        "point_joint_constraint": {
            "equation": "dC_a + omega_a x (x-C_a) = dC_b + omega_b x (x-C_b)",
            "unknowns": "six components (omega_a, omega_b), with panel centroid velocities fixed by the sampled path",
            "generic_rank": 3,
            "generic_nullity": 3,
            "observed_rank_min": int(min(local_ranks)),
            "observed_rank_max": int(max(local_ranks)),
            "observed_nullity_min": int(min(local_nullities)),
            "observed_nullity_max": int(max(local_nullities)),
            "interpretation": "A single shared-point velocity constraint leaves three angular-velocity degrees of freedom even after centroid translations are fixed. The complete three-vertex rigid-panel trajectories select angular velocities, but point-joint incidence alone does not.",
        },
        "cycle": {
            "contacts": cycle_records,
            "max_relative_angular_velocity_norm": float(max(relative_omega_norms)),
        },
        "epistemic_status": "NUMERICALLY_RECONSTRUCTED_KINEMATICS; NOT A PHYSICAL_TIME LAW OR DERIVED CARTAN_CONNECTION",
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
        raise SystemExit("kinematic angular-velocity audit failed")


if __name__ == "__main__":
    main()

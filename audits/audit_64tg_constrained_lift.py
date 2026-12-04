"""Orientation-constrained nonlinear lift of the 64-TG along the Gray Jitterbug path.

The 12 cuboctahedral anchors follow Gray's exact rigid-strut path. The remaining
51 vertices minimize the FCC graph Dirichlet energy subject to positive signed
volume on all 168 orientation-probe tetrahedra. This is a nonlinear feasibility
candidate, not a physical elasticity model or a global-injectivity proof.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from audits.audit_64tg_gray_harmonic_lift import _build_extension, _tet_det, DATA
from audits.jitterbug_gray_kinematics import (
    cuboctahedron, tetrahedral_group, orbit_data, jitterbug_path, configs,
)


def _det_and_grad(p):
    a, b, c = p[1] - p[0], p[2] - p[0], p[3] - p[0]
    g1 = np.cross(b, c)
    g2 = np.cross(c, a)
    g3 = np.cross(a, b)
    return float(a @ np.cross(b, c)), np.array([-g1 - g2 - g3, g1, g2, g3])


def _constraint_factory(X, interior, simplices, base_dets, eps):
    local = {int(v): i for i, v in enumerate(interior)}

    def values(z, fixed_positions):
        U = z.reshape(len(interior), 3)
        P = fixed_positions.copy()
        P[interior] = X[interior] + U
        return np.asarray([
            _tet_det(P[ids]) / base_dets[k] - eps
            for k, (_, ids) in enumerate(simplices)
        ])

    def jacobian(z, fixed_positions):
        U = z.reshape(len(interior), 3)
        P = fixed_positions.copy()
        P[interior] = X[interior] + U
        J = np.zeros((len(simplices), 3 * len(interior)))
        for k, (_, ids) in enumerate(simplices):
            _, grads = _det_and_grad(P[ids])
            grads = grads / base_dets[k]
            for q, vertex in enumerate(ids):
                j = local.get(int(vertex))
                if j is not None:
                    J[k, 3 * j:3 * j + 3] += grads[q]
        return J

    return values, jacobian


def audit(ds=0.06, eps=1e-5, maxiter=250, max_frames=None, collapse_tol=0.03):
    data = json.loads(DATA.read_text(encoding="utf-8"))
    X, anchors, interior, edge_ids, _extension, anchor_to_gray, simplices, base_dets = _build_extension(data)
    n = len(X)

    L = np.zeros((n, n))
    for i, j in edge_ids:
        L[i, i] += 1
        L[j, j] += 1
        L[i, j] -= 1
        L[j, i] -= 1
    Lii = L[np.ix_(interior, interior)]
    Lia = L[np.ix_(interior, anchors)]

    V0 = cuboctahedron()
    T = tetrahedral_group()
    A, Qs = orbit_data(V0, T)
    path = jitterbug_path(V0, A, Qs, ds=ds, collapse_tol=collapse_tol)
    W = configs(path, A)
    path_frames_generated = len(W)
    terminal_distances = np.linalg.norm(W[-1, :, None, :] - W[-1, None, :, :], axis=2)
    np.fill_diagonal(terminal_distances, np.inf)
    terminal_min_anchor_separation = float(np.min(terminal_distances))
    if max_frames is not None:
        W = W[:max_frames]

    cfun, cjac = _constraint_factory(X, interior, simplices, base_dets, eps)
    z = np.zeros((len(interior), 3))
    frames = []
    first_infeasible_frame = None
    first_solver_failure_frame = None

    for k, joints in enumerate(W):
        uA = np.zeros((len(anchors), 3))
        for vertex_id, gray_id in anchor_to_gray.items():
            uA[anchors.index(vertex_id)] = joints[gray_id] - X[vertex_id]

        fixed = X.copy()
        fixed[anchors] += uA
        linear = Lia @ uA

        def objective(q):
            U = q.reshape(len(interior), 3)
            return float(0.5 * np.sum(U * (Lii @ U)) + np.sum(U * linear))

        def objective_jac(q):
            U = q.reshape(len(interior), 3)
            return (Lii @ U + linear).ravel()

        result = minimize(
            objective,
            z.ravel(),
            jac=objective_jac,
            constraints=[{
                "type": "ineq",
                "fun": lambda q, f=fixed: cfun(q, f),
                "jac": lambda q, f=fixed: cjac(q, f),
            }],
            method="SLSQP",
            options={"maxiter": int(maxiter), "ftol": 1e-10, "disp": False},
        )

        candidate = result.x.reshape(len(interior), 3)
        vals = cfun(result.x, fixed)
        min_ratio = float(np.min(vals) + eps)
        min_margin = float(np.min(vals))
        feasible = bool(min_margin >= -2e-7)

        if not result.success and first_solver_failure_frame is None:
            first_solver_failure_frame = k

        # Continue only from an actually feasible iterate. An optimizer status
        # failure with a feasible returned point is retained as a solver warning,
        # not misclassified as geometric infeasibility.
        if feasible:
            z = candidate
        elif first_infeasible_frame is None:
            first_infeasible_frame = k

        P = fixed.copy()
        P[interior] = X[interior] + candidate
        edge_ratios = [
            np.linalg.norm(P[i] - P[j]) / np.linalg.norm(X[i] - X[j])
            for i, j in edge_ids
        ]
        arc = float(np.sum(np.linalg.norm(np.diff(path[:k + 1], axis=0), axis=1)))
        total = float(np.sum(np.linalg.norm(np.diff(path, axis=0), axis=1)))
        frames.append({
            "frame": k,
            "normalized_pseudo_arclength": 0.0 if total == 0 else arc / total,
            "solver_success": bool(result.success),
            "solver_message": str(result.message),
            "iterations": int(result.nit),
            "objective": float(result.fun),
            "minimum_oriented_simplex_volume_ratio": min_ratio,
            "minimum_constraint_margin": min_margin,
            "orientation_feasible": feasible,
            "min_fcc_edge_length_ratio": float(np.min(edge_ratios)),
            "max_fcc_edge_length_ratio": float(np.max(edge_ratios)),
        })

        if not feasible:
            break

    all_feasible = (len(frames) == len(W) == path_frames_generated\n                    and all(f["orientation_feasible"] for f in frames))
    return {
        "status": (
            "ORIENTATION_PRESERVING_CONSTRAINED_LIFT_ON_SAMPLED_PATH"
            if all_feasible else "CONSTRAINED_LIFT_NOT_ESTABLISHED"
        ),
        "map": (
            "Gray-prescribed 12 anchors; 51 interior vertices minimize graph "
            "Dirichlet energy subject to every audited signed-volume ratio >= eps"
        ),
        "path_sampling": {
            "ds": float(ds),
            "collapse_tol": float(collapse_tol),
            "generated_frames": path_frames_generated,
            "audited_frames": len(W),
            "terminal_min_anchor_separation": terminal_min_anchor_separation,
            "termination_reason": (
                "ANCHOR_COLLAPSE_TOLERANCE"
                if terminal_min_anchor_separation < collapse_tol
                else "MAX_STEPS_OR_OTHER_STOP"
            ),
            "entire_generated_segment_audited": len(W) == path_frames_generated,\n            "all_generated_path_frames_audited": len(frames) == path_frames_generated,
        },
        "counts": {
            "vertices": n,
            "anchors": len(anchors),
            "interior": len(interior),
            "fcc_edges": len(edge_ids),
            "orientation_test_simplices": len(simplices),
            "path_frames_requested": len(W),
            "frames_solved": len(frames),
        },
        "orientation_margin_eps": eps,
        "first_infeasible_frame": first_infeasible_frame,
        "first_solver_failure_frame": first_solver_failure_frame,
        "all_solver_calls_success": all(f["solver_success"] for f in frames),
        "all_returned_iterates_feasible": all(f["orientation_feasible"] for f in frames),
        "continuation_seed_policy": "last feasible iterate; infeasible iterate is never used as next seed",
        "frames": frames,
        "epistemic_status": {
            "anchor_motion": "EXACT_GRAY_JITTERBUG_PATH",
            "interior_map": "NONLINEAR_CONSTRAINED_GRAPH_DIRICHLET_MINIMIZER_CANDIDATE",
            "local_orientation": "NUMERICALLY_CHECKED_AT_SAMPLED_FRAMES",
            "global_injectivity": "NOT_TESTED",
            "physical_elasticity": "NOT_CLAIMED",
            "all_path_continuation": "NOT_ESTABLISHED_UNLESS_ALL_FRAMES_FEASIBLE",
        },
    }


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--ds", type=float, default=0.06)
    p.add_argument("--eps", type=float, default=1e-5)
    p.add_argument("--maxiter", type=int, default=250)
    p.add_argument("--max-frames", type=int, default=None)
    p.add_argument("--collapse-tol", type=float, default=0.03)
    p.add_argument("--output", type=Path, default=None)
    a = p.parse_args()
    r = audit(a.ds, a.eps, a.maxiter, a.max_frames, a.collapse_tol)
    s = json.dumps(r, indent=2)
    print(s)
    if a.output:
        a.output.write_text(s + "\n", encoding="utf-8")
    if r["status"] != "ORIENTATION_PRESERVING_CONSTRAINED_LIFT_ON_SAMPLED_PATH":
        raise SystemExit(2)


if __name__ == "__main__":
    main()

"""Fallback multi-start continuation for the nonlinear 64-TG Gray lift.

At each sampled Gray frame, first try the last feasible iterate. If that
initialization returns an infeasible point, retry from the unconstrained
graph-harmonic minimizer, a midpoint, and deterministic perturbations. This
tests optimizer-basin sensitivity; it is not a global feasibility certificate.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import minimize

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from audits.audit_64tg_gray_harmonic_lift import DATA, _build_extension
from audits.audit_64tg_constrained_lift import _constraint_factory
from audits.jitterbug_gray_kinematics import (
    cuboctahedron, tetrahedral_group, orbit_data, jitterbug_path, configs,
)


def audit(ds=0.06, eps=1e-5, maxiter=500, max_frames=60,
          random_starts=3, collapse_tol=0.03):
    data = json.loads(DATA.read_text(encoding="utf-8"))
    X, anchors, interior, edge_ids, _extension, anchor_to_gray, simplices, base_dets = _build_extension(data)
    n = len(X)

    L = np.zeros((n, n))
    for i, j in edge_ids:
        L[i, i] += 1.0
        L[j, j] += 1.0
        L[i, j] -= 1.0
        L[j, i] -= 1.0
    Lii = L[np.ix_(interior, interior)]
    Lia = L[np.ix_(interior, anchors)]

    V0 = cuboctahedron()
    T = tetrahedral_group()
    A, Qs = orbit_data(V0, T)
    path = jitterbug_path(V0, A, Qs, ds=ds, collapse_tol=collapse_tol)
    W = configs(path, A)
    requested = min(int(max_frames), len(W))
    if requested < 1:
        raise ValueError("max_frames must be positive")
    radii = np.linalg.norm(path, axis=1)
    pair_distances = np.linalg.norm(W[:, :, None, :] - W[:, None, :, :], axis=-1)
    diagonal = np.arange(12)
    pair_distances[:, diagonal, diagonal] = np.inf
    minimum_anchor_separation = np.min(pair_distances, axis=(1, 2))
    octahedral_radius = 1.0 / np.sqrt(2.0)

    cfun, cjac = _constraint_factory(X, interior, simplices, base_dets, eps)
    z = np.zeros((len(interior), 3)).ravel()
    frames = []

    for k, joints in enumerate(W[:requested]):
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

        def solve(name, initial):
            result = minimize(
                objective, initial, jac=objective_jac,
                constraints=[{
                    "type": "ineq",
                    "fun": lambda q, f=fixed: cfun(q, f),
                    "jac": lambda q, f=fixed: cjac(q, f),
                }],
                method="SLSQP",
                options={"maxiter": int(maxiter), "ftol": 1e-10, "disp": False},
            )
            candidate = np.asarray(result.x, dtype=float)
            margins = cfun(candidate, fixed)
            min_margin = float(np.min(margins))
            feasible = bool(np.isfinite(candidate).all() and min_margin >= -2e-7)
            return {
                "initialization": name,
                "candidate": candidate,
                "solver_success": bool(result.success),
                "solver_message": str(result.message),
                "iterations": int(result.nit),
                "objective": float(result.fun),
                "minimum_constraint_margin": min_margin,
                "minimum_oriented_simplex_volume_ratio": float(eps + min_margin),
                "orientation_feasible": feasible,
            }

        primary = solve("last_feasible_continuation", z)
        attempts = [primary]
        if primary["orientation_feasible"]:
            chosen = primary
        else:
            harmonic = -np.linalg.solve(Lii, linear).ravel()
            seeds = [
                ("unconstrained_graph_harmonic", harmonic),
                ("halfway_continuation_harmonic", 0.5 * (z + harmonic)),
            ]
            rng = np.random.default_rng(20261204 + k)
            scales = (1e-3, 1e-2, 5e-2, 1e-1)
            for i in range(random_starts):
                scale = scales[min(i, len(scales) - 1)]
                seeds.append((f"continuation_perturbation_{scale:g}", z + scale * rng.normal(size=z.size)))
            attempts.extend(solve(name, seed) for name, seed in seeds)
            feasible = [r for r in attempts if r["orientation_feasible"]]
            if not feasible:
                frames.append({
                    "frame": k,
                    "orientation_feasible": False,
                    "fallback_used": True,
                    "attempts": [
                        {key: value for key, value in r.items() if key != "candidate"}
                        for r in attempts
                    ],
                    "best_minimum_constraint_margin": float(max(r["minimum_constraint_margin"] for r in attempts)),
                })
                break
            chosen = min(feasible, key=lambda r: r["objective"])

        z = chosen["candidate"]
        frames.append({
            "frame": k,
            "orientation_feasible": True,
            "fallback_used": chosen["initialization"] != "last_feasible_continuation",
            "chosen_initialization": chosen["initialization"],
            "solver_success": chosen["solver_success"],
            "solver_message": chosen["solver_message"],
            "iterations": chosen["iterations"],
            "objective": chosen["objective"],
            "minimum_constraint_margin": chosen["minimum_constraint_margin"],
            "minimum_oriented_simplex_volume_ratio": chosen["minimum_oriented_simplex_volume_ratio"],
            "attempt_count": len(attempts),
            "attempts": [
                {key: value for key, value in r.items() if key != "candidate"}
                for r in attempts
            ],
        })

    all_requested_feasible = len(frames) == requested and all(f["orientation_feasible"] for f in frames)
    return {
        "audit": "64TG_CONSTRAINED_LIFT_FALLBACK_CONTINUATION",
        "status": "ORIENTATION_FEASIBLE_ON_REQUESTED_PREFIX" if all_requested_feasible else "NO_FEASIBLE_RETURNED_POINT_AT_FIRST_FAILED_SAMPLE",
        "path": {
            "ds": float(ds),
            "generated_frames": int(len(W)),
            "requested_frames": int(requested),
            "audited_frames": int(len(frames)),
            "collapse_tolerance": float(collapse_tol),
            "representative_radius_start": float(radii[0]),
            "representative_radius_end": float(radii[-1]),
            "representative_radius_minimum": float(np.min(radii)),
            "representative_radius_monotone_nonincreasing": bool(np.all(np.diff(radii) <= 1e-8)),
            "octahedral_endpoint_radius": float(octahedral_radius),
            "minimum_anchor_separation_over_samples": float(np.min(minimum_anchor_separation)),
            "terminal_minimum_anchor_separation": float(minimum_anchor_separation[-1]),
            "first_sample_below_octahedral_radius": next(
                (int(i) for i, value in enumerate(radii) if value < octahedral_radius - 1e-6),
                None,
            ),
            "first_sample_below_collapse_tolerance": next(
                (int(i) for i, value in enumerate(minimum_anchor_separation) if value < collapse_tol),
                None,
            ),
        },
        "problem": {
            "vertices": int(n),
            "anchors": int(len(anchors)),
            "interior_vertices": int(len(interior)),
            "fcc_edges": int(len(edge_ids)),
            "orientation_constraints": int(len(simplices)),
            "orientation_margin_eps": float(eps),
            "feasibility_tolerance": 2e-7,
        },
        "first_failed_frame": next((f["frame"] for f in frames if not f["orientation_feasible"]), None),
        "fallback_frames": [f["frame"] for f in frames if f.get("fallback_used")],
        "solver_warning_frames": [
            f["frame"] for f in frames
            if f["orientation_feasible"] and not f.get("solver_success", True)
        ],
        "frames": frames,
        "epistemic_status": {
            "anchor_motion": "NUMERICAL_GRAY_PATH_SAMPLES",
            "interior_map": "CONSTRAINED_GRAPH_DIRICHLET_MINIMIZER_CANDIDATE",
            "local_orientation": "NUMERICALLY_CHECKED_AT_REQUESTED_SAMPLES",
            "finite_multistart": "NOT_A_GLOBAL_FEASIBILITY_CERTIFICATE",
            "full_path_immersion": "NOT_ESTABLISHED_UNLESS_ALL_GENERATED_FRAMES_ARE_AUDITED",
            "global_nonexistence": "NOT_PROVED",
            "global_injectivity": "NOT_TESTED",
            "physical_elasticity": "NOT_CLAIMED",
        },
        "failure_is_not_a_geometric_no_go": True,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ds", type=float, default=0.06)
    parser.add_argument("--eps", type=float, default=1e-5)
    parser.add_argument("--maxiter", type=int, default=500)
    parser.add_argument("--max-frames", type=int, default=60)
    parser.add_argument("--random-starts", type=int, default=3)
    parser.add_argument("--collapse-tol", type=float, default=0.03)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()
    report = audit(args.ds, args.eps, args.maxiter, args.max_frames,
                   args.random_starts, args.collapse_tol)
    payload = json.dumps(report, indent=2, sort_keys=True, allow_nan=False)
    print(payload)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(payload + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

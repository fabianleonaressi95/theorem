"""Independent multi-start feasibility audit at a failed 64-TG continuation sample.

This diagnostic revisits one prescribed Gray-path frame using several
initializations of the existing orientation-constrained graph-Dirichlet
problem. A feasible point falsifies the earlier local optimizer failure at
that sample. Failure to find one is only a solver/search obstruction, never a
proof that the geometric feasible set is empty.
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


def _problem(ds: float, eps: float, target_frame: int, collapse_tol: float):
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
    if target_frame < 1 or target_frame >= len(W):
        raise ValueError(f"target_frame must be in [1, {len(W)-1}]")

    cfun, cjac = _constraint_factory(X, interior, simplices, base_dets, eps)

    def fixed_for_frame(k):
        uA = np.zeros((len(anchors), 3))
        for vertex_id, gray_id in anchor_to_gray.items():
            uA[anchors.index(vertex_id)] = W[k, gray_id] - X[vertex_id]
        fixed = X.copy()
        fixed[anchors] += uA
        return fixed, uA, Lia @ uA

    def objective_factory(linear):
        def objective(q):
            U = q.reshape(len(interior), 3)
            return float(0.5 * np.sum(U * (Lii @ U)) + np.sum(U * linear))

        def jacobian(q):
            U = q.reshape(len(interior), 3)
            return (Lii @ U + linear).ravel()

        return objective, jacobian

    z = np.zeros((len(interior), 3)).ravel()
    prelude = []
    for k in range(target_frame):
        fixed, _uA, linear = fixed_for_frame(k)
        objective, objective_jac = objective_factory(linear)
        result = minimize(
            objective, z, jac=objective_jac,
            constraints=[{
                "type": "ineq",
                "fun": lambda q, f=fixed: cfun(q, f),
                "jac": lambda q, f=fixed: cjac(q, f),
            }],
            method="SLSQP",
            options={"maxiter": 400, "ftol": 1e-10, "disp": False},
        )
        candidate = np.asarray(result.x, dtype=float)
        margins = cfun(candidate, fixed)
        min_margin = float(np.min(margins))
        feasible = bool(np.isfinite(candidate).all() and min_margin >= -2e-7)
        prelude.append({
            "frame": k,
            "solver_success": bool(result.success),
            "orientation_feasible": feasible,
            "minimum_constraint_margin": min_margin,
            "iterations": int(result.nit),
        })
        if not feasible:
            return {
                "status": "PRELUDE_DID_NOT_REACH_TARGET",
                "target_frame": target_frame,
                "prelude": prelude,
                "starts": [],
                "feasible_point_found": False,
                "failure_is_not_a_geometric_no_go": True,
            }
        # Preserve a feasible returned point even if SLSQP reports a warning.
        z = candidate

    fixed, _uA, linear = fixed_for_frame(target_frame)
    objective, objective_jac = objective_factory(linear)
    harmonic = -np.linalg.solve(Lii, linear).ravel()
    seeds = [
        ("last_feasible_continuation", z.copy()),
        ("unconstrained_graph_harmonic", harmonic.copy()),
        ("halfway_continuation_harmonic", 0.5 * (z + harmonic)),
    ]
    rng = np.random.default_rng(20261204 + target_frame)
    for i in range(3):
        scale = (1e-3, 1e-2, 5e-2)[i]
        seeds.append((f"continuation_perturbation_{scale:g}", z + scale * rng.normal(size=z.size)))

    results = []
    for name, initial in seeds:
        initial_margin = float(np.min(cfun(initial, fixed)))
        result = minimize(
            objective, initial, jac=objective_jac,
            constraints=[{
                "type": "ineq",
                "fun": lambda q, f=fixed: cfun(q, f),
                "jac": lambda q, f=fixed: cjac(q, f),
            }],
            method="SLSQP",
            options={"maxiter": 700, "ftol": 1e-10, "disp": False},
        )
        candidate = np.asarray(result.x, dtype=float)
        margins = cfun(candidate, fixed)
        min_margin = float(np.min(margins))
        feasible = bool(np.isfinite(candidate).all() and min_margin >= -2e-7)
        results.append({
            "initialization": name,
            "initial_minimum_constraint_margin": initial_margin,
            "solver_success": bool(result.success),
            "solver_message": str(result.message),
            "iterations": int(result.nit),
            "objective": float(result.fun),
            "minimum_constraint_margin": min_margin,
            "minimum_oriented_simplex_volume_ratio": float(eps + min_margin),
            "orientation_feasible": feasible,
        })

    feasible = [r for r in results if r["orientation_feasible"]]
    return {
        "audit": "64TG_CONSTRAINED_LIFT_MULTISTART_AT_FIRST_FAILED_SAMPLE",
        "status": "FEASIBLE_POINT_FOUND_AT_TARGET_SAMPLE" if feasible else "NO_FEASIBLE_POINT_FOUND_BY_MULTISTART",
        "target_frame": target_frame,
        "path": {
            "ds": float(ds),
            "generated_frames": int(len(W)),
            "collapse_tolerance": float(collapse_tol),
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
        "prelude": prelude,
        "starts": results,
        "feasible_point_found": bool(feasible),
        "solver_success_count": int(sum(r["solver_success"] for r in results)),
        "feasible_start_count": int(len(feasible)),
        "best_minimum_constraint_margin": float(max(r["minimum_constraint_margin"] for r in results)),
        "interpretation": (
            "A feasible returned point shows the earlier failure at this sample was not a geometric infeasibility."
            if feasible else
            "No tested initialization found a feasible returned point. This is an optimizer/search obstruction only; it is not a proof that the feasible set is empty."
        ),
        "epistemic_status": {
            "target_anchor_configuration": "NUMERICAL_GRAY_PATH_SAMPLE",
            "constraint_values_and_jacobians": "ANALYTICALLY_ASSEMBLED_FROM_EXISTING_AUDIT",
            "feasibility": "NUMERICALLY_CHECKED_FOR_FINITE_MULTI_START_SET",
            "global_geometric_nonexistence": "NOT_PROVED",
            "full_path_immersion": "NOT_ESTABLISHED",
            "global_injectivity": "NOT_TESTED",
        },
        "failure_is_not_a_geometric_no_go": True,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ds", type=float, default=0.06)
    parser.add_argument("--eps", type=float, default=1e-5)
    parser.add_argument("--target-frame", type=int, default=20)
    parser.add_argument("--collapse-tol", type=float, default=0.03)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()
    report = _problem(args.ds, args.eps, args.target_frame, args.collapse_tol)
    payload = json.dumps(report, indent=2, sort_keys=True, allow_nan=False)
    print(payload)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(payload + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

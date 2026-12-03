"""Deterministic multistart search for static Case-3 panel lifts.

The unknowns are the 12 physical joint centres and 8 panel-plane offsets.
The residual contains all 24 plane incidences and all 24 unit panel edges.
A small damped Gauss-Newton solver keeps this audit NumPy-only and reproducible.
Failed local solves are reported as failures of that seed, never as proofs of
global infeasibility.
"""
from __future__ import annotations

import argparse
import itertools
import json
import numpy as np

from scripts.audit_vesica_jitterbug_case3_panel_lift import (
    PANEL_LABELS, NORMAL_NODE, panel_incidence,
)
from scripts.audit_vesica_jitterbug_case3_lift_jacobian import (
    THETA, exact_candidate_points,
)
from scripts.audit_vesica_jitterbug_stachel_case3_graph import (
    configuration, COS_BAR,
)

PLANE_SCALE = 1.0
METRIC_SCALE = 1.0
NEAR_EXACT_TOL = 1e-8


def _problem(theta_c: float, theta_d: float):
    names = ("A", "B", "C", "D", "E", "F")
    graph = configuration(theta_c, theta_d)
    normals = {
        panel: graph[names.index(NORMAL_NODE[label])]
        for panel, label in PANEL_LABELS.items()
    }
    edges, incident = panel_incidence()
    edge_index = {edge: i for i, edge in enumerate(edges)}
    panels = list(PANEL_LABELS)
    metric_pairs = [
        (panel, edge_index[a], edge_index[b])
        for panel in panels
        for a, b in itertools.combinations(incident[panel], 2)
    ]
    dap_angle_residual = max(
        abs(float(normals[a] @ normals[b]) - COS_BAR) for a, b in edges
    )

    def residual(z):
        points = z[:36].reshape(12, 3)
        offsets = z[36:]
        values = []
        for pi, panel in enumerate(panels):
            n = normals[panel]
            for edge in incident[panel]:
                values.append((float(n @ points[edge_index[edge]]) - offsets[pi]) / PLANE_SCALE)
        for _, ia, ib in metric_pairs:
            delta = points[ia] - points[ib]
            values.append((float(delta @ delta) - 1.0) / METRIC_SCALE)
        return np.asarray(values, dtype=float)

    def pack(points):
        offsets = []
        for panel in panels:
            n = normals[panel]
            ids = [edge_index[e] for e in incident[panel]]
            offsets.append(float(np.mean(points[ids] @ n)))
        return np.r_[np.asarray(points, dtype=float).reshape(-1), offsets]

    return residual, pack, edges, incident, dap_angle_residual


def _jacobian(fun, x, step=1e-6):
    f0 = fun(x)
    J = np.empty((len(f0), len(x)), dtype=float)
    for k in range(len(x)):
        h = step * max(1.0, abs(float(x[k])))
        xp, xm = x.copy(), x.copy()
        xp[k] += h
        xm[k] -= h
        J[:, k] = (fun(xp) - fun(xm)) / (2.0 * h)
    return J


def _damped_gauss_newton(fun, initial, max_iter=160):
    x = np.asarray(initial, dtype=float).copy()
    lam = 1e-3
    r = fun(x)
    norm = float(np.linalg.norm(r))
    for iteration in range(max_iter):
        if norm < NEAR_EXACT_TOL:
            return x, norm, iteration, "near_exact"
        J = _jacobian(fun, x)
        normal = J.T @ J
        gradient = J.T @ r
        if float(np.linalg.norm(gradient, ord=np.inf)) < 1e-11:
            break
        diagonal = np.maximum(np.diag(normal), 1e-8)
        try:
            step = np.linalg.solve(normal + lam * np.diag(diagonal), -gradient)
        except np.linalg.LinAlgError:
            lam *= 10.0
            continue
        if not np.all(np.isfinite(step)):
            lam *= 10.0
            continue
        trial = x + step
        trial_r = fun(trial)
        trial_norm = float(np.linalg.norm(trial_r))
        if trial_norm < norm:
            x, r, norm = trial, trial_r, trial_norm
            lam = max(lam / 3.0, 1e-12)
            if np.linalg.norm(step) < 1e-11 * (1.0 + np.linalg.norm(x)):
                break
        else:
            lam = min(lam * 10.0, 1e12)
    status = "near_exact" if norm < NEAR_EXACT_TOL else "local_failure"
    return x, norm, iteration + 1, status


def scan(offsets=(-0.25, 0.0, 0.25), seeds=4, random_seed=20261203, max_iter=160):
    """Scan a deterministic square grid around (2pi/3, 2pi/3)."""
    if seeds < 2:
        raise ValueError("use at least two starts to make this a multistart audit")
    rng = np.random.default_rng(random_seed)
    base_points = exact_candidate_points()
    records = []
    continuation = None
    for dc in offsets:
        for dd in offsets:
            tc, td = THETA + float(dc), THETA + float(dd)
            try:
                fun, pack, edges, incident, angle_residual = _problem(tc, td)
            except ValueError as exc:
                records.append({
                    "theta_C": tc, "theta_D": td, "status": "invalid_spherical_branch",
                    "detail": str(exc),
                })
                continuation = None
                continue
            base = pack(base_points)
            starts = []
            if continuation is not None:
                starts.append(continuation.copy())
            starts.append(base.copy())
            while len(starts) < seeds:
                perturbed = base_points + rng.normal(0.0, 0.15 * len(starts), base_points.shape)
                starts.append(pack(perturbed))
            trials = []
            for si, start in enumerate(starts):
                solution, residual_norm, iterations, status = _damped_gauss_newton(
                    fun, start, max_iter=max_iter
                )
                trials.append({
                    "seed": si, "status": status,
                    "residual_norm": residual_norm, "iterations": iterations,
                })
                if status == "near_exact" and (
                    continuation is None or residual_norm < min(t["residual_norm"] for t in trials)
                ):
                    continuation = solution.copy()
            best_index = int(np.argmin([t["residual_norm"] for t in trials]))
            best = trials[best_index]
            records.append({
                "theta_C": tc, "theta_D": td,
                "status": "near_exact_lift_found" if best["status"] == "near_exact" else "no_near_exact_lift_found_by_these_starts",
                "best_residual_norm": best["residual_norm"],
                "best_seed": best["seed"],
                "dap_cosine_max_residual": angle_residual,
                "physical_panels": len(PANEL_LABELS),
                "physical_joints": len(edges),
                "plane_equations": 24,
                "unit_metric_equations": 24,
                "trials": trials,
            })
            if best["status"] == "near_exact":
                continuation = starts[best["seed"]].copy() if best["seed"] < len(starts) else None
            else:
                continuation = None
    return {
        "status": "SCAN_COMPLETE_NOT_A_GLOBAL_INFEASIBILITY_CERTIFICATE",
        "parameters": {
            "centre": [THETA, THETA],
            "offsets": [float(x) for x in offsets],
            "starts_per_point": int(seeds),
            "random_seed": int(random_seed),
            "residual_scales": {"plane_incidence": PLANE_SCALE, "unit_metric": METRIC_SCALE},
            "near_exact_tolerance": NEAR_EXACT_TOL,
        },
        "records": records,
        "interpretation": (
            "A near-exact record is a numerical candidate requiring independent constraint "
            "verification and full mechanical reconstruction. A failed local solve says only "
            "that the listed starts did not find a near-exact lift; it is not an infeasibility proof."
        ),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--offsets", type=float, nargs="+", default=[-0.25, 0.0, 0.25])
    parser.add_argument("--seeds", type=int, default=4)
    parser.add_argument("--random-seed", type=int, default=20261203)
    parser.add_argument("--max-iter", type=int, default=160)
    args = parser.parse_args()
    report = scan(tuple(args.offsets), args.seeds, args.random_seed, args.max_iter)
    print(json.dumps(report, indent=2))
    if report["status"] != "SCAN_COMPLETE_NOT_A_GLOBAL_INFEASIBILITY_CERTIFICATE":
        raise SystemExit("Case-3 multistart scan did not complete")


if __name__ == "__main__":
    main()

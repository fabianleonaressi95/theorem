"""Numerical feasibility search for the 24 Case-3 panel metric equations.

The 24x44 plane-incidence system is reduced by a full SVD to its 20-dimensional
nullspace. A translation gauge (zero centroid of the 12 physical joint centres)
is imposed during least squares. A positive result is only a numerically verified
static panel-coordinate candidate, not a 20-body/24-revolute mechanism.
"""
from __future__ import annotations

import argparse
import json
import itertools
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import least_squares

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit_vesica_jitterbug_case3_panel_lift import (
    assemble, PANEL_LABELS,
)

PLANE_TOL = 1e-8
METRIC_TOL = 1e-7
SEPARATION_TOL = 1e-6
GAUGE_WEIGHT = 10.0


def prepare(theta_c: float, theta_d: float):
    data = assemble(theta_c, theta_d)
    A = np.asarray(data["plane_matrix"], dtype=float)
    u, singular, vt = np.linalg.svd(A, full_matrices=True)
    rank = int(np.sum(singular > 1e-10))
    N = vt[rank:].T
    if A.shape != (24, 44) or rank != 24 or N.shape != (44, 20):
        raise ValueError(
            f"unexpected incidence system: shape={A.shape}, rank={rank}, null={N.shape}"
        )
    edges = list(data["physical_edges"])
    edge_index = {edge: i for i, edge in enumerate(edges)}
    pairs = [
        (edge_index[ea], edge_index[eb])
        for _panel, ea, eb in data["metric_pairs"]
    ]
    if len(pairs) != 24:
        raise ValueError(f"expected 24 metric pairs, got {len(pairs)}")
    return data, A, N, np.asarray(pairs, dtype=int), singular


def unpack(z, N):
    return N @ np.asarray(z, dtype=float)


def residual_and_jacobian(z, N, pairs):
    q = unpack(z, N)
    xyz = q[:36].reshape(12, 3)
    delta = xyz[pairs[:, 0]] - xyz[pairs[:, 1]]
    metric = np.einsum("ij,ij->i", delta, delta) - 1.0
    centroid = xyz.mean(axis=0)
    residual = np.concatenate((metric, GAUGE_WEIGHT * centroid))

    jq = np.zeros((27, 44), dtype=float)
    for row, (ia, ib) in enumerate(pairs):
        d = 2.0 * delta[row]
        jq[row, 3*ia:3*ia+3] = d
        jq[row, 3*ib:3*ib+3] = -d
    for axis in range(3):
        jq[24, axis:36:3] = GAUGE_WEIGHT / 12.0 if axis == 0 else 0.0
        jq[25, axis:36:3] = GAUGE_WEIGHT / 12.0 if axis == 1 else 0.0
        jq[26, axis:36:3] = GAUGE_WEIGHT / 12.0 if axis == 2 else 0.0
    return residual, jq @ N


def initial_coordinates(data, N, rng):
    edges = data["physical_edges"]
    q0 = np.zeros(44, dtype=float)
    xyz = rng.normal(0.0, 0.55, size=(12, 3))
    xyz -= xyz.mean(axis=0)
    q0[:36] = xyz.ravel()
    normals = data["panel_normals"]
    incident = data["incident_edges"]
    edge_index = {edge: i for i, edge in enumerate(edges)}
    for k, panel in enumerate(PANEL_LABELS):
        ids = [edge_index[e] for e in incident[panel]]
        q0[36 + k] = np.mean(xyz[ids] @ normals[panel])
    # Orthogonal projection onto ker(A), represented in the SVD basis.
    return N.T @ q0


def verify_candidate(q, A, pairs):
    xyz = q[:36].reshape(12, 3)
    plane_residual = float(np.max(np.abs(A @ q)))
    d = xyz[pairs[:, 0]] - xyz[pairs[:, 1]]
    metric_residuals = np.einsum("ij,ij->i", d, d) - 1.0
    metric_residual = float(np.max(np.abs(metric_residuals)))
    centroid_residual = float(np.linalg.norm(xyz.mean(axis=0)))
    separation = np.linalg.norm(xyz[:, None, :] - xyz[None, :, :], axis=2)
    separation += np.eye(12) * 1e6
    min_separation = float(np.min(separation))
    feasible = (
        plane_residual <= PLANE_TOL
        and metric_residual <= METRIC_TOL
        and min_separation > SEPARATION_TOL
        and centroid_residual <= 1e-7
    )
    return {
        "feasible": bool(feasible),
        "max_plane_residual": plane_residual,
        "max_squared_edge_residual": metric_residual,
        "centroid_norm": centroid_residual,
        "minimum_physical_joint_separation": min_separation,
        "all_24_metric_residuals": metric_residuals.tolist(),
    }


def solve_sample(theta_c, theta_d, starts=6, max_nfev=300, seed=20261203):
    data, A, N, pairs, singular = prepare(float(theta_c), float(theta_d))
    attempts = []
    candidates = []
    best = None
    for k in range(int(starts)):
        rng = np.random.default_rng(int(seed) + 1009*k)
        z0 = initial_coordinates(data, N, rng)
        result = least_squares(
            lambda z: residual_and_jacobian(z, N, pairs)[0],
            z0,
            jac=lambda z: residual_and_jacobian(z, N, pairs)[1],
            method="trf",
            max_nfev=int(max_nfev),
            ftol=1e-12,
            xtol=1e-12,
            gtol=1e-12,
        )
        q = unpack(result.x, N)
        check = verify_candidate(q, A, pairs)
        record = {
            "start": k,
            "success": bool(result.success),
            "status": int(result.status),
            "message": str(result.message),
            "nfev": int(result.nfev),
            "cost": float(result.cost),
            "optimality": float(result.optimality),
            **{key: value for key, value in check.items() if key != "all_24_metric_residuals"},
        }
        attempts.append(record)
        if best is None or result.cost < best["cost"]:
            best = {
                "cost": float(result.cost),
                "record": record,
                "coordinates": xyz_payload(q),
                "all_24_metric_residuals": check["all_24_metric_residuals"],
            }
        if check["feasible"]:
            candidates.append({
                "start": k,
                "coordinates": xyz_payload(q),
                **check,
            })

    feasible = bool(candidates)
    return {
        "parameters": {"theta_C": float(theta_c), "theta_D": float(theta_d)},
        "incidence_shape": list(A.shape),
        "incidence_rank": int(np.linalg.matrix_rank(A, tol=1e-10)),
        "nullity": int(N.shape[1]),
        "incidence_condition_number_nonzero_spectrum": float(singular[0] / singular[-1]),
        "solver": {
            "method": "scipy.optimize.least_squares(method='trf')",
            "starts": int(starts),
            "max_nfev_per_start": int(max_nfev),
            "seed": int(seed),
            "ftol_xtol_gtol": 1e-12,
            "plane_tolerance": PLANE_TOL,
            "squared_edge_tolerance": METRIC_TOL,
            "joint_separation_tolerance": SEPARATION_TOL,
            "translation_gauge": "zero centroid of 12 physical joint centres",
        },
        "status": (
            "FEASIBLE_NUMERICALLY_VERIFIED" if feasible
            else "NO_ROOT_FOUND_IN_SEARCH" if best is not None
            else "UNRESOLVED_NUMERICAL"
        ),
        "candidate_count": len(candidates),
        "candidates": candidates,
        "best_attempt": best,
        "attempts": attempts,
        "mechanical_lift_status": "NOT_ESTABLISHED",
        "epistemic_note": (
            "A feasible coordinate set satisfies the 8 panel-plane and 24 unit-edge "
            "conditions numerically. It is not yet a 20-body/24-revolute DAP mechanism. "
            "NO_ROOT_FOUND_IN_SEARCH is not a proof of nonexistence."
        ),
    }


def xyz_payload(q):
    return q[:36].reshape(12, 3).tolist()


def run_grid(grid=3, starts=6, max_nfev=300):
    values = np.linspace(0.35, 2.2, max(2, int(grid)))
    samples = []
    for tc in values:
        for td in values:
            try:
                samples.append(solve_sample(tc, td, starts, max_nfev))
            except (ValueError, np.linalg.LinAlgError) as exc:
                samples.append({
                    "parameters": {"theta_C": float(tc), "theta_D": float(td)},
                    "status": "UNRESOLVED_NUMERICAL",
                    "error": str(exc),
                    "candidate_count": 0,
                })
    count = sum(s.get("status") == "FEASIBLE_NUMERICALLY_VERIFIED" for s in samples)
    return {
        "status": "FEASIBLE_NUMERICALLY_VERIFIED" if count else "NO_ROOT_FOUND_IN_SEARCH",
        "grid": {"size": len(values), "values": values.tolist()},
        "starts_per_sample": int(starts),
        "samples": samples,
        "feasible_sample_count": count,
        "interpretation": (
            "At least one numerically verified static panel-coordinate candidate was found."
            if count else
            "No feasible candidate was found in this finite numerical search; this is not "
            "a proof that the Case-3 metric system has no solution."
        ),
    }


def solve_joint_parameter_search(starts=32, max_nfev=1200, seed=20261204, avoid_collapses=True):
    """Search jointly over the two Case-3 flex parameters and 44 panel variables.

    This avoids restricting the nonlinear metric solve to a finite parameter
    grid. The plane-incidence equations are included explicitly and differentiated
    with respect to theta_C/theta_D by centred finite differences; the metric and
    translation-gauge Jacobian blocks are analytic.
    """
    plane_weight = 20.0
    repulsion_distance = 0.05 if avoid_collapses else 0.0  # heuristic only
    repulsion_distance = 0.05 if avoid_collapses else 0.0  # search heuristic only
    repulsion_weight = 1.0 if avoid_collapses else 0.0
    repulsion_pairs = np.asarray(list(itertools.combinations(range(12), 2)), dtype=int)
    candidates = []
    attempts = []
    best = None
    h = 1e-6

    def evaluate(x, with_jac=False):
        q = x[:44]
        tc, td = float(x[44]), float(x[45])
        data, A, _N, pairs, _singular = prepare(tc, td)
        xyz = q[:36].reshape(12, 3)
        delta = xyz[pairs[:, 0]] - xyz[pairs[:, 1]]
        metric = np.einsum("ij,ij->i", delta, delta) - 1.0
        centroid = xyz.mean(axis=0)
        rep_delta = xyz[repulsion_pairs[:, 0]] - xyz[repulsion_pairs[:, 1]]
        rep_distance = np.linalg.norm(rep_delta, axis=1)
        repulsion = repulsion_weight * np.maximum(0.0, repulsion_distance - rep_distance)
        residual = np.concatenate((plane_weight * (A @ q), metric,
                                   GAUGE_WEIGHT * centroid, repulsion))
        if not with_jac:
            return residual
        J = np.zeros((117, 46), dtype=float)
        J[:24, :44] = plane_weight * A
        for col, (dtc, dtd) in enumerate(((h, 0.0), (0.0, h))):
            _dp, Ap, _Np, _pp, _sp = prepare(tc + dtc, td + dtd)
            _dm, Am, _Nm, _pm, _sm = prepare(tc - dtc, td - dtd)
            J[:24, 44 + col] = plane_weight * (((Ap - Am) / (2*h)) @ q)
        for row, (ia, ib) in enumerate(pairs):
            d = 2.0 * delta[row]
            J[24 + row, 3*ia:3*ia+3] = d
            J[24 + row, 3*ib:3*ib+3] = -d
        for axis in range(3):
            J[48 + axis, axis:36:3] = GAUGE_WEIGHT / 12.0
        for row, (ia, ib) in enumerate(repulsion_pairs):
            dist = rep_distance[row]
            if dist < repulsion_distance and dist > 1e-12:
                grad = -repulsion_weight * rep_delta[row] / dist
                J[51 + row, 3*ia:3*ia+3] = grad
                J[51 + row, 3*ib:3*ib+3] = -grad
        return residual, J

    for k in range(int(starts)):
        rng = np.random.default_rng(int(seed) + 7919*k)
        tc0 = float(rng.uniform(0.38, 2.17))
        td0 = float(rng.uniform(0.38, 2.17))
        data, _A, N, _pairs, _singular = prepare(tc0, td0)
        z0 = initial_coordinates(data, N, rng)
        q0 = unpack(z0, N)
        x0 = np.concatenate((q0, [tc0, td0]))
        result = least_squares(
            lambda x: evaluate(x),
            x0,
            jac=lambda x: evaluate(x, with_jac=True)[1],
            bounds=(np.concatenate((np.full(44, -np.inf), [0.35, 0.35])),
                    np.concatenate((np.full(44, np.inf), [2.2, 2.2]))),
            method="trf",
            max_nfev=int(max_nfev),
            ftol=1e-12, xtol=1e-12, gtol=1e-12,
        )
        q = result.x[:44]
        tc, td = map(float, result.x[44:46])
        data, A, _N, pairs, singular = prepare(tc, td)
        check = verify_candidate(q, A, pairs)
        record = {
            "start": k, "theta_C": tc, "theta_D": td,
            "success": bool(result.success), "nfev": int(result.nfev),
            "cost": float(result.cost), "optimality": float(result.optimality),
            **{key: value for key, value in check.items() if key != "all_24_metric_residuals"},
        }
        attempts.append(record)
        if best is None or result.cost < best["cost"]:
            best = {"cost": float(result.cost), "record": record,
                    "coordinates": xyz_payload(q),
                    "all_24_metric_residuals": check["all_24_metric_residuals"]}
        if check["feasible"]:
            candidates.append({
                "theta_C": tc, "theta_D": td, "coordinates": xyz_payload(q),
                **check,
            })

    degenerate_roots = [a for a in attempts
                        if a["max_plane_residual"] <= PLANE_TOL
                        and a["max_squared_edge_residual"] <= METRIC_TOL
                        and a["centroid_norm"] <= 1e-7
                        and a["minimum_physical_joint_separation"] <= SEPARATION_TOL]
    return {
        "status": ("FEASIBLE_NUMERICALLY_VERIFIED" if candidates else
                   "DEGENERATE_METRIC_ROOTS_ONLY" if degenerate_roots else
                   "NO_ROOT_FOUND_IN_SEARCH"),
        "search": "joint optimization over theta_C, theta_D and 44 panel variables",
        "starts": int(starts), "max_nfev_per_start": int(max_nfev),
        "seed": int(seed), "plane_residual_weight": plane_weight,
        "joint_separation_search_barrier": {"distance": repulsion_distance, "weight": repulsion_weight},
        "parameter_bounds": [0.35, 2.2],
        "candidate_count": len(candidates), "degenerate_metric_root_count": len(degenerate_roots),
        "candidates": candidates,
        "best_attempt": best, "attempts": attempts,
        "interpretation": (
            "A candidate passes all independent plane, metric, centroid, and joint-separation checks."
            if candidates else
            "Exact metric roots were found only with collapsed physical joints."
            if degenerate_roots else
            "No feasible candidate was found by this bounded joint parameter search; "
            "this is not a proof of nonexistence."
        ),
        "mechanical_lift_status": "NOT_ESTABLISHED",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--grid", type=int, default=3)
    parser.add_argument("--starts", type=int, default=6)
    parser.add_argument("--max-nfev", type=int, default=300)
    parser.add_argument("--joint-parameter-search", action="store_true")
    parser.add_argument("--allow-degenerate", action="store_true",
                        help="disable the joint-separation search barrier to expose degenerate exact roots")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    report = (solve_joint_parameter_search(args.starts, args.max_nfev,
                                            avoid_collapses=not args.allow_degenerate)
              if args.joint_parameter_search else
              run_grid(args.grid, args.starts, args.max_nfev))
    report = (
        solve_joint_parameter_search(
            args.starts,
            args.max_nfev,
            avoid_collapses=not args.allow_degenerate,
        )
        if args.joint_parameter_search
        else run_grid(args.grid, args.starts, args.max_nfev)
    )
    rendered = json.dumps(report, indent=2)
    print(rendered)
    if args.output:
        args.output.write_text(rendered + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

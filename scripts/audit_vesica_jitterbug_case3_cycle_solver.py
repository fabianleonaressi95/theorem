"""Exact rigid-triangle cycle-closure search for Stachel Case 3.

For each of the 256 labelled panel chiralities, solve the 15 scalar
fundamental-cycle equations in the eight panel phases. A found root is
independently reconstructed and checked against all 24 original unit-edge
constraints, all panel planes, and all 66 pairwise physical-joint distances.
A finite search failure is not a nonexistence proof.
"""
from __future__ import annotations

import argparse
import itertools
import json
from collections import deque
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import least_squares

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit_vesica_jitterbug_case3_panel_lift import (
    PANEL_LABELS, assemble, panel_incidence,
)

PLANE_TOL = 1e-8
METRIC_TOL = 1e-7
SEPARATION_TOL = 1e-6
TAU = 2.0 * np.pi


def _frame(normal):
    """Deterministic right-handed orthonormal frame of normal perpendicular."""
    n = np.asarray(normal, dtype=float)
    n = n / np.linalg.norm(n)
    # A fixed generic reference keeps the frame smooth as theta_C/theta_D
    # vary. Choosing the least-aligned coordinate axis would introduce gauge
    # jumps when the minimizing coordinate changes, corrupting parameter
    # finite-difference Jacobian columns.
    ref = np.array([1.0, 2.0, 3.0], dtype=float)
    ref /= np.linalg.norm(ref)
    a = ref - n * float(ref @ n)
    norm_a = float(np.linalg.norm(a))
    if norm_a < 1e-8:
        raise ValueError("fixed frame reference became parallel to a panel normal")
    a /= norm_a
    b = np.cross(n, a)
    return a, b


def _graph_data():
    edges, incident = panel_incidence()
    panels = list(PANEL_LABELS)
    panel_index = {p: i for i, p in enumerate(panels)}
    edge_index = {e: i for i, e in enumerate(edges)}
    slots = {
        (p, e): k
        for p in panels
        for k, e in enumerate(incident[p])
    }

    # Deterministic breadth-first spanning tree rooted at the first panel.
    adjacency = {p: [] for p in panels}
    for e in edges:
        u, v = e
        adjacency[u].append(v)
        adjacency[v].append(u)
    for p in panels:
        adjacency[p].sort()

    root = panels[0]
    parent = {root: None}
    tree_edges = set()
    queue = deque([root])
    while queue:
        p = queue.popleft()
        for q in adjacency[p]:
            if q not in parent:
                parent[q] = p
                tree_edges.add(tuple(sorted((p, q))))
                queue.append(q)
    if len(parent) != len(panels) or len(tree_edges) != len(panels) - 1:
        raise RuntimeError("cube incidence graph is not a connected tree after BFS")
    chords = [e for e in edges if e not in tree_edges]

    def tree_path(start, finish):
        # Unique path in the tree, returned as a vertex sequence.
        ancestors = {}
        node = start
        while node is not None:
            ancestors[node] = len(ancestors)
            node = parent[node]
        node = finish
        tail = []
        while node not in ancestors:
            tail.append(node)
            node = parent[node]
        lca = node
        head = []
        node = start
        while node != lca:
            head.append(node)
            node = parent[node]
        return head + [lca] + list(reversed(tail))

    cycles = []
    for u, v in chords:
        # Chord traversal u->v, followed by the tree path v->u.
        path = tree_path(v, u)
        terms = [(edge_index[(u, v)], 1)]
        for p, q in zip(path[:-1], path[1:]):
            e = tuple(sorted((p, q)))
            sign = 1 if (p, q) == e else -1
            terms.append((edge_index[e], sign))
        cycles.append(tuple(terms))
    if len(chords) != 5 or len(cycles) != 5:
        raise RuntimeError("Q3 must have cycle rank five")
    return panels, edges, incident, slots, edge_index, tree_edges, cycles, parent


def _local_vectors(phases, chirality, frames):
    """Return local joint vectors and their phase derivatives, [panel,slot,xyz]."""
    count = len(phases)
    r = np.empty((count, 3, 3), dtype=float)
    dr = np.empty_like(r)
    for p in range(count):
        a, b = frames[p]
        for k in range(3):
            angle = phases[p] + TAU * k / 3.0
            c, s = np.cos(angle), np.sin(angle)
            eps = chirality[p]
            r[p, k] = (a * c + eps * b * s) / np.sqrt(3.0)
            dr[p, k] = (-a * s + eps * b * c) / np.sqrt(3.0)
    return r, dr


def _edge_data(local, dlocal, panels, edges, slots, panel_index):
    d = np.empty((len(edges), 3), dtype=float)
    dd = np.zeros((len(edges), 3, len(panels)), dtype=float)
    for ei, (u, v) in enumerate(edges):
        iu, iv = panel_index[u], panel_index[v]
        ku, kv = slots[(u, (u, v))], slots[(v, (u, v))]
        d[ei] = local[iu, ku] - local[iv, kv]
        dd[ei, :, iu] = dlocal[iu, ku]
        dd[ei, :, iv] = -dlocal[iv, kv]
    return d, dd


def cycle_residual_and_jacobian(phases, chirality, model):
    panels, edges, _incident, slots, _edge_index, _tree, cycles, _parent, frames, pidx = model
    local, dlocal = _local_vectors(phases, chirality, frames)
    edge_d, edge_j = _edge_data(local, dlocal, panels, edges, slots, pidx)
    residual = np.zeros((len(cycles), 3), dtype=float)
    jac = np.zeros((len(cycles), 3, len(panels)), dtype=float)
    for ci, terms in enumerate(cycles):
        for ei, sign in terms:
            residual[ci] += sign * edge_d[ei]
            jac[ci] += sign * edge_j[ei]
    return residual.ravel(), jac.reshape(3 * len(cycles), len(panels))


def build_model(theta_c, theta_d):
    data = assemble(float(theta_c), float(theta_d))
    graph = _graph_data()
    panels, edges, incident, slots, edge_index, tree, cycles, parent = graph
    frames = [_frame(data["panel_normals"][p]) for p in panels]
    model = (panels, edges, incident, slots, edge_index, tree, cycles,
             parent, frames, {p: i for i, p in enumerate(panels)})
    return data, model


def reconstruct(phases, chirality, model):
    (panels, edges, incident, slots, edge_index, tree_edges, cycles,
     parent, frames, panel_index) = model
    local, dlocal = _local_vectors(phases, chirality, frames)
    edge_d, _ = _edge_data(local, dlocal, panels, edges, slots, panel_index)

    centres = {panels[0]: np.zeros(3, dtype=float)}
    queue = deque([panels[0]])
    while queue:
        p = queue.popleft()
        for q in sorted(v for v in panels if tuple(sorted((p, v))) in tree_edges):
            if q in centres:
                continue
            ei = edge_index[tuple(sorted((p, q)))]
            u, v = edges[ei]
            # c_v - c_u = d_e for canonical edge orientation u->v.
            centres[q] = centres[p] + (edge_d[ei] if p == u else -edge_d[ei])
            queue.append(q)

    joint_points = []
    for e in edges:
        u, v = e
        iu, iv = panel_index[u], panel_index[v]
        ku, kv = slots[(u, e)], slots[(v, e)]
        xu = centres[u] + local[iu, ku]
        xv = centres[v] + local[iv, kv]
        joint_points.append(0.5 * (xu + xv))
    joints = np.asarray(joint_points)
    shift = joints.mean(axis=0)
    joints -= shift
    centres = {p: c - shift for p, c in centres.items()}

    plane_residuals = []
    metric_residuals = []
    for p in panels:
        pts = np.asarray([
            centres[p] + local[panel_index[p], k] for k in range(3)
        ])
        n = np.cross(frames[panel_index[p]][0], frames[panel_index[p]][1])
        plane_residuals.extend((pts - pts.mean(axis=0)) @ n)
        metric_residuals.extend(
            [float(np.sum((pts[i] - pts[j])**2) - 1.0)
             for i, j in itertools.combinations(range(3), 2)]
        )
    pair_distances = [
        float(np.linalg.norm(joints[i] - joints[j]))
        for i, j in itertools.combinations(range(len(edges)), 2)
    ]
    cycle_residual, _ = cycle_residual_and_jacobian(phases, chirality, model)
    return {
        "joint_coordinates": joints.tolist(),
        "panel_centres": [centres[p].tolist() for p in panels],
        "max_plane_residual": float(np.max(np.abs(plane_residuals))),
        "max_squared_edge_residual": float(np.max(np.abs(metric_residuals))),
        "max_cycle_residual": float(np.max(np.abs(cycle_residual))),
        "centroid_norm": float(np.linalg.norm(joints.mean(axis=0))),
        "minimum_physical_joint_separation": float(min(pair_distances)),
        "all_24_plane_residuals": [float(x) for x in plane_residuals],
        "all_24_metric_residuals": [float(x) for x in metric_residuals],
        "all_66_pairwise_separations": pair_distances,
    }


def _phase_distance(a, b):
    delta = (np.asarray(a) - np.asarray(b) + np.pi) % TAU - np.pi
    return float(np.linalg.norm(delta))


def solve(theta_c=0.7, theta_d=1.3, starts_per_chirality=3,
          max_nfev=500, seed=20261204, root_tolerance=1e-8):
    data, model = build_model(theta_c, theta_d)
    panels = model[0]
    roots = []
    attempts = []
    total = 0

    # Lexicographic order: (-1,+1)^8.
    chirality_branches = list(itertools.product((-1, 1), repeat=len(panels)))
    for branch_index, chirality_tuple in enumerate(chirality_branches):
        chirality = np.asarray(chirality_tuple, dtype=float)
        for start_index in range(int(starts_per_chirality)):
            total += 1
            if start_index == 0:
                x0 = np.zeros(len(panels), dtype=float)
            else:
                rng = np.random.default_rng(
                    int(seed) + 1009 * branch_index + 9176 * start_index
                )
                x0 = rng.uniform(-np.pi, np.pi, size=len(panels))
            result = least_squares(
                lambda x: cycle_residual_and_jacobian(x, chirality, model)[0],
                x0,
                jac=lambda x: cycle_residual_and_jacobian(x, chirality, model)[1],
                method="trf",
                max_nfev=int(max_nfev),
                ftol=1e-12, xtol=1e-12, gtol=1e-12,
            )
            residual, _ = cycle_residual_and_jacobian(result.x, chirality, model)
            residual_norm = float(np.linalg.norm(residual))
            record = {
                "branch_index": branch_index,
                "chirality": list(chirality_tuple),
                "start_index": start_index,
                "success": bool(result.success),
                "nfev": int(result.nfev),
                "cost": float(result.cost),
                "cycle_residual_norm": residual_norm,
            }
            attempts.append(record)
            if residual_norm > root_tolerance:
                continue
            checked = reconstruct(result.x, chirality, model)
            admissible = (
                checked["max_plane_residual"] <= PLANE_TOL
                and checked["max_squared_edge_residual"] <= METRIC_TOL
                and checked["max_cycle_residual"] <= root_tolerance
                and checked["centroid_norm"] <= 1e-7
            )
            degenerate = checked["minimum_physical_joint_separation"] <= SEPARATION_TOL
            status = ("NONDEGENERATE_ROOT" if admissible and not degenerate else
                      "DEGENERATE_ROOT" if admissible and degenerate else
                      "CYCLE_ROOT_FAILED_INDEPENDENT_CHECK")
            if status == "CYCLE_ROOT_FAILED_INDEPENDENT_CHECK":
                continue
            if not any(
                root["status"] == status
                and tuple(root["chirality"]) == chirality_tuple
                and _phase_distance(root["phases"], result.x) < 1e-6
                for root in roots
            ):
                roots.append({
                    "status": status,
                    "chirality": list(chirality_tuple),
                    "phases": (np.asarray(result.x) % TAU).tolist(),
                    **checked,
                })

    nondegenerate = sum(r["status"] == "NONDEGENERATE_ROOT" for r in roots)
    degenerate = sum(r["status"] == "DEGENERATE_ROOT" for r in roots)
    return {
        "status": ("NONDEGENERATE_ROOTS_FOUND" if nondegenerate else
                   "DEGENERATE_ROOTS_ONLY" if degenerate else
                   "NO_ROOT_FOUND_IN_SEARCH"),
        "parameters": {"theta_C": float(theta_c), "theta_D": float(theta_d)},
        "search": {
            "chirality_branches": len(chirality_branches),
            "branches_visited": len(chirality_branches),
            "starts_per_chirality": int(starts_per_chirality),
            "total_starts": total,
            "max_nfev_per_start": int(max_nfev),
            "seed": int(seed),
            "root_tolerance": float(root_tolerance),
            "phase_domain": "R/(2*pi Z)^8",
            "branch_order": "lexicographic product((-1,+1), repeat=8)",
        },
        "cycle_basis": {
            "edge_count": len(model[1]),
            "vertex_count": len(model[0]),
            "cycle_rank": len(model[6]),
            "scalar_residual_count": 3 * len(model[6]),
            "spanning_tree_edges": [list(e) for e in sorted(model[5])],
            "chord_edges": [list(e) for e in model[1] if e not in model[5]],
        },
        "attempt_count": len(attempts),
        "root_count": len(roots),
        "nondegenerate_root_count": nondegenerate,
        "degenerate_root_count": degenerate,
        "roots": roots,
        "attempts": attempts,
        "independent_metric_baseline": {
            "plane_matrix_rank": int(np.linalg.matrix_rank(data["plane_matrix"], tol=1e-10)),
            "plane_matrix_shape": list(data["plane_matrix"].shape),
            "original_metric_equation_count": len(data["metric_pairs"]),
        },
        "epistemic_note": (
            "All 256 discrete chirality branches were visited with the stated finite "
            "deterministic multi-start budget. Any reported root is checked independently. "
            "NO_ROOT_FOUND_IN_SEARCH is not a proof of nonexistence; interval or algebraic "
            "certification would be required for exclusion."
        ),
        "mechanical_lift_status": "NOT_ESTABLISHED",
    }



def solve_joint_parameters(starts_per_chirality=4, max_nfev=700,
                           seed=20261204, root_tolerance=1e-8,
                           parameter_bounds=(0.35, 2.2)):
    """Search the full ten-dimensional system: eight phases plus theta_C/theta_D.

    Phase derivatives are analytic. The two geometry-parameter columns are
    centred finite differences of the exact cycle residual, with the panel
    frames rebuilt at each perturbed parameter value.
    """
    panels = list(PANEL_LABELS)
    branches = list(itertools.product((-1, 1), repeat=len(panels)))
    roots, attempts = [], []
    lower, upper = map(float, parameter_bounds)
    h = 2e-6

    def residual_and_jacobian_joint(x, chirality):
        phases = np.asarray(x[:8], dtype=float)
        tc, td = map(float, x[8:10])
        _data, model = build_model(tc, td)
        residual, phase_jac = cycle_residual_and_jacobian(
            phases, chirality, model
        )
        jac = np.zeros((15, 10), dtype=float)
        jac[:, :8] = phase_jac
        for col, (dtc, dtd) in enumerate(((h, 0.0), (0.0, h))):
            _dp, model_p = build_model(tc + dtc, td + dtd)
            _dm, model_m = build_model(tc - dtc, td - dtd)
            rp = cycle_residual_and_jacobian(
                phases, chirality, model_p
            )[0]
            rm = cycle_residual_and_jacobian(
                phases, chirality, model_m
            )[0]
            jac[:, 8 + col] = (rp - rm) / (2.0 * h)
        return residual, jac, model

    for branch_index, chirality_tuple in enumerate(branches):
        chirality = np.asarray(chirality_tuple, dtype=float)
        for start_index in range(int(starts_per_chirality)):
            if start_index == 0 and branch_index == 0:
                # Retain the diagonal parameter as a deterministic reference
                # start for the all-negative chirality branch.
                phases0 = np.zeros(8, dtype=float)
                tc0 = 1.2446686345053117
                td0 = 1.2446686345053117
            else:
                # One reproducible, branch-specific point per remaining branch
                # avoids spending the entire budget at the same phase vector.
            if start_index == 0:
                phases0 = np.zeros(8, dtype=float)
                tc0 = 1.2446686345053117
                td0 = 1.2446686345053117
            elif start_index == 1:
                phases0 = np.zeros(8, dtype=float)
                tc0 = 2.0 * np.pi / 3.0
                td0 = 2.0 * np.pi / 3.0
            else:
                rng = np.random.default_rng(
                    int(seed) + 1009 * branch_index + 9176 * start_index
                )
                phases0 = rng.uniform(-np.pi, np.pi, size=8)
                tc0 = float(rng.uniform(lower + 0.03, upper - 0.03))
                td0 = float(rng.uniform(lower + 0.03, upper - 0.03))
            x0 = np.concatenate((phases0, [tc0, td0]))

            def fun(x):
                return residual_and_jacobian_joint(x, chirality)[0]

            def jac(x):
                return residual_and_jacobian_joint(x, chirality)[1]

            result = least_squares(
                fun, x0, jac=jac,
                bounds=(
                    np.concatenate((np.full(8, -np.inf), [lower, lower])),
                    np.concatenate((np.full(8, np.inf), [upper, upper])),
                ),
                method="trf", max_nfev=int(max_nfev),
                ftol=1e-12, xtol=1e-12, gtol=1e-12,
            )
            residual, _jac, model = residual_and_jacobian_joint(
                result.x, chirality
            )
            residual_norm = float(np.linalg.norm(residual))
            record = {
                "branch_index": branch_index,
                "chirality": list(chirality_tuple),
                "start_index": start_index,
                "theta_C": float(result.x[8]),
                "theta_D": float(result.x[9]),
                "success": bool(result.success),
                "nfev": int(result.nfev),
                "cost": float(result.cost),
                "cycle_residual_norm": residual_norm,
            }
            attempts.append(record)
            if residual_norm > root_tolerance:
                continue

            checked = reconstruct(result.x[:8], chirality, model)
            admissible = (
                checked["max_plane_residual"] <= PLANE_TOL
                and checked["max_squared_edge_residual"] <= METRIC_TOL
                and checked["max_cycle_residual"] <= root_tolerance
                and checked["centroid_norm"] <= 1e-7
            )
            degenerate = (
                checked["minimum_physical_joint_separation"] <= SEPARATION_TOL
            )
            status = (
                "NONDEGENERATE_ROOT" if admissible and not degenerate else
                "DEGENERATE_ROOT" if admissible and degenerate else
                "CYCLE_ROOT_FAILED_INDEPENDENT_CHECK"
            )
            if status == "CYCLE_ROOT_FAILED_INDEPENDENT_CHECK":
                continue
            phases = np.asarray(result.x[:8]) % TAU
            duplicate = any(
                root["status"] == status
                and tuple(root["chirality"]) == chirality_tuple
                and abs(root["theta_C"] - float(result.x[8])) < 1e-6
                and abs(root["theta_D"] - float(result.x[9])) < 1e-6
                and _phase_distance(root["phases"], phases) < 1e-6
                for root in roots
            )
            if not duplicate:
                roots.append({
                    "status": status,
                    "chirality": list(chirality_tuple),
                    "phases": phases.tolist(),
                    "theta_C": float(result.x[8]),
                    "theta_D": float(result.x[9]),
                    **checked,
                })

    nondegenerate = sum(r["status"] == "NONDEGENERATE_ROOT" for r in roots)
    degenerate = sum(r["status"] == "DEGENERATE_ROOT" for r in roots)
    return {
        "status": (
            "NONDEGENERATE_ROOTS_FOUND" if nondegenerate else
            "DEGENERATE_ROOTS_ONLY" if degenerate else
            "NO_ROOT_FOUND_IN_SEARCH"
        ),
        "unknowns": [
            "phi_K123", "phi_K124", "phi_K135", "phi_K145",
            "phi_K236", "phi_K246", "phi_K356", "phi_K456",
            "theta_C", "theta_D",
        ],
        "search": {
            "chirality_branches": len(branches),
            "branches_visited": len(branches),
            "starts_per_chirality": int(starts_per_chirality),
            "total_starts": len(attempts),
            "max_nfev_per_start": int(max_nfev),
            "seed": int(seed),
            "parameter_bounds": [lower, upper],
            "geometry_parameter_jacobian": "centred finite differences, h=2e-6",
            "phase_jacobian": "analytic",
            "root_tolerance": float(root_tolerance),
        },
        "cycle_basis": {
            "edge_count": 12,
            "vertex_count": 8,
            "cycle_rank": 5,
            "scalar_residual_count": 15,
        },
        "attempt_count": len(attempts),
        "root_count": len(roots),
        "nondegenerate_root_count": nondegenerate,
        "degenerate_root_count": degenerate,
        "roots": roots,
        "attempts": attempts,
        "epistemic_note": (
            "This is a finite deterministic search over all 256 chirality branches "
            "and the stated starts. Roots pass independent plane, metric and 66-pair "
            "separation checks. Failure to find a nondegenerate root is not a proof "
            "of nonexistence; certified interval/algebraic exclusion remains open."
        ),
        "mechanical_lift_status": "NOT_ESTABLISHED",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--theta-c", type=float, default=0.7)
    parser.add_argument("--theta-d", type=float, default=1.3)
    parser.add_argument("--starts-per-chirality", type=int, default=4)
    parser.add_argument("--max-nfev", type=int, default=500)
    parser.add_argument("--seed", type=int, default=20261204)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    report = solve_joint_parameters(args.starts_per_chirality, args.max_nfev,
                                    args.seed)
    rendered = json.dumps(report, indent=2)
    print(rendered)
    if args.output:
        args.output.write_text(rendered + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

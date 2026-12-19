#!/usr/bin/env python3
"""Metric identification of the 600-cell vertex link with the Jitterbug icosahedron,
plus an exact audit of the original Jitterbug vertex circumradius.

The comparison is an intrinsic S^2 metric statement. It does not construct a
Frolov throat or a two-ended spacetime.
"""
from __future__ import annotations

import itertools
import json
import math
from pathlib import Path
import sys

import numpy as np

try:
    from scripts.audits.frolov_600cell_gap_bridge import vertices
except ModuleNotFoundError:  # support direct execution from the repository root
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from frolov_600cell_gap_bridge import vertices

import numpy as np

from scripts.audits.frolov_600cell_gap_bridge import vertices


def standard_icosahedron() -> np.ndarray:
    phi = (1.0 + math.sqrt(5.0)) / 2.0
    points = []
    for a, b in itertools.product((-1.0, 1.0), repeat=2):
        points.append((0.0, a, b * phi))
        points.append((a, b * phi, 0.0))
        points.append((a * phi, 0.0, b))
    out = np.asarray(points, dtype=float)
    out /= np.linalg.norm(out, axis=1)[:, None]
    return out


def graph_isomorphism(a: np.ndarray, b: np.ndarray) -> list[int]:
    """Return p with a[i,j] == b[p[i],p[j]], using degree-refined backtracking."""
    n = a.shape[0]
    if b.shape != (n, n):
        raise ValueError("adjacency matrices must have the same square shape")
    da, db = a.sum(axis=1), b.sum(axis=1)
    if sorted(da.tolist()) != sorted(db.tolist()):
        raise AssertionError("degree multisets differ")
    order = sorted(range(n), key=lambda i: (-int(da[i]), -int(np.sum(a[i]))))
    mapping = [-1] * n
    used: set[int] = set()

    def visit(k: int) -> bool:
        if k == n:
            return True
        i = order[k]
        candidates = [j for j in range(n) if j not in used and db[j] == da[i]]
        for j in candidates:
            if all(a[i, order[t]] == b[j, mapping[order[t]]] for t in range(k)):
                mapping[i] = j
                used.add(j)
                if visit(k + 1):
                    return True
                used.remove(j)
                mapping[i] = -1
        return False

    if not visit(0):
        raise AssertionError("icosahedral link graphs are not isomorphic")
    return mapping


def jitterbug_radius(gamma: float, edge_length: float = 1.0) -> float:
    return edge_length * math.sqrt((1.0 + 2.0 * math.cos(gamma) ** 2) / 3.0)


def jitterbug_radius_derivative(gamma: float, edge_length: float = 1.0) -> float:
    c, s = math.cos(gamma), math.sin(gamma)
    return -2.0 * edge_length * s * c / math.sqrt(3.0 * (1.0 + 2.0 * c * c))


def audit() -> dict:
    phi = (1.0 + math.sqrt(5.0)) / 2.0
    q = vertices()
    qgram = q @ q.T
    qadj = np.isclose(qgram, phi / 2.0, atol=2e-12, rtol=0.0)
    np.fill_diagonal(qadj, False)
    if not np.all(qadj.sum(axis=1) == 12):
        raise AssertionError("600-cell graph must be 12-regular")

    source_vertex = 0
    neighbours = np.flatnonzero(qadj[source_vertex])
    q0 = q[source_vertex]
    c = phi / 2.0
    tangent = (q[neighbours] - c * q0[None, :]) / math.sqrt(1.0 - c * c)
    link_gram = tangent @ tangent.T
    link_adj = np.isclose(link_gram, 1.0 / math.sqrt(5.0), atol=3e-12, rtol=0.0)
    np.fill_diagonal(link_adj, False)

    ico = standard_icosahedron()
    ico_gram = ico @ ico.T
    ico_adj = np.isclose(ico_gram, 1.0 / math.sqrt(5.0), atol=3e-12, rtol=0.0)
    np.fill_diagonal(ico_adj, False)
    if not (np.all(link_adj.sum(axis=1) == 5) and np.all(ico_adj.sum(axis=1) == 5)):
        raise AssertionError("both angular graphs must be 5-regular")

    permutation = graph_isomorphism(link_adj.astype(int), ico_adj.astype(int))
    matched_gram = ico_gram[np.ix_(permutation, permutation)]
    gram_residual = float(np.max(np.abs(link_gram - matched_gram)))
    if gram_residual > 2e-10:
        raise AssertionError(f"metric Gram congruence failed: {gram_residual}")

    edge_dot = 1.0 / math.sqrt(5.0)
    chord = math.sqrt(2.0 - 2.0 * edge_dot)
    gamma_ico = math.acos(math.sqrt((3.0 * ((math.sqrt(10.0 + 2.0 * math.sqrt(5.0)) / 4.0) ** 2) - 1.0) / 2.0))
    endpoint = math.pi / 3.0
    sample = [jitterbug_radius(g, 1.0) for g in np.linspace(-endpoint, endpoint, 1001)]
    if not math.isclose(jitterbug_radius(0.0), 1.0, abs_tol=1e-14):
        raise AssertionError("VE circumradius checkpoint failed")
    if not math.isclose(jitterbug_radius(endpoint), 1.0 / math.sqrt(2.0), abs_tol=1e-14):
        raise AssertionError("octahedron circumradius checkpoint failed")
    if not math.isclose(jitterbug_radius(gamma_ico), math.sqrt(10.0 + 2.0 * math.sqrt(5.0)) / 4.0, abs_tol=2e-12):
        raise AssertionError("icosahedron circumradius checkpoint failed")

    return {
        "schema": "jitterbug-600cell-link-metric-and-radius-audit-v1",
        "metric_identification": {
            "status": "NUMERICALLY_CHECKED_EXACT_GRAM_FORM",
            "600cell_link_vertices": 12,
            "600cell_link_edges": int(link_adj.sum() // 2),
            "jitterbug_icosahedron_vertices": 12,
            "jitterbug_icosahedron_edges": int(ico_adj.sum() // 2),
            "graph_isomorphism_permutation_link_to_standard": permutation,
            "common_adjacent_vertex_dot_product": "1/sqrt(5)",
            "unit_sphere_edge_chord": "sqrt(2 - 2/sqrt(5))",
            "unit_sphere_edge_chord_numeric": chord,
            "full_gram_matrix_max_abs_residual": gram_residual,
            "interpretation": "The two independently constructed regular icosahedra are congruent as unit-sphere metric point sets, up to vertex permutation and an orthogonal transformation."
        },
        "jitterbug_radius": {
            "source_parameterization": "r_J(gamma)=EL*sqrt((1+2*cos(gamma)^2)/3)",
            "first_derivative": "-2*EL*sin(gamma)*cos(gamma)/sqrt(3*(1+2*cos(gamma)^2))",
            "second_derivative_at_ve_gamma_0": "-2*EL/3",
            "domain": "gamma in [-pi/3, pi/3]",
            "octahedron_endpoint_radius_over_EL": 1.0 / math.sqrt(2.0),
            "ve_radius_over_EL": 1.0,
            "icosahedron_checkpoint_gamma_degrees": math.degrees(gamma_ico),
            "icosahedron_radius_over_EL": math.sqrt(10.0 + 2.0 * math.sqrt(5.0)) / 4.0,
            "sampled_radius_min_over_EL": min(sample),
            "sampled_radius_max_over_EL": max(sample),
            "throat_test": "FAILS_AS_DIRECT_IDENTIFICATION: gamma=0 is a strict maximum (r''(0)=-2*EL/3), while the endpoints have nonzero first derivative.",
            "scope_warning": "This is the circumradius of the original Jitterbug vertices, not a Frolov areal radius. No proper-radial coordinate, two-ended gluing, lapse alpha(l), stress tensor, or Einstein solution is derived."
        },
        "epistemic_status": {
            "icosahedral_metric": "NUMERICALLY_CHECKED_EXACT_FORM_FROM_ALGEBRAIC_INNER_PRODUCTS",
            "jitterbug_radius_reduction": "EXACT_ALGEBRAIC_REDUCTION_FROM_GRAY_PARAMETERIZATION",
            "frolov_throat_identification": "OPEN"
        }
    }


if __name__ == "__main__":
    result = audit()
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    rendered = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")

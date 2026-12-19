#!/usr/bin/env python3
"""Metric congruence audit: Jitterbug icosahedron vs 600-cell vertex link.

The two coordinate constructions are independent:
  (1) the standard Euclidean regular icosahedron used as the ideal Jitterbug
      icosahedral checkpoint (unit circumradius);
  (2) the 12 neighbours of a 600-cell vertex, projected to its tangent S^2.

A graph isomorphism is found without using coordinates to choose the
correspondence. The full Gram matrices are then compared. This certifies
congruence of the ideal regular icosahedral metrics, not a rigid-body pose
or a complete Jitterbug linkage trajectory.
"""
from __future__ import annotations

import itertools
import json
import math

import numpy as np

from scripts.audits.frolov_600cell_gap_bridge import vertices


def standard_icosahedron_unit_vertices() -> np.ndarray:
    """Return 12 unit-radius vertices in the standard cyclic coordinates."""
    phi = (1.0 + math.sqrt(5.0)) / 2.0
    points = []
    for s1, s2 in itertools.product((-1.0, 1.0), repeat=2):
        points.extend((
            (0.0, s1, s2 * phi),
            (s2 * phi, 0.0, s1),
            (s1, s2 * phi, 0.0),
        ))
    out = np.asarray(points, dtype=float)
    out /= np.linalg.norm(out, axis=1)[:, None]
    return out


def _graph_isomorphism(source: np.ndarray, target: np.ndarray) -> list[int]:
    """Backtracking isomorphism; output maps each source index to target index."""
    n = source.shape[0]
    if target.shape != (n, n):
        raise ValueError("source and target adjacency matrices must be square/equal")
    if not np.array_equal(source.sum(axis=1), target.sum(axis=1)):
        raise AssertionError("degree sequences differ")
    mapping: list[int | None] = [None] * n
    used: set[int] = set()

    def search(depth: int) -> list[int] | None:
        if depth == n:
            return [int(x) for x in mapping]
        unassigned = [i for i in range(n) if mapping[i] is None]
        # Maximise constraints from already assigned vertices.
        i = max(unassigned, key=lambda x: sum(\n            mapping[h] is not None and bool(source[x, h])\n            for h in range(n)\n        ))
        for j in range(n):
            if j in used:
                continue
            if all(
                bool(source[i, h]) == bool(target[j, int(mapping[h])])
                for h in range(n) if mapping[h] is not None
            ):
                mapping[i] = j
                used.add(j)
                result = search(depth + 1)
                if result is not None:
                    return result
                used.remove(j)
                mapping[i] = None
        return None

    result = search(0)
    if result is None:
        raise AssertionError("icosahedral adjacency graphs are not isomorphic")
    return result


def audit_metric_congruence(vertex_index: int = 0) -> dict:
    phi = (1.0 + math.sqrt(5.0)) / 2.0
    cell = vertices()
    if cell.shape != (120, 4):
        raise AssertionError("expected 120 unit quaternion vertices")
    cell_gram = cell @ cell.T
    cell_adj = np.isclose(cell_gram, phi / 2.0, atol=2e-12, rtol=0.0)
    np.fill_diagonal(cell_adj, False)
    if not np.all(cell_adj.sum(axis=1) == 12):
        raise AssertionError("600-cell graph is not 12-regular")
    if not 0 <= vertex_index < 120:
        raise ValueError("vertex_index must lie in [0, 119]")

    neighbours = np.flatnonzero(cell_adj[vertex_index])
    if len(neighbours) != 12:
        raise AssertionError("chosen 600-cell vertex must have 12 neighbours")
    q0 = cell[vertex_index]
    c = phi / 2.0
    tangent = (cell[neighbours] - c * q0[None, :]) / math.sqrt(1.0 - c * c)
    link_gram = tangent @ tangent.T
    link_adj = np.isclose(link_gram, 1.0 / math.sqrt(5.0),
                          atol=3e-12, rtol=0.0)
    np.fill_diagonal(link_adj, False)

    jitterbug_ico = standard_icosahedron_unit_vertices()
    jitterbug_gram = jitterbug_ico @ jitterbug_ico.T
    jitterbug_adj = np.isclose(jitterbug_gram, 1.0 / math.sqrt(5.0),
                               atol=3e-12, rtol=0.0)
    np.fill_diagonal(jitterbug_adj, False)

    correspondence = _graph_isomorphism(link_adj, jitterbug_adj)
    matched_gram = jitterbug_gram[np.ix_(correspondence, correspondence)]
    gram_residual = float(np.max(np.abs(link_gram - matched_gram)))
    if gram_residual > 5e-12:
        raise AssertionError(f"matched Gram matrices differ: residual={gram_residual}")

    edge_dots = link_gram[link_adj]
    nonedge_mask = ~link_adj & ~np.eye(12, dtype=bool)
    edge_dot = float(np.mean(edge_dots))
    nonedge_values = sorted(float(x) for x in np.unique(
        np.round(link_gram[nonedge_mask], 12)
    ))
    if not np.allclose(edge_dots, 1.0 / math.sqrt(5.0), atol=3e-12, rtol=0.0):
        raise AssertionError("link edge dot products are not 1/sqrt(5)")
    if not np.allclose(np.diag(link_gram), 1.0, atol=3e-12, rtol=0.0):
        raise AssertionError("tangent link points are not unit vectors")

    return {
        "status": "NUMERIC_GRAM_CONGRUENCE_CERTIFICATE",
        "constructions": {
            "jitterbug_side": "independent standard regular icosahedron, unit circumradius",
            "600_cell_side": "12 neighbours of one 600-cell vertex projected to tangent S2",
        },
        "jitterbug_icosahedron_vertices": 12,
        "jitterbug_icosahedron_edges": int(jitterbug_adj.sum() // 2),
        "600_cell_link_vertices": 12,
        "600_cell_link_edges": int(link_adj.sum() // 2),
        "600_cell_source_vertex_index": int(vertex_index),
        "graph_isomorphism_source_to_jitterbug": correspondence,
        "all_tangent_vertices_unit": True,
        "edge_inner_product_exact_expression": "1/sqrt(5)",
        "nonedge_inner_products_numeric": nonedge_values,
        "matched_full_gram_max_abs_residual": gram_residual,
        "metric_congruence": bool(gram_residual <= 5e-12),
        "unit_sphere_edge_chord_exact_expression": "sqrt(2 - 2/sqrt(5))",
        "unit_sphere_edge_chord_numeric": math.sqrt(2.0 - 2.0 / math.sqrt(5.0)),
        "scale_rule": "a_Jitterbug = R_Jitterbug * sqrt(2 - 2/sqrt(5))",
        "scope_limit": (
            "This identifies the ideal regular icosahedral metrics up to an "
            "orthogonal transformation and scale. It does not certify the "
            "Jitterbug linkage's hinge transforms, phase trajectory, or a "
            "Minkowski/Frolov radial embedding."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(audit_metric_congruence(), indent=2, sort_keys=True))

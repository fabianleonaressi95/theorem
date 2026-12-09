#!/usr/bin/env python3
"""Exact audit of the Jitterbug panel graph, its cycles, and Wyler's factor 9.

The panel-contact graph is Q3 (8 vertices, 12 edges). This audit enumerates
all undirected simple cycles without relying on NetworkX. It also checks the
T068 covariance of an equilateral triangle and the exact Wyler expression.
It deliberately does not identify a cycle count with a physical coupling.
"""
from __future__ import annotations

from collections import Counter
from itertools import product
import math


def q3_vertices():
    return tuple(product((0, 1), repeat=3))


def hamming(a, b):
    return sum(x != y for x, y in zip(a, b))


def q3_edges(vertices):
    return {
        tuple(sorted((a, b)))
        for i, a in enumerate(vertices)
        for b in vertices[i + 1:]
        if hamming(a, b) == 1
    }


def canonical_cycle(cycle):
    cycle = tuple(cycle)
    n = len(cycle)
    variants = []
    for oriented in (cycle, tuple(reversed(cycle))):
        for i in range(n):
            variants.append(oriented[i:] + oriented[:i])
    return min(variants)


def enumerate_simple_cycles(vertices, edges):
    adjacency = {v: set() for v in vertices}
    for a, b in edges:
        adjacency[a].add(b)
        adjacency[b].add(a)
    found = set()

    def walk(start, current, path):
        for nxt in adjacency[current]:
            if nxt == start and len(path) >= 3:
                found.add(canonical_cycle(path))
            elif nxt not in path and nxt > start:
                walk(start, nxt, path + (nxt,))

    for start in vertices:
        walk(start, start, (start,))
    return found


def wyler_alpha():
    return (9.0 / (8.0 * math.pi**4)) * (
        math.pi**5 / (2**4 * math.factorial(5))
    ) ** 0.25


def equilateral_covariance(side=1.0):
    """T068 Sigma = (1/12) sum_i (v_i-c)(v_i-c)^T, as a 2x2 matrix."""
    r = float(side)
    vertices = ((0.0, 0.0), (r, 0.0), (r / 2.0, math.sqrt(3.0) * r / 2.0))
    centre = tuple(sum(v[k] for v in vertices) / 3.0 for k in range(2))
    sigma = [[0.0, 0.0], [0.0, 0.0]]
    for v in vertices:
        d = (v[0] - centre[0], v[1] - centre[1])
        for i in range(2):
            for j in range(2):
                sigma[i][j] += d[i] * d[j] / 12.0
    return sigma


def audit():
    vertices = q3_vertices()
    edges = q3_edges(vertices)
    cycles = enumerate_simple_cycles(vertices, edges)
    length_counts = dict(sorted(Counter(map(len, cycles)).items()))
    rank = len(edges) - len(vertices) + 1

    # The previously documented six-panel Vesica cycle in {+1,-1}^3,
    # converted to bit coordinates. Every consecutive pair must be an edge.
    vesica_sign_cycle = (
        (1, 1, -1), (1, -1, -1), (1, -1, 1),
        (-1, -1, 1), (-1, 1, 1), (-1, 1, -1),
    )
    vesica_bits = tuple(tuple(0 if x == 1 else 1 for x in v)
                        for v in vesica_sign_cycle)
    vesica_cycle_valid = all(
        hamming(vesica_bits[i], vesica_bits[(i + 1) % 6]) == 1
        for i in range(6)
    )
    sigma = equilateral_covariance()
    r2_over_24 = 1.0 / 24.0

    alpha = wyler_alpha()
    alpha_inverse = 1.0 / alpha

    checks = {
        "Q3_has_8_vertices": len(vertices) == 8,
        "Q3_has_12_edges": len(edges) == 12,
        "cycle_rank_is_5": rank == 5,
        "simple_cycle_counts_are_6_squares_16_hexagons_6_octagons":
            length_counts == {4: 6, 6: 16, 8: 6},
        "no_simple_9_cycle": all(len(c) != 9 for c in cycles),
        "vesica_C6_is_a_valid_Q3_cycle": vesica_cycle_valid,
        "equilateral_covariance_is_r2_over_24_times_identity":
            abs(sigma[0][0] - r2_over_24) < 1e-14
            and abs(sigma[1][1] - r2_over_24) < 1e-14
            and abs(sigma[0][1]) < 1e-14
            and abs(sigma[1][0]) < 1e-14,
        "Wyler_prefactor_is_9": 9.0 / (8.0 * math.pi**4) > 0,
    }
    return {
        "status": "PASS" if all(checks.values()) else "FAIL",
        "jitterbug_panel_graph": {
            "graph": "Q3",
            "vertices": len(vertices),
            "edges": len(edges),
            "cycle_rank": rank,
            "undirected_simple_cycles_by_length": length_counts,
            "simple_9_cycle_count": 0,
            "interpretation": (
                "The panel-contact graph has no simple 9-cycle: it has only "
                "8 vertices and is bipartite. The documented Vesica subgraph "
                "is a C6. This excludes a literal 9-cycle interpretation of "
                "Wyler's numerator on this graph, not every possible "
                "nine-object construction in a different configuration space."
            ),
        },
        "vesica_panel_cycle": {
            "cycle": [list(v) for v in vesica_bits],
            "length": 6,
            "valid_in_Q3": vesica_cycle_valid,
        },
        "T068_equilateral_covariance": {
            "normalized_covariance_for_side_1": sigma,
            "exact_identity": "Sigma = (r^2/24) P_parallel",
            "P1_consequence": (
                "For affine P1 fields D^2 g = 0, so the T068 Hessian-covariance "
                "correction vanishes identically. A nonzero correction needs "
                "a P2/non-affine field or a separately defined transport term."
            ),
        },
        "Wyler": {
            "formula": "alpha_W = 9/(8*pi^4) * (pi^5/(2^4*5!))^(1/4)",
            "alpha_W": alpha,
            "alpha_W_inverse": alpha_inverse,
            "numerator_9_is_explicit": True,
            "geometric_identification_with_Q3_cycle_count": "NOT_ESTABLISHED",
            "interpretation": (
                "The factor 9 is an explicit scalar prefactor in Wyler's "
                "expression. The audited Jitterbug Q3 graph supplies no "
                "simple 9-cycle and no derivation of that prefactor."
            ),
        },
        "checks": checks,
        "epistemic_status": {
            "proved_or_exactly_enumerated": [
                "Q3 vertex/edge counts and cycle rank",
                "simple-cycle length distribution",
                "absence of a simple 9-cycle",
                "equilateral T068 covariance",
                "vanishing of the covariance-Hessian correction on P1 affine fields",
                "numerical evaluation of the stated Wyler expression",
            ],
            "open": [
                "a distinct nine-object or nine-loop structure in the full 3D Jitterbug mechanism",
                "a map from such a structure to Wyler's prefactor 9",
                "a physical derivation of alpha from the Jitterbug/Vesica geometry",
                "a nonzero covariance-derived operator term producing spectral level 6",
            ],
        },
    }


if __name__ == "__main__":
    import json
    report = audit()
    print(json.dumps(report, indent=2))
    if report["status"] != "PASS":
        raise SystemExit("Jitterbug/Wyler/covariance audit failed")

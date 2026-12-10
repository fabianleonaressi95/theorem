#!/usr/bin/env python3
"""Exact finite witness that 64 vertices do not determine Q6 adjacency.

Compares:
  (A) the six-cube graph on {0,1}^6, Hamming-distance-one adjacency;
  (B) a bipartite 6-regular circulant graph on Z/64, with differences
      +/-1, +/-3, +/-5 modulo 64.

Both graphs have 64 vertices, 192 edges, degree six at every vertex, and
are bipartite. Their numbers of unoriented simple 4-cycles differ (240 vs
640), so they are not isomorphic. This is a target-independent
counterexample to identifying a graph from cardinality and these coarse
regularity data alone. It says nothing about which graph, if any, models
Mathieu's physical aggregates.
"""
from __future__ import annotations

from itertools import combinations
import json


N = 64
CIRCULANT_STEPS = (-5, -3, -1, 1, 3, 5)


def q6_graph() -> dict[int, set[int]]:
    graph = {v: set() for v in range(N)}
    for v in range(N):
        for bit in range(6):
            graph[v].add(v ^ (1 << bit))
    return graph


def bipartite_circulant_graph() -> dict[int, set[int]]:
    graph = {v: set() for v in range(N)}
    for v in range(N):
        for step in CIRCULANT_STEPS:
            graph[v].add((v + step) % N)
    return graph


def edge_count(graph: dict[int, set[int]]) -> int:
    assert all(v in graph[u] for u in graph for v in graph[u])
    return sum(map(len, graph.values())) // 2


def is_bipartite(graph: dict[int, set[int]]) -> bool:
    color: dict[int, int] = {}
    for root in graph:
        if root in color:
            continue
        color[root] = 0
        stack = [root]
        while stack:
            u = stack.pop()
            for v in graph[u]:
                if v not in color:
                    color[v] = 1 - color[u]
                    stack.append(v)
                elif color[v] == color[u]:
                    return False
    return True


def four_cycle_count(graph: dict[int, set[int]]) -> int:
    """Count unoriented simple 4-cycles exactly.

    Each 4-cycle has two pairs of opposite vertices. For each unordered
    opposite pair {u,v}, choose two common neighbours; divide by two to
    correct for the two opposite pairs of each cycle.
    """
    total = 0
    vertices = sorted(graph)
    for u, v in combinations(vertices, 2):
        common = graph[u] & graph[v]
        total += len(common) * (len(common) - 1) // 2
    assert total % 2 == 0
    return total // 2


def summarize(graph: dict[int, set[int]]) -> dict:
    return {
        "vertices": len(graph),
        "edges": edge_count(graph),
        "degree_set": sorted({len(neighbours) for neighbours in graph.values()}),
        "bipartite": is_bipartite(graph),
        "unoriented_simple_4_cycles": four_cycle_count(graph),
    }


def certify() -> dict:
    cube = summarize(q6_graph())
    alternative = summarize(bipartite_circulant_graph())
    shared_coarse_data = all(
        cube[key] == alternative[key]
        for key in ("vertices", "edges", "degree_set", "bipartite")
    )
    distinct_four_cycle_invariant = (
        cube["unoriented_simple_4_cycles"]
        != alternative["unoriented_simple_4_cycles"]
    )
    return {
        "status": "EXACT_CERTIFICATE",
        "scope": "finite graph counterexample; no claim about source physical aggregates",
        "q6": cube,
        "bipartite_6_regular_circulant_on_Z64": alternative,
        "same_vertices_edges_degree_and_bipartiteness": shared_coarse_data,
        "different_four_cycle_count": distinct_four_cycle_invariant,
        "non_isomorphic": shared_coarse_data and distinct_four_cycle_invariant,
        "interpretation": (
            "Even 64 vertices, 192 edges, 6-regularity and bipartiteness "
            "do not identify Q6. Source-derived incidence data are required."
        ),
    }


if __name__ == "__main__":
    report = certify()
    print(json.dumps(report, indent=2, sort_keys=True))
    raise SystemExit(0 if report["non_isomorphic"] else 1)

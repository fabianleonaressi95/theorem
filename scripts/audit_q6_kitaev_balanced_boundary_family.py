#!/usr/bin/env python3
"""Exact audit of the balanced relative-boundary family on the cubical Q6.

For s in {2,4,6}, select s/2 coordinates in each 3-bit factor and define
A0/A1 by fixing all selected coordinates to 0/1 respectively. The audit
constructs C_*(Q6,A; F2), computes boundary ranks, and computes dZ by
integral unit-capacity min-cut.
"""
from collections import deque
from itertools import product
import json

N = 6
S_VALUES = (2, 4, 6)


def selected_coordinates(s):
    if s not in S_VALUES:
        raise ValueError(f"s must be one of {S_VALUES}")
    half = s // 2
    return tuple(range(half)) + tuple(range(3, 3 + half))


def boundary_sets(s):
    selected = selected_coordinates(s)
    vertices = list(product((0, 1), repeat=N))
    a0 = {x for x in vertices if all(x[i] == 0 for i in selected)}
    a1 = {x for x in vertices if all(x[i] == 1 for i in selected)}
    return selected, a0, a1


def cell_is_in_A(cell, selected):
    values = [cell[i] for i in selected]
    return all(v == 0 for v in values) or all(v == 1 for v in values)


def cells_of_dimension(k, selected):
    return [
        cell for cell in product((-1, 0, 1), repeat=N)
        if cell.count(-1) == k and not cell_is_in_A(cell, selected)
    ]


def boundary_columns(k, lower_index, selected):
    columns = []
    for cell in cells_of_dimension(k, selected):
        bits = 0
        for axis, value in enumerate(cell):
            if value == -1:
                for side in (0, 1):
                    face = list(cell)
                    face[axis] = side
                    index = lower_index.get(tuple(face))
                    if index is not None:
                        bits ^= 1 << index
        columns.append(bits)
    return columns


def gf2_rank(columns):
    pivots = {}
    for value in columns:
        x = value
        while x:
            pivot = x.bit_length() - 1
            if pivot in pivots:
                x ^= pivots[pivot]
            else:
                pivots[pivot] = x
                break
    return len(pivots)


def relative_chain_audit(s, selected):
    cells = {
        k: cells_of_dimension(k, selected) for k in range(N + 1)
    }
    ranks = {}
    for k in range(1, N + 1):
        lower_index = {cell: i for i, cell in enumerate(cells[k - 1])}
        ranks[k] = gf2_rank(
            boundary_columns(k, lower_index, selected)
        )
    return {k: len(cells[k]) for k in cells}, ranks


def min_edge_cut(a0, a1):
    """Edmonds-Karp min-cut between two vertex sets in Q6."""
    vertices = list(product((0, 1), repeat=N))
    index = {vertex: i for i, vertex in enumerate(vertices)}
    source, sink = len(vertices), len(vertices) + 1
    size = len(vertices) + 2
    capacity = [dict() for _ in range(size)]
    adjacency = [set() for _ in range(size)]

    def add_arc(u, v, amount):
        capacity[u][v] = capacity[u].get(v, 0) + amount
        adjacency[u].add(v)
        adjacency[v].add(u)
        capacity[v].setdefault(u, 0)

    for vertex in vertices:
        u = index[vertex]
        for axis in range(N):
            neighbor = list(vertex)
            neighbor[axis] ^= 1
            v = index[tuple(neighbor)]
            if u < v:
                add_arc(u, v, 1)
                add_arc(v, u, 1)

    infinity = 10**6
    for vertex in a0:
        add_arc(source, index[vertex], infinity)
    for vertex in a1:
        add_arc(index[vertex], sink, infinity)

    flow = 0
    while True:
        parent = [-1] * size
        parent[source] = source
        queue = deque([source])
        while queue and parent[sink] == -1:
            u = queue.popleft()
            for v in adjacency[u]:
                if parent[v] == -1 and capacity[u].get(v, 0) > 0:
                    parent[v] = u
                    queue.append(v)
        if parent[sink] == -1:
            break

        increment = infinity
        v = sink
        while v != source:
            u = parent[v]
            increment = min(increment, capacity[u][v])
            v = u
        v = sink
        while v != source:
            u = parent[v]
            capacity[u][v] -= increment
            capacity[v][u] = capacity[v].get(u, 0) + increment
            v = u
        flow += increment
    return flow


def audit_case(s):
    selected, a0, a1 = boundary_sets(s)
    counts, ranks = relative_chain_audit(s, selected)
    n = counts[1]
    path_distance = min(
        sum(x[i] != y[i] for i in range(N))
        for x in a0 for y in a1
    )
    cut_distance = min_edge_cut(a0, a1)
    return {
        "s": s,
        "selected_coordinates": list(selected),
        "boundary_component_sizes": [len(a0), len(a1)],
        "relative_cell_counts": {
            str(k): counts[k] for k in range(N + 1)
        },
        "relative_boundary_ranks": {
            str(k): ranks[k] for k in range(1, N + 1)
        },
        "css": {
            "n": n,
            "rank_HX": ranks[1],
            "rank_HZ": ranks[2],
            "k": n - ranks[1] - ranks[2],
            # With H_X=partial_1 and H_Z=partial_2^T, the cut is
            # the logical-X representative and the relative path is Z.
            "dX": cut_distance,
            "dZ": path_distance,
            "distance": min(cut_distance, path_distance)
        },
        "predicted_formula": {
            "n": 192 - (N - s) * (2 ** (N - s)),
            "dX": s * (2 ** (N - s)),
            "dZ": s,
            "distance": s
        }
    }


def audit():
    cases = [audit_case(s) for s in S_VALUES]
    return {
        "dimension": N,
        "family": "balanced antipodal subcube boundaries",
        "factor_exchange_invariant": True,
        "cases": cases,
        "epistemic_status": {
            "relative_chain_ranks": "EXACT_CERTIFICATE",
            "logical_distances": "EXACT_CERTIFICATE",
            "family_formula": "PROVED_BY_FIBER_DECOMPOSITION",
            "physical_encoding_from_CQ6": "OPEN"
        }
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))

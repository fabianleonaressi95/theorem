#!/usr/bin/env python3
"""Exact finite audit for a balanced relative-boundary CSS code on Q6.

Uses only the Python standard library. The audit constructs the relative
cubical chain complex C_*(Q6,A; F2), computes boundary ranks over F2,
and computes the logical Z distance as an integral edge min-cut.
"""
from collections import deque
from itertools import product
import json

N = 6
S = (0, 1, 3, 4)  # two coordinates in each 3-bit factor
FREE = tuple(i for i in range(N) if i not in S)
A0 = {x for x in product((0, 1), repeat=N) if all(x[i] == 0 for i in S)}
A1 = {x for x in product((0, 1), repeat=N) if all(x[i] == 1 for i in S)}
A = A0 | A1


def cells_of_dimension(k):
    cells = []
    for c in product((-1, 0, 1), repeat=N):
        if c.count(-1) == k and not cell_is_in_A(c):
            cells.append(c)
    return cells


def cell_is_in_A(c):
    # A cell is contained in A iff all four selected coordinates are fixed
    # and are simultaneously all zero or all one.
    vals = [c[i] for i in S]
    return all(v == 0 for v in vals) or all(v == 1 for v in vals)


def boundary_columns(k, lower_index):
    columns = []
    for c in cells_of_dimension(k):
        bits = 0
        for i, v in enumerate(c):
            if v == -1:
                for side in (0, 1):
                    face = list(c)
                    face[i] = side
                    face = tuple(face)
                    j = lower_index.get(face)
                    if j is not None:
                        bits ^= 1 << j
        columns.append(bits)
    return columns


def gf2_rank(columns):
    pivots = {}
    for value in columns:
        x = value
        while x:
            p = x.bit_length() - 1
            if p in pivots:
                x ^= pivots[p]
            else:
                pivots[p] = x
                break
    return len(pivots)


def relative_chain_audit():
    cells = {k: cells_of_dimension(k) for k in range(N + 1)}
    ranks = {}
    for k in range(1, N + 1):
        lower = {c: i for i, c in enumerate(cells[k - 1])}
        ranks[k] = gf2_rank(boundary_columns(k, lower))
    return {k: len(cells[k]) for k in cells}, ranks


def min_edge_cut():
    # Edmonds-Karp on the bidirected Q6 graph with unit edge capacities.
    # Super-source connects to A0; A1 connects to super-sink.
    vertices = list(product((0, 1), repeat=N))
    index = {v: i for i, v in enumerate(vertices)}
    source, sink = len(vertices), len(vertices) + 1
    size = len(vertices) + 2
    cap = [dict() for _ in range(size)]
    adj = [set() for _ in range(size)]

    def add_arc(u, v, capacity):
        cap[u][v] = cap[u].get(v, 0) + capacity
        adj[u].add(v)
        adj[v].add(u)
        cap[v].setdefault(u, 0)

    for x in vertices:
        u = index[x]
        for i in range(N):
            y = list(x)
            y[i] ^= 1
            y = tuple(y)
            v = index[y]
            if u < v:
                add_arc(u, v, 1)
                add_arc(v, u, 1)
    inf = 10**6
    for x in A0:
        add_arc(source, index[x], inf)
    for x in A1:
        add_arc(index[x], sink, inf)

    flow = 0
    while True:
        parent = [-1] * size
        parent[source] = source
        queue = deque([source])
        while queue and parent[sink] == -1:
            u = queue.popleft()
            for v in adj[u]:
                if parent[v] == -1 and cap[u].get(v, 0) > 0:
                    parent[v] = u
                    queue.append(v)
        if parent[sink] == -1:
            break
        aug = inf
        v = sink
        while v != source:
            u = parent[v]
            aug = min(aug, cap[u][v])
            v = u
        v = sink
        while v != source:
            u = parent[v]
            cap[u][v] -= aug
            cap[v][u] = cap[v].get(u, 0) + aug
            v = u
        flow += aug
    return flow


def shortest_relative_path():
    # Graph distance between the two boundary components.
    return min(sum(x[i] != y[i] for i in range(N)) for x in A0 for y in A1)


def audit():
    cell_counts, boundary_ranks = relative_chain_audit()
    n = cell_counts[1]
    rank_d1 = boundary_ranks[1]
    rank_d2 = boundary_ranks[2]
    k_logical = n - rank_d1 - rank_d2
    # With H_X=partial_1 and H_Z=partial_2^T, cuts are logical X
    # representatives and relative paths are logical Z representatives.
    dx = min_edge_cut()
    dz = shortest_relative_path()
    return {
        "dimension": N,
        "selected_coordinates": list(S),
        "free_coordinates": list(FREE),
        "boundary_components": {"A0_vertices": len(A0), "A1_vertices": len(A1)},
        "relative_cell_counts": {str(k): cell_counts[k] for k in range(N + 1)},
        "relative_boundary_ranks": {str(k): boundary_ranks[k] for k in range(1, N + 1)},
        "css": {
            "n": n, "rank_HX": rank_d1, "rank_HZ": rank_d2,
            "k": k_logical, "dX": dx, "dZ": dz, "distance": min(dx, dz)
        }
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))

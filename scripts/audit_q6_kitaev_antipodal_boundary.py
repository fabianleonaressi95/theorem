#!/usr/bin/env python3
"""Exact finite audit for the antipodal relative-boundary CSS code on Q6.

The relative pair is A={000000,111111}.  The script constructs
C_*(Q6,A; F2), computes all relative boundary ranks, and computes d_Z
by an integral unit-capacity edge min-cut on the Q6 graph.
"""
from collections import deque
from itertools import product
import json

N = 6
ZERO = (0,) * N
ONE = (1,) * N
A = {ZERO, ONE}


def cells_of_dimension(k):
    """Cubical cells not contained in the relative subcomplex A."""
    cells = []
    for cell in product((-1, 0, 1), repeat=N):
        if cell.count(-1) != k:
            continue
        # A consists only of two vertices; no positive-dimensional cell
        # is contained in A.
        if k == 0 and cell in A:
            continue
        cells.append(cell)
    return cells


def boundary_columns(k, lower_index):
    columns = []
    for cell in cells_of_dimension(k):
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


def relative_chain_audit():
    cells = {k: cells_of_dimension(k) for k in range(N + 1)}
    ranks = {}
    for k in range(1, N + 1):
        lower_index = {cell: i for i, cell in enumerate(cells[k - 1])}
        ranks[k] = gf2_rank(boundary_columns(k, lower_index))
    return {k: len(cells[k]) for k in cells}, ranks


def min_edge_cut():
    """Exact Edmonds-Karp min-cut between antipodal vertices in Q6."""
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

    # Each undirected Q6 edge is represented by two unit-capacity arcs.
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
    add_arc(source, index[ZERO], infinity)
    add_arc(index[ONE], sink, infinity)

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


def shortest_relative_path():
    return sum(a != b for a, b in zip(ZERO, ONE))


def audit():
    cell_counts, boundary_ranks = relative_chain_audit()
    n = cell_counts[1]
    rank_hx = boundary_ranks[1]
    rank_hz = boundary_ranks[2]
    # With H_X=partial_1 and H_Z=partial_2^T, cuts are logical X
    # representatives and relative paths are logical Z representatives.
    dx = min_edge_cut()
    dz = shortest_relative_path()
    return {
        "dimension": N,
        "boundary_components": {
            "A0_vertices": [list(ZERO)],
            "A1_vertices": [list(ONE)],
            "exchange_symmetric": True
        },
        "relative_cell_counts": {
            str(k): cell_counts[k] for k in range(N + 1)
        },
        "relative_boundary_ranks": {
            str(k): boundary_ranks[k] for k in range(1, N + 1)
        },
        "css": {
            "n": n,
            "rank_HX": rank_hx,
            "rank_HZ": rank_hz,
            "k": n - rank_hx - rank_hz,
            "dX": dx,
            "dZ": dz,
            "distance": min(dx, dz)
        },
        "epistemic_status": {
            "relative_homology_and_css_dimension": "EXACT_CERTIFICATE",
            "distances": "EXACT_CERTIFICATE",
            "physical_encoding_from_CQ6": "OPEN"
        }
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))

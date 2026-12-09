#!/usr/bin/env python3
"""Exact combinatorial and PL input audit for the Q6 regular-neighborhood double.

This verifies the graph counts, connectedness, valence, cycle rank, and the
straight-line twisted-cubic embedding certificate. It does NOT generate the
regular-neighborhood tetrahedralization or certify the doubled manifold links.
"""
from collections import deque
from itertools import combinations
from math import prod

N = 6
VERTICES = range(1 << N)
EDGES = sorted({
    tuple(sorted((v, v ^ (1 << bit))))
    for v in VERTICES for bit in range(N)
    if not (v >> bit) & 1
})


def vandermonde(values):
    return prod(values[j] - values[i]
                for i in range(len(values))
                for j in range(i + 1, len(values)))


def main():
    assert len(VERTICES) == 64
    assert len(EDGES) == 192

    adjacency = {v: [] for v in VERTICES}
    for a, b in EDGES:
        adjacency[a].append(b)
        adjacency[b].append(a)
    assert all(len(adjacency[v]) == 6 for v in VERTICES)

    seen = {0}
    queue = deque([0])
    while queue:
        v = queue.popleft()
        for w in adjacency[v]:
            if w not in seen:
                seen.add(w)
                queue.append(w)
    assert len(seen) == 64

    beta1 = len(EDGES) - len(VERTICES) + 1
    assert beta1 == 129

    incident_pairs = 0
    disjoint_pairs = 0
    for (a, b), (c, d) in combinations(EDGES, 2):
        shared = set((a, b)) & set((c, d))
        if shared:
            assert len(shared) == 1
            vals = sorted(set((a, b, c, d)))
            assert len(vals) == 3
            # Three distinct points on (t,t^2,t^3) are non-collinear.
            assert vandermonde(vals) != 0
            incident_pairs += 1
        else:
            vals = sorted((a, b, c, d))
            assert len(set(vals)) == 4
            # Four distinct twisted-cubic points are non-coplanar.
            assert vandermonde(vals) != 0
            disjoint_pairs += 1

    assert incident_pairs == 64 * (6 * 5 // 2) == 960
    assert disjoint_pairs == 17376
    assert incident_pairs + disjoint_pairs == 18336

    print("Q6 REGULAR-NEIGHBORHOOD INPUT AUDIT")
    print("vertices=64; edges=192; all vertex valences=6: PASS")
    print("connectedness: PASS")
    print("cycle rank beta_1=E-V+1=129: PASS")
    print("embedding p_t=(t,t^2,t^3) in Q^3: PASS")
    print("incident edge pairs checked by 3-point Vandermonde: 960 PASS")
    print("disjoint edge pairs checked by 4-point Vandermonde: 17376 PASS")
    print("regular neighborhood is a genus-129 handlebody: PL theorem + beta_1")
    print("double is #^129(S^1 x S^2): PL handlebody-double theorem")
    print("SCOPE: no tetrahedralization of the handlebody/double is generated here.")
    print("SCOPE: manifold vertex/edge links remain an implementation gate.")


if __name__ == "__main__":
    main()

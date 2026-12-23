#!/usr/bin/env python3
"""Exact low-memory audit: Ramanujan source metadata + Q6/Kristall boundaries.

The historical statements are documented in the accompanying research note.
The executable certificate checks the finite combinatorics only; it does not
numerically approximate zeta zeros or claim a zeta/Q6 spectral correspondence.
"""
import json
from collections import Counter, deque
from math import comb


def q6_walsh_audit():
    n = 6
    rows = []
    for weight in range(n + 1):
        eigenvalue = n - 2 * weight
        multiplicity = comb(n, weight)
        rows.append({"weight": weight, "eigenvalue": eigenvalue,
                     "multiplicity": multiplicity})
    assert sum(row["multiplicity"] for row in rows) == 2 ** n
    assert all(rows[k]["eigenvalue"] == -rows[n-k]["eigenvalue"]
               and rows[k]["multiplicity"] == rows[n-k]["multiplicity"]
               for k in range(n + 1))

    # Verify A chi_S = (n - 2|S|) chi_S for every x and every subset S.
    checks = 0
    for x in range(1 << n):
        for subset in range(1 << n):
            chi = -1 if (x & subset).bit_count() % 2 else 1
            lhs = 0
            for bit in range(n):
                y = x ^ (1 << bit)
                chi_y = -1 if (y & subset).bit_count() % 2 else 1
                lhs += chi_y
            rhs = (n - 2 * subset.bit_count()) * chi
            assert lhs == rhs
            checks += 1

    # Bipartition sign J(x)=(-1)^popcount(x): JAJ=-A.
    conjugation_checks = 0
    for x in range(1 << n):
        jx = -1 if x.bit_count() % 2 else 1
        for bit in range(n):
            y = x ^ (1 << bit)
            jy = -1 if y.bit_count() % 2 else 1
            assert jx * jy == -1
            conjugation_checks += 1

    return {
        "vertices": 64,
        "edges": 192,
        "walsh_eigenvalue_multiplicities": rows,
        "pointwise_walsh_eigenvector_checks": checks,
        "bipartition_conjugation_edge_checks": conjugation_checks,
        "spectrum_symmetric_about_zero": True,
    }


def kristall_graph_audit():
    # 0..7: cube sign vectors; 8..13: +/- coordinate axes.
    axes = ((1, 0, 0), (-1, 0, 0), (0, 1, 0),
            (0, -1, 0), (0, 0, 1), (0, 0, -1))
    edges = set()
    for v in range(8):
        for bit in range(3):
            w = v ^ (1 << bit)
            if v < w:
                edges.add((v, w))
    for i in range(6):
        for j in range(i + 1, 6):
            if sum(axes[i][k] * axes[j][k] for k in range(3)) == 0:
                edges.add((8 + i, 8 + j))
    for v in range(8):
        signs = tuple(1 if (v >> k) & 1 else -1 for k in range(3))
        for axis in range(3):
            target = 8 + 2 * axis + (0 if signs[axis] == 1 else 1)
            edges.add(tuple(sorted((v, target))))
    degree = [0] * 14
    for u, v in edges:
        degree[u] += 1
        degree[v] += 1
    histogram = dict(sorted(Counter(degree).items()))
    adjacency = [[] for _ in range(14)]
    for u, v in edges:
        adjacency[u].append(v)
        adjacency[v].append(u)
    colors = [None] * 14
    bipartite = True
    for root in range(14):
        if colors[root] is not None:
            continue
        colors[root] = 0
        queue = deque([root])
        while queue:
            u = queue.popleft()
            for v in adjacency[u]:
                if colors[v] is None:
                    colors[v] = 1 - colors[u]
                    queue.append(v)
                elif colors[v] == colors[u]:
                    bipartite = False
    assert len(edges) == 48
    assert histogram == {6: 8, 8: 6}
    assert not bipartite
    return {
        "vertices": 14,
        "edges": len(edges),
        "degree_histogram": histogram,
        "bipartite": bipartite,
        "reason": "the full graph includes octahedron triangles",
    }


def audit():
    return {
        "status": "EXACT_FINITE_CERTIFICATE_WITH_SOURCE_AUDIT",
        "q6": q6_walsh_audit(),
        "kristall": kristall_graph_audit(),
        "boundary": (
            "Q6 has an exact bipartite spectral sign symmetry. The full "
            "14-site Kristall graph is not bipartite. Neither fact constructs "
            "an intertwiner to Ramanujan's xi/Xi transform or to zeta zeros."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))

#!/usr/bin/env python3
"""Exact H1 audit for Gray-prefix/suffix induced subcomplexes of Q6^(2).

The cubical 2-skeleton is triangulated square-by-square by the compatible
Freudenthal diagonal (lower corner to upper corner). The resulting simplicial
republic has 64 vertices, 432 edges and 480 triangles. All ranks are over Q,
computed exactly with SymPy DomainMatrix.
"""
from itertools import combinations
import json

from sympy import QQ
from sympy.polys.matrices import DomainMatrix


N = 6
VERTICES = tuple(range(1 << N))


def gray_order():
    return tuple(i ^ (i >> 1) for i in range(1 << N))


def cube_edges():
    return tuple(sorted(
        (v, v ^ (1 << bit))
        for v in VERTICES for bit in range(N)
        if not ((v >> bit) & 1)
    ))


def square_descriptors():
    out = []
    for i, j in combinations(range(N), 2):
        other = [k for k in range(N) if k not in (i, j)]
        for bits in range(1 << len(other)):
            base = sum(((bits >> q) & 1) << k
                       for q, k in enumerate(other))
            out.append((base, i, j))
    return tuple(out)


def freudenthal_republic():
    """Triangulate every square using its lower-to-upper diagonal."""
    edges = set(cube_edges())
    triangles = set()
    for base, i, j in square_descriptors():
        v00 = base
        v10 = base | (1 << i)
        v01 = base | (1 << j)
        v11 = base | (1 << i) | (1 << j)
        edges.add(tuple(sorted((v00, v11))))
        triangles.add(tuple(sorted((v00, v10, v11))))
        triangles.add(tuple(sorted((v00, v01, v11))))
    return tuple(sorted(edges)), tuple(sorted(triangles))


EDGES, TRIANGLES = freudenthal_republic()


def components(vertices, edges):
    vertices = set(vertices)
    adjacency = {v: set() for v in vertices}
    for a, b in edges:
        adjacency[a].add(b)
        adjacency[b].add(a)
    unseen = set(vertices)
    count = 0
    while unseen:
        count += 1
        stack = [unseen.pop()]
        while stack:
            v = stack.pop()
            for u in adjacency[v] & unseen:
                unseen.remove(u)
                stack.append(u)
    return count


def homology_report(vertices):
    V = tuple(sorted(set(vertices)))
    vset = set(V)
    E = tuple(e for e in EDGES if e[0] in vset and e[1] in vset)
    F = tuple(t for t in TRIANGLES if set(t) <= vset)
    emap = {e: i for i, e in enumerate(E)}

    # For each sorted triangle (a,b,c), boundary is [b,c]-[a,c]+[a,b].
    entries = {}
    for col, (a, b, c) in enumerate(F):
        entries[(emap[(b, c)], col)] = 1
        entries[(emap[(a, c)], col)] = -1
        entries[(emap[(a, b)], col)] = 1

    rank_d2 = int(DomainMatrix.from_dok(
        entries, (len(E), len(F)), QQ
    ).rank()) if F else 0
    component_count = components(V, E)
    rank_d1 = len(V) - component_count
    beta1 = len(E) - rank_d1 - rank_d2
    assert beta1 >= 0
    return {
        "vertices": len(V),
        "edges": len(E),
        "triangles": len(F),
        "components": component_count,
        "rank_d1": rank_d1,
        "rank_d2_over_Q": rank_d2,
        "beta1_over_Q": beta1,
    }


def build_report():
    assert len(VERTICES) == 64
    assert len(EDGES) == 432
    assert len(TRIANGLES) == 480
    order = gray_order()
    assert len(set(order)) == 64
    assert all((a ^ b).bit_count() == 1 for a, b in zip(order, order[1:]))

    rows = []
    for r in range(1, 64):
        prefix = homology_report(order[:r])
        suffix = homology_report(order[r:])
        assert prefix["components"] == suffix["components"] == 1
        assert prefix["beta1_over_Q"] == suffix["beta1_over_Q"] == 0
        rows.append({"r": r, "prefix": prefix, "suffix": suffix})

    return {
        "status": "PASS_EXACT_SIMPLICIAL_Q6_TABULA_PREFIX_SUFFIX_H1",
        "tabula": "Freudenthal-triangulated cubical 2-skeleton Q6^(2)",
        "f_vector": [64, 432, 480],
        "vertex_order": "binary-reflected Gray code",
        "prefixes_checked": len(rows),
        "suffixes_checked": len(rows),
        "total_induced_complexes_checked": 2 * len(rows),
        "all_connected": True,
        "all_first_betti_zero_over_Q": True,
        "rows": rows,
        "scope": (
            "Exact H1 vanishing for the simplicial induced subcomplexes on "
            "all Gray prefixes and suffixes. This verifies the core "
            "(k-2)-acyclicity screen for k=3; it is not itself a construction "
            "of the railway manifolds N_W U and their complements, nor a "
            "certificate of railway Conditions (1)-(4)."
        ),
    }


if __name__ == "__main__":
    report = build_report()
    print(json.dumps(report, indent=2))
    print("Q6^(2) simplicial Gray-prefix/suffix exact H1 audit: PASS")
    print("63 prefixes + 63 suffixes; all 126 induced complexes connected;")
    print("all 126 rational first Betti numbers are zero.")

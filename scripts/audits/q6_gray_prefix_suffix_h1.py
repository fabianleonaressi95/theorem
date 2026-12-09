#!/usr/bin/env python3
"""Exact H1 audit of Gray-prefix/suffix induced subcomplexes of Q6^(2).

This is a core-level necessary-condition screen, NOT a computation of the
ambient regular-neighbourhood pieces in the doubled 6-cube.
All ranks are over Q using SymPy exact arithmetic.
"""
from itertools import combinations
import json
import sympy as sp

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


def cube_squares():
    out = []
    for i, j in combinations(range(N), 2):
        other = [k for k in range(N) if k not in (i, j)]
        for bits in range(1 << len(other)):
            base = sum(((bits >> q) & 1) << k
                       for q, k in enumerate(other))
            out.append((base, i, j))
    return tuple(out)


EDGES = cube_edges()
SQUARES = cube_squares()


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


def induced_square_complex(vertices):
    V = tuple(sorted(set(vertices)))
    vset = set(V)
    E = tuple(e for e in EDGES if e[0] in vset and e[1] in vset)
    emap = {e: i for i, e in enumerate(E)}
    faces = []
    for base, i, j in SQUARES:
        v00 = base
        v10 = base | (1 << i)
        v01 = base | (1 << j)
        v11 = base | (1 << i) | (1 << j)
        if {v00, v10, v01, v11} <= vset:
            faces.append((v00, v10, v01, v11, i, j))

    D2 = sp.MutableSparseMatrix(len(E), len(faces), {})
    for col, (v00, v10, v01, v11, i, j) in enumerate(faces):
        # Boundary of the oriented (i,j)-square:
        # [v00,v10] + [v10,v11] - [v01,v11] - [v00,v01].
        for a, b, sign in (
            (v00, v10, 1), (v10, v11, 1),
            (v01, v11, -1), (v00, v01, -1),
        ):
            edge = tuple(sorted((a, b)))
            D2[emap[edge], col] = sign if a < b else -sign
    return V, E, tuple(faces), D2


def homology_report(vertices):
    V, E, F, D2 = induced_square_complex(vertices)
    c = components(V, E)
    rank_d1 = len(V) - c
    rank_d2 = int(D2.rank()) if F else 0
    beta1 = len(E) - rank_d1 - rank_d2
    assert beta1 >= 0
    return {
        "vertices": len(V), "edges": len(E), "squares": len(F),
        "components": c, "rank_d1": rank_d1,
        "rank_d2_over_Q": rank_d2, "beta1_over_Q": beta1,
    }


def build_report():
    order = gray_order()
    assert len(set(order)) == 64
    assert all((a ^ b).bit_count() == 1 for a, b in zip(order, order[1:]))
    rows = []
    for r in range(1, 64):
        left = homology_report(order[:r])
        right = homology_report(order[r:])
        assert left["components"] == right["components"] == 1
        assert left["beta1_over_Q"] == right["beta1_over_Q"] == 0
        rows.append({"r": r, "prefix": left, "suffix": right})
    return {
        "status": "PASS_EXACT_Q6_TABULA_PREFIX_SUFFIX_H1",
        "ambient_cube": "[-1,1]^6",
        "tabula": "cubical 2-skeleton Q6^(2)",
        "vertex_order": "binary-reflected Gray code",
        "prefixes_checked": len(rows), "suffixes_checked": len(rows),
        "total_induced_complexes_checked": 2 * len(rows),
        "all_connected": True, "all_first_betti_zero_over_Q": True,
        "rows": rows,
        "scope": (
            "Exact H1 vanishing for induced cubical 2-subcomplexes on all "
            "Gray prefixes and suffixes. This is only a core-level necessary "
            "condition screen; it does not identify these subcomplexes with "
            "railway neighbourhoods/complements in the PL double S6 and "
            "does not certify Conditions (1)-(4)."
        ),
    }


if __name__ == "__main__":
    report = build_report()
    print(json.dumps(report, indent=2))
    print("Q6^(2) Gray-prefix/suffix exact H1 audit: PASS")
    print("63 prefixes + 63 suffixes; all 126 induced complexes connected;")
    print("all 126 rational first Betti numbers are zero.")

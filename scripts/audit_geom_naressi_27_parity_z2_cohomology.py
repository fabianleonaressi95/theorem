#!/usr/bin/env python3
"""Exact F2 audit of parity-preserving Z2 transport on Q6.

Coordinate order: (x1,x2,x3,x4,x5,x0).  P_f=+1 iff
x4+x5+x0 == 1 mod 2.  Edges/faces of the induced subcomplex
change only spectator coordinates x1,x2,x3.
"""
from itertools import product, combinations
import json


def rank_f2(columns):
    pivots = {}
    for col in columns:
        x = col
        while x:
            p = x.bit_length() - 1
            if p in pivots:
                x ^= pivots[p]
            else:
                pivots[p] = x
                break
    return len(pivots)


def component_audit(active):
    # Eight spectator assignments, with active occupation held fixed.
    vertices = [s + active for s in product((0, 1), repeat=3)]
    index = {v: i for i, v in enumerate(vertices)}
    edges, edge_index = [], {}
    for v in vertices:
        for axis in range(3):
            if v[axis] == 0:
                w = list(v)
                w[axis] = 1
                w = tuple(w)
                edge_index[(v, axis)] = len(edges)
                edges.append((v, w, axis))

    squares = []
    for a, b in combinations(range(3), 2):
        remaining = next(k for k in range(3) if k not in (a, b))
        for bit in (0, 1):
            v = [0, 0, 0] + list(active)
            v[remaining] = bit
            v = tuple(v)
            va, vb = list(v), list(v)
            va[a], vb[b] = 1, 1
            va, vb = tuple(va), tuple(vb)
            vab = list(v)
            vab[a], vab[b] = 1, 1
            vab = tuple(vab)
            boundary = (
                edge_index[(v, a)],
                edge_index[(v, b)],
                edge_index[(vb, a)],
                edge_index[(va, b)],
            )
            squares.append(boundary)

    columns = []
    for boundary in squares:
        mask = 0
        for e in boundary:
            mask ^= 1 << e
        columns.append(mask)

    # The 1-skeleton is connected: beta_1(graph)=E-V+1.
    graph_cycle_rank = len(edges) - len(vertices) + 1
    d2_rank = rank_f2(columns)
    h1 = graph_cycle_rank - d2_rank
    assert (len(vertices), len(edges), len(squares)) == (8, 12, 6)
    assert graph_cycle_rank == d2_rank == 5
    assert h1 == 0
    return {
        "active_occupation": "".join(map(str, active)),
        "vertices": len(vertices),
        "edges": len(edges),
        "squares": len(squares),
        "graph_cycle_rank": graph_cycle_rank,
        "rank_boundary_d2": d2_rank,
        "dim_H1_F2": h1,
        "flat_Z2_edge_cocycles_mod_gauge": 1,
    }


def audit():
    # Odd active occupations are exactly 100, 010, 001.
    active_odd = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    components = [component_audit(a) for a in active_odd]
    total = {
        "vertices": sum(c["vertices"] for c in components),
        "edges": sum(c["edges"] for c in components),
        "squares": sum(c["squares"] for c in components),
        "graph_cycle_rank": sum(c["graph_cycle_rank"] for c in components),
        "rank_boundary_d2": sum(c["rank_boundary_d2"] for c in components),
    }
    assert total == {
        "vertices": 24, "edges": 36, "squares": 18,
        "graph_cycle_rank": 15, "rank_boundary_d2": 15,
    }
    assert total["graph_cycle_rank"] - total["rank_boundary_d2"] == 0

    # Logical SU(2)_23 doublet: x4=0 and active occupations 010,001.
    logical = [component_audit((0, 1, 0)),
               component_audit((0, 0, 1))]
    logical_total = {
        "vertices": sum(c["vertices"] for c in logical),
        "edges": sum(c["edges"] for c in logical),
        "squares": sum(c["squares"] for c in logical),
        "graph_cycle_rank": sum(c["graph_cycle_rank"] for c in logical),
        "rank_boundary_d2": sum(c["rank_boundary_d2"] for c in logical),
    }
    assert logical_total == {
        "vertices": 16, "edges": 24, "squares": 12,
        "graph_cycle_rank": 10, "rank_boundary_d2": 10,
    }
    assert logical_total["graph_cycle_rank"] - logical_total["rank_boundary_d2"] == 0

    return {
        "coordinate_order": ["x1", "x2", "x3", "x4", "x5", "x0"],
        "parity_condition": "P_f=+1 iff x4+x5+x0 == 1 (mod 2)",
        "parity_positive_subcomplex": total,
        "components": components,
        "logical_SU2_23_doublet": logical_total,
        "logical_components": logical,
        "conclusion": "H1(K_plus;F2)=0 and H1(K_logical;F2)=0",
        "status": "EXACT_CERTIFICATE_NO_NONTRIVIAL_FLAT_Z2_HOLONOMY",
        "scope_limit": (
            "This excludes nontrivial flat Z2 line characters on the unpunctured "
            "parity-preserving cubical subcomplex. It does not exclude punctured "
            "complexes, non-flat curvature, matrix-valued transport, or a physical "
            "director/Pin connection not represented by this scalar cochain."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))

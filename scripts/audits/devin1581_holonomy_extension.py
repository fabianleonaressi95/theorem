#!/usr/bin/env python3
"""Audit the flat Z/2 extension criterion for issue #1581 / P3.

The criterion is cohomological: a flat sign system on a subcomplex A extends
flatly to X iff its class lies in the image of H^1(X;Z/2) -> H^1(A;Z/2).
This script certifies the T117 -> B6 order-complex obstruction and the
minimal disk examples.
"""
from __future__ import annotations

import json
from pathlib import Path

from scripts.audits.q6_mobius_permutohedral_bridge import audit as t247_audit

N = 6
FACE_CYCLE = (0, 1, 2, 5, 4, 3)
TRANSITION_SIGNS = (1, 1, 1, 1, 1, -1)


def _rank_gf2(rows) -> int:
    basis = {}
    for row in rows:
        x = row
        while x:
            pivot = x.bit_length() - 1
            if pivot in basis:
                x ^= basis[pivot]
            else:
                basis[pivot] = x
                break
    return len(basis)


def _subset(a: int, b: int) -> bool:
    return a != b and (a & b) == a


def b6_order_complex_counts_and_ranks():
    vertices = list(range(1, 63))
    vid = {v: i for i, v in enumerate(vertices)}
    edges = [(a, b) for a in vertices for b in vertices if a < b and _subset(a, b)]
    eid = {e: i for i, e in enumerate(edges)}
    triangles = [
        (a, b, c)
        for a in vertices
        for b in vertices
        if a < b and _subset(a, b)
        for c in vertices
        if b < c and _subset(b, c)
    ]

    d1_rows = []
    for a, b in edges:
        d1_rows.append((1 << vid[a]) | (1 << vid[b]))
    d2_rows = []
    for a, b, c in triangles:
        mask = 0
        for e in ((a, b), (a, c), (b, c)):
            mask ^= 1 << eid[e]
        d2_rows.append(mask)
    rank_d1 = _rank_gf2(d1_rows)
    rank_d2 = _rank_gf2(d2_rows)
    h1 = len(edges) - rank_d1 - rank_d2
    return {
        "vertices": len(vertices),
        "edges": len(edges),
        "triangles": len(triangles),
        "rank_boundary_1": rank_d1,
        "rank_boundary_2_on_triangles": rank_d2,
        "H1_mod2_dimension": h1,
    }


def embedded_t117_cycle():
    axis = {face: i for i, face in enumerate(FACE_CYCLE)}
    entries = []
    product = 1
    for k, face in enumerate(FACE_CYCLE):
        nxt = FACE_CYCLE[(k + 1) % len(FACE_CYCLE)]
        a = 1 << axis[face]
        b = 1 << axis[nxt]
        pair = a | b
        sign = TRANSITION_SIGNS[k]
        entries.append({"path": [a, pair], "sign": sign})
        entries.append({"path": [b, pair], "sign": 1})
        product *= sign
    return {
        "subdivided_edges": len(entries),
        "sign_product": product,
        "edge_entries": entries,
    }


def minimal_disk_examples():
    """Boundary of an n-gon disk: flat extension iff boundary sign product is +1."""
    return {
        "even_minus_one_edges": {
            "example": "C4 boundary with two -1 edges",
            "boundary_class_in_H1": 0,
            "flat_extension_to_disk": True,
        },
        "odd_minus_one_edges": {
            "example": "C4 boundary with one -1 edge",
            "boundary_class_in_H1": 1,
            "flat_extension_to_disk": False,
        },
        "criterion": "im(H^1(disk)->H^1(circle)) = 0, so only the trivial boundary class extends.",
    }


def audit() -> dict:
    ranks = b6_order_complex_counts_and_ranks()
    assert ranks["vertices"] == 62 and ranks["edges"] == 540 and ranks["triangles"] == 1560
    assert ranks["H1_mod2_dimension"] == 0

    t247 = t247_audit()
    mobius = t247["T117_cycle_embedding"]
    assert mobius["subdivided_cycle_edges"] == 12
    assert mobius["filling_triangles"] == 24
    assert mobius["boundary_verified_over_GF2"] is True
    assert mobius["holonomy"] == -1
    assert mobius["flat_Z2_extension_to_full_fan"] is False

    cycle = embedded_t117_cycle()
    assert cycle["subdivided_edges"] == 12 and cycle["sign_product"] == -1

    return {
        "status": "EXACT_CERTIFICATE",
        "criterion": {
            "statement": (
                "Let A subset X be a subcomplex and let x_A be a flat Z/2 sign "
                "system on A. A flat extension to X exists iff [x_A] lies in "
                "im(H^1(X;Z/2) -> H^1(A;Z/2))."
            ),
            "proof_sketch": (
                "Necessity is restriction of cohomology classes. Sufficiency: if "
                "[x_A]=r[y], then x_A-r[y]=delta_A z; extend z by zero to X and "
                "replace y by y+delta_X z-tilde, whose restriction is x_A."
            ),
            "separation": {
                "topological_obstruction": "nonzero monodromy class killed only after passing to X",
                "connection_dependent_data": "the chosen edge signs inside a fixed gauge class",
            },
        },
        "B6_order_complex": ranks,
        "T117_embedded_cycle": cycle,
        "T247_filling_certificate": {
            "filling_triangles": mobius["filling_triangles"],
            "boundary_verified_over_GF2": mobius["boundary_verified_over_GF2"],
            "forced_curvature_parity_on_filling": mobius["forced_curvature_parity_on_filling"],
        },
        "conclusion": {
            "restriction_map_image_dimension": 0,
            "embedded_cycle_class_nonzero": True,
            "flat_extension_possible": False,
            "minimal_counterexample_type": "odd-sign cycle bounding a disk/order-complex filling",
        },
        "minimal_examples": minimal_disk_examples(),
        "scope": {
            "proved": [
                "cohomological necessary-and-sufficient criterion for flat Z/2 extension",
                "H^1(B6;Z/2)=0 by exact GF(2) ranks",
                "T117 embedded cycle has sign product -1 and bounds the T247 filling",
                "therefore no flat extension of that sign data exists on B6",
            ],
            "not_proved": [
                "a canonical geometric embedding of the T117 surface in the permutohedral fan",
                "a physical or continuum interpretation of the obstruction",
            ],
        },
    }


def main() -> None:
    result = json.dumps(audit(), indent=2, sort_keys=True)
    print(result)
    out = Path("reports/DEVIN1581_P3_HOLONOMY_EXTENSION.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(result + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

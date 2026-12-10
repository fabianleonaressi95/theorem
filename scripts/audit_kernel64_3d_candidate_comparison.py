#!/usr/bin/env python3
"""Exact F2 comparison: Q6 versus explicitly defined 4x4x4 site models.

The periodic 4x4x4 nearest-neighbour graph is C4 □ C4 □ C4. Pairing
the six Q6 bits into three 2-bit Gray cycles gives an explicit graph
isomorphism of 1-skeleta. This does NOT identify the natural cubical
cell complexes: the 3-torus cellulation has 48 square 2-cells and 64
3-cells, whereas the six-cube has 240 square 2-faces and 160 3-cubes.

The open 4x4x4 grid is a separate boundary-condition control: it has
64 vertices but only 144 edges and is not 6-regular.

These are declared mathematical candidates/null models, not claims about
Mathieu's physical aggregates.
"""
from __future__ import annotations

from itertools import product
import json

N = 4
GRAY_PAIR_TO_COORD = {(0, 0): 0, (0, 1): 1, (1, 1): 2, (1, 0): 3}
COORD_TO_GRAY_PAIR = {v: k for k, v in GRAY_PAIR_TO_COORD.items()}


def q6_vertices() -> list[tuple[int, ...]]:
    return list(product((0, 1), repeat=6))


def q6_edges() -> set[frozenset[tuple[int, ...]]]:
    edges = set()
    for bits in q6_vertices():
        for i in range(6):
            other = list(bits)
            other[i] ^= 1
            edges.add(frozenset((bits, tuple(other))))
    return edges


def bits_to_torus(bits: tuple[int, ...]) -> tuple[int, int, int]:
    return tuple(
        GRAY_PAIR_TO_COORD[(bits[2 * i], bits[2 * i + 1])]
        for i in range(3)
    )


def torus_to_bits(coords: tuple[int, int, int]) -> tuple[int, ...]:
    return tuple(bit for c in coords for bit in COORD_TO_GRAY_PAIR[c])


def torus_vertices() -> list[tuple[int, int, int]]:
    return list(product(range(N), repeat=3))


def torus_edges(periodic: bool = True) -> set[frozenset[tuple[int, int, int]]]:
    vertices = torus_vertices()
    vertex_set = set(vertices)
    edges = set()
    for v in vertices:
        for axis in range(3):
            w = list(v)
            w[axis] += 1
            if periodic:
                w[axis] %= N
            else:
                if w[axis] >= N:
                    continue
            w = tuple(w)
            if w in vertex_set:
                edges.add(frozenset((v, w)))
    return edges


def degree_sequence(vertices, edges) -> list[int]:
    degree = {v: 0 for v in vertices}
    for edge in edges:
        a, b = tuple(edge)
        degree[a] += 1
        degree[b] += 1
    return sorted(degree.values())


def q6_square_faces() -> int:
    # Choose two varying coordinates and fix the other four bits.
    from itertools import combinations
    return len(list(combinations(range(6), 2))) * (2 ** 4)


def q6_three_cubes() -> int:
    from itertools import combinations
    return len(list(combinations(range(6), 3))) * (2 ** 3)


def certify() -> dict:
    q_vertices = q6_vertices()
    q_edges = q6_edges()
    p_vertices = torus_vertices()
    p_edges = torus_edges(periodic=True)
    o_edges = torus_edges(periodic=False)

    mapped_vertices = {bits_to_torus(v) for v in q_vertices}
    mapped_edges = {
        frozenset((bits_to_torus(a), bits_to_torus(b)))
        for a, b in (tuple(edge) for edge in q_edges)
    }
    explicit_bijection = (
        len(mapped_vertices) == 64
        and all(torus_to_bits(bits_to_torus(v)) == v for v in q_vertices)
    )
    graph_isomorphism = explicit_bijection and mapped_edges == p_edges

    q6_faces, q6_cubes = q6_square_faces(), q6_three_cubes()
    torus_faces = 3 * (N ** 3)  # 3 coordinate pairs times 4^3 choices of lower corner
    torus_cubes = N ** 3

    return {
        "status": "EXACT_CERTIFICATE",
        "scope": "declared finite candidate models only; no source-physics claim",
        "q6": {
            "vertices": len(q_vertices),
            "edges": len(q_edges),
            "degree_set": sorted(set(degree_sequence(q_vertices, q_edges))),
            "square_2_faces": q6_faces,
            "three_cubes": q6_cubes,
        },
        "periodic_4x4x4": {
            "vertices": len(p_vertices),
            "edges": len(p_edges),
            "degree_set": sorted(set(degree_sequence(p_vertices, p_edges))),
            "square_2_cells": torus_faces,
            "three_cells": torus_cubes,
        },
        "open_4x4x4": {
            "vertices": len(p_vertices),
            "edges": len(o_edges),
            "degree_set": sorted(set(degree_sequence(p_vertices, o_edges))),
        },
        "explicit_gray_code_vertex_bijection": explicit_bijection,
        "periodic_1_skeleton_isomorphic_to_q6": graph_isomorphism,
        "natural_square_cell_counts_match": q6_faces == torus_faces,
        "natural_three_cell_counts_match": q6_cubes == torus_cubes,
        "interpretation": (
            "The periodic 4x4x4 candidate has a 1-skeleton explicitly "
            "isomorphic to Q6, but its natural 3-dimensional cubical "
            "cellulation has different 2- and 3-cell counts. Thus graph "
            "isomorphism does not supply the required higher-incidence lift. "
            "The open-boundary candidate has only 144 edges."
        ),
    }


if __name__ == "__main__":
    report = certify()
    print(json.dumps(report, indent=2, sort_keys=True))
    ok = (
        report["explicit_gray_code_vertex_bijection"]
        and report["periodic_1_skeleton_isomorphic_to_q6"]
        and not report["natural_square_cell_counts_match"]
        and not report["natural_three_cell_counts_match"]
        and report["open_4x4x4"]["edges"] == 144
    )
    raise SystemExit(0 if ok else 1)

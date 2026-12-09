#!/usr/bin/env python3
"""Exact combinatorial audit of the Q6 = Q3 x Q3 block decomposition.

The first three bits label one of eight candidate stellated-tetrahedron blocks;
the last three bits label one of eight tetrahedron slots within that block.
This is a combinatorial model only: it does not supply Euclidean coordinates.
"""
from __future__ import annotations

from collections import Counter
from itertools import combinations, product
import json


def vertices():
    return list(product((0, 1), repeat=6))


def hamming_one_edges(vs):
    return {
        tuple(sorted((u, v)))
        for u in vs
        for i in range(6)
        for v in [u[:i] + (1 - u[i],) + u[i + 1 :]]
    }


def squares():
    out = set()
    for i, j in combinations(range(6), 2):
        for fixed in product((0, 1), repeat=4):
            x = [None] * 6
            it = iter(fixed)
            for k in range(6):
                if k not in (i, j):
                    x[k] = next(it)
            base = tuple(x)
            corners = []
            for bi, bj in product((0, 1), repeat=2):
                y = list(base)
                y[i], y[j] = bi, bj
                corners.append(tuple(y))
            out.add(tuple(sorted(corners)))
    return out


def audit():
    vs = vertices()
    edges = hamming_one_edges(vs)
    q6_squares = squares()

    # Exact Q6 = Q3(prefix) x Q3(suffix) factorization.
    blocks = {}
    for star in product((0, 1), repeat=3):
        blocks[star] = [v for v in vs if v[:3] == star]

    internal = {
        e for e in edges if e[0][:3] == e[1][:3]
    }
    cross = edges - internal

    block_edge_counts = {}
    for star, block in blocks.items():
        block_set = set(block)
        block_edges = [e for e in internal if e[0] in block_set]
        block_edge_counts["".join(map(str, star))] = len(block_edges)

    # Every square is either wholly inside a block (last-three-bit square)
    # or crosses two prefix coordinates / one prefix and one suffix.
    internal_squares = {
        sq for sq in q6_squares if len({v[:3] for v in sq}) == 1
    }

    # Parity classes are 32+32.
    parity = Counter(sum(v) % 2 for v in vs)

    # Each vertex has three within-block and three between-block neighbours.
    degree_split = Counter()
    for v in vs:
        within = sum(tuple(sorted((v, v[:i] + (1-v[i],) + v[i+1:]))) in internal
                     for i in range(6))
        degree_split[(within, 6 - within)] += 1

    return {
        "vertices": len(vs),
        "edges": len(edges),
        "squares": len(q6_squares),
        "blocks": len(blocks),
        "vertices_per_block": sorted({len(b) for b in blocks.values()}),
        "internal_edges": len(internal),
        "cross_block_edges": len(cross),
        "internal_edges_per_block": sorted(set(block_edge_counts.values())),
        "internal_squares": len(internal_squares),
        "parity_classes": {"even": parity[0], "odd": parity[1]},
        "per_vertex_degree_split_within_cross": {
            f"{k[0]}+{k[1]}": n for k, n in sorted(degree_split.items())
        },
        "quotient_graph": "Q3 on 8 blocks; each adjacent block pair joined by 8 matching edges",
        "interpretation": {
            "prefix_3_bits": "candidate stellated-tetrahedron/star label",
            "suffix_3_bits": "candidate tetrahedron label within star",
            "status": "exact combinatorial factorization; geometric realization unverified",
        },
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))

#!/usr/bin/env python3
"""Exact low-rank flat enumeration for the graphic matroid of Q6.

Enumerates all flats of matroid ranks 0,1,2,3 by their connected
vertex-block partitions. It does NOT claim to enumerate higher-rank flats
or construct the full Chow ring.
"""
from __future__ import annotations
import itertools
import json
from pathlib import Path

N = 6
VERTICES = list(itertools.product((0, 1), repeat=N))
VID = {v: i for i, v in enumerate(VERTICES)}
ADJ = [set() for _ in VERTICES]
EDGES = []
for v in VERTICES:
    u = VID[v]
    for j in range(N):
        if v[j] == 0:
            w = list(v)
            w[j] = 1
            z = VID[tuple(w)]
            EDGES.append((u, z))
            ADJ[u].add(z)
            ADJ[z].add(u)


def connected(block):
    block = set(block)
    reached = {next(iter(block))}
    stack = list(reached)
    while stack:
        u = stack.pop()
        for v in ADJ[u] & block:
            if v not in reached:
                reached.add(v)
                stack.append(v)
    return len(reached) == len(block)


def connected_blocks(size):
    return [frozenset(s) for s in itertools.combinations(range(64), size)
            if connected(s)]


def count_disjoint_pairs(blocks):
    return sum(1 for i, a in enumerate(blocks)
               for b in blocks[i + 1:] if a.isdisjoint(b))


def count_disjoint_edge_triples(edges):
    count = 0
    for i, a in enumerate(edges):
        A = frozenset(a)
        for j in range(i + 1, len(edges)):
            B = frozenset(edges[j])
            if not A.isdisjoint(B):
                continue
            for k in range(j + 1, len(edges)):
                C = frozenset(edges[k])
                if A.isdisjoint(C) and B.isdisjoint(C):
                    count += 1
    return count


def main():
    blocks2 = [frozenset(e) for e in EDGES]
    blocks3 = connected_blocks(3)
    blocks4 = connected_blocks(4)

    # Rank 1: one connected block of size 2.
    f1 = len(blocks2)

    # Rank 2: one connected block of size 3, or two disjoint size-2 blocks.
    f2_one3 = len(blocks3)
    f2_two2 = count_disjoint_pairs(blocks2)
    f2 = f2_one3 + f2_two2

    # Rank 3: block-size/excess partitions [4], [3,3], [3,2], [2,2,2].
    f3_one4 = len(blocks4)
    f3_two3 = count_disjoint_pairs(blocks3)
    f3_3plus2 = sum(1 for a in blocks3 for b in blocks2 if a.isdisjoint(b))
    f3_three2 = count_disjoint_edge_triples(EDGES)

    # In Q6 there are no triangles. A rank-3 flat with m edges has
    # mu(F) = -1 + m - binom(m,2), since each pair of edges gives
    # a distinct rank-2 flat below F. The only 4-edge connected
    # four-vertex blocks are the 240 square faces.
    square_blocks = 240
    f3_m4 = square_blocks + f3_two3
    f3_m3 = (f3_one4 - square_blocks) + f3_3plus2 + f3_three2
    f3 = f3_m3 + f3_m4
    mu3 = -f3_m3 - 3 * f3_m4

    assert len(VERTICES) == 64
    assert len(EDGES) == 192
    assert f1 == 192
    assert f2_one3 == 960
    assert f2_two2 == 17376
    assert f2 == 18336
    assert f3_one4 == 5360
    assert f3_two3 == 406080
    assert f3_3plus2 == 168960
    assert f3_three2 == 986240
    assert f3_m3 == 1160320
    assert f3_m4 == 406320
    assert f3 == 1566640
    assert mu3 == -2379280

    result = {
        "matroid": "M(Q6^(1))",
        "ground_set_size": len(EDGES),
        "rank": 63,
        "flat_counts_by_rank": {
            "0": 1,
            "1": f1,
            "2": f2,
            "3": f3
        },
        "rank_2_decomposition": {
            "one_connected_3_vertex_block": f2_one3,
            "two_disjoint_edges": f2_two2
        },
        "rank_3_decomposition": {
            "one_connected_4_vertex_block": f3_one4,
            "two_disjoint_connected_3_vertex_blocks": f3_two3,
            "one_3_vertex_block_and_one_disjoint_edge": f3_3plus2,
            "three_pairwise_disjoint_edges": f3_three2,
            "flats_with_3_edges": f3_m3,
            "flats_with_4_edges": f3_m4
        },
        "mobius_rank_sums": {
            "rank_0": 1,
            "rank_1": -f1,
            "rank_2": -f2,
            "rank_3": mu3
        },
        "status": {
            "flat_enumeration_ranks_0_to_3": "EXACT_CERTIFICATE",
            "mobius_sums_ranks_0_to_3": "EXACT_CERTIFICATE",
            "higher_rank_flat_enumeration": "OPEN",
            "full_chow_ring_basis": "OPEN",
            "lefschetz_multiplication_matrices": "OPEN",
            "hodge_riemann_signature_matrices": "OPEN"
        }
    }
    Path("q6_graphic_matroid_low_rank_flats.json").write_text(
        json.dumps(result, indent=2) + "\\n"
    )
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

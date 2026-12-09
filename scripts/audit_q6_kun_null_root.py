#!/usr/bin/env python3
"""Exact Q6 audit with Kun (Earth, 000000) fixed as the null root.

Encoding: each hexagram is a six-bit vector, written bottom line first.
Yin=0, Yang=1. Kun is the zero vector, not a seventh direction and not
a nonzero displacement. The 64 labels remain 64 combinatorial states;
the 63 nonzero labels are the non-null states relative to Kun.

This module does NOT assert that Q6 edges are the 240 segments reported for
the Haramein 64-TG, nor does it provide Euclidean tetrahedron coordinates.
"""
from itertools import combinations
from collections import Counter

N = 6
ROOT = "000000"

def all_hexagrams():
    return tuple(f"{i:06b}"[::-1] for i in range(1 << N))

def hamming(a, b):
    return sum(x != y for x, y in zip(a, b))

def audit():
    states = all_hexagrams()
    nonzero = tuple(x for x in states if x != ROOT)
    edges_all = [(a, b) for a, b in combinations(states, 2) if hamming(a, b) == 1]
    edges_nonzero = [(a, b) for a, b in combinations(nonzero, 2) if hamming(a, b) == 1]
    squares = []
    for varying in combinations(range(N), 2):
        fixed = [i for i in range(N) if i not in varying]
        for values in range(1 << len(fixed)):
            base = ["0"] * N
            for j, coordinate in enumerate(fixed):
                base[coordinate] = str((values >> j) & 1)
            vertices = []
            for pair in ((0, 0), (1, 0), (0, 1), (1, 1)):
                v = base.copy()
                v[varying[0]], v[varying[1]] = map(str, pair)
                vertices.append("".join(v))
            squares.append(tuple(vertices))
    degree_all = Counter()
    for a, b in edges_all:
        degree_all[a] += 1
        degree_all[b] += 1
    return {
        "encoding": "six bits, bottom line first; yin=0, yang=1",
        "kun_hexagram": ROOT,
        "kun_integer_value": 0,
        "kun_is_zero_vector": all(bit == "0" for bit in ROOT),
        "state_count_including_null_root": len(states),
        "nonzero_state_count": len(nonzero),
        "nonzero_states_are_unique": len(set(nonzero)) == 63,
        "full_q6_edge_count": len(edges_all),
        "full_q6_degree_set": sorted(set(degree_all.values())),
        "q6_edges_after_removing_null_root": len(edges_nonzero),
        "null_root_incident_edges_removed": len(edges_all) - len(edges_nonzero),
        "q6_square_face_count": len(squares),
        "q6_square_faces_are_unique": len({frozenset(s) for s in squares}) == len(squares),
        "haramein_reported_segment_count": 240,
        "reported_240_equals_q6_edges": len(edges_all) == 240,
        "reported_240_equals_nonzero_induced_edges": len(edges_nonzero) == 240,
        "reported_240_equals_q6_square_faces": len(squares) == 240,
        "interpretation": (
            "Kun=000000 is the null origin; 63 nonzero hexagrams are "
            "non-null states. Q6 has 192 edges (186 after deleting the "
            "six root-incident edges) and 240 square 2-faces. The source's "
            "240 segments are not thereby identified with Q6 edges or squares."
        ),
    }

if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))

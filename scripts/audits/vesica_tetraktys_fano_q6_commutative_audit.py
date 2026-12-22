#!/usr/bin/env python3
"""Deterministic finite audit for the Vesica–Tetraktys–Fano–Q6 diagram.

This script checks finite combinatorics only. It does not claim that a
Euclidean Vesica physically generates F_2^3, nor that the classical
Tetraktys is a Fano plane.
"""
from itertools import combinations, product
import json
from pathlib import Path

# Classical triangular Tetraktys: barycentric lattice points i+j+k=3.
T4 = [(i, j, 3-i-j) for i in range(4) for j in range(4-i)]
assert len(T4) == 10

def collinear(p, q, r):
    # Work in the affine chart (i,j); barycentric k is dependent.
    return ((q[0]-p[0])*(r[1]-p[1])
            - (q[1]-p[1])*(r[0]-p[0])) == 0

tetraktys_triples = [
    triple for triple in combinations(range(10), 3)
    if collinear(*(T4[i] for i in triple))
]
assert len(tetraktys_triples) == 15

# A Fano 7-subset must carry exactly seven collinear triples, with every
# unordered pair occurring in exactly one of those triples.
fano_subsets = []
for subset in combinations(range(10), 7):
    subset_set = set(subset)
    lines = [t for t in tetraktys_triples if set(t) <= subset_set]
    pair_multiplicity = {
        pair: sum(set(pair) <= set(line) for line in lines)
        for pair in combinations(subset, 2)
    }
    if len(lines) == 7 and all(n == 1 for n in pair_multiplicity.values()):
        fano_subsets.append({"points": subset, "lines": lines})
assert len(list(combinations(range(10), 7))) == 120
assert fano_subsets == []

# Fano plane from the seven nonzero vectors of F_2^3.
V = [v for v in product((0, 1), repeat=3) if v != (0, 0, 0)]
def xor(a, b):
    return tuple(x ^ y for x, y in zip(a, b))
FANO_LINES = {
    frozenset((a, b, xor(a, b)))
    for a, b in combinations(V, 2)
}
assert len(V) == 7 and len(FANO_LINES) == 7
assert all(sum(set(pair) <= line for line in FANO_LINES) == 1
           for pair in combinations(V, 2))
assert all(sum(v in line for line in FANO_LINES) == 3 for v in V)

# Q6 = F_2^3 x F_2^3, partitioned by zero/nonzero status.
Q6 = list(product(V + [(0, 0, 0)], repeat=2))
orbit_profile = {
    "zero_zero": sum(u == (0,0,0) and v == (0,0,0) for u,v in Q6),
    "left_only": sum(u != (0,0,0) and v == (0,0,0) for u,v in Q6),
    "right_only": sum(u == (0,0,0) and v != (0,0,0) for u,v in Q6),
    "mixed": sum(u != (0,0,0) and v != (0,0,0) for u,v in Q6),
}
assert orbit_profile == {"zero_zero": 1, "left_only": 7,
                         "right_only": 7, "mixed": 49}
assert len(Q6) == 64

# Vesica graph-level control: four canonical circle-intersection endpoints
# in the established abstract incidence model, with one missing edge.
vesica_graph = {"vertices": 4, "edges": 5, "graph": "K4-e"}
assert vesica_graph["edges"] == 5

result = {
    "schema": "VESICA_TETRAKTYS_FANO_Q6_COMMUTATIVE_AUDIT_v1",
    "status": {
        "vesica_to_binary_completion": "CONDITIONAL",
        "classical_tetraktys_to_fano": "OBSTRUCTED",
        "fano_incidence": "EXACT",
        "fano_to_q6_product": "EXACT",
        "global_geometric_commutativity": "OPEN",
    },
    "vesica_control": vesica_graph,
    "tetraktys": {
        "points": len(T4),
        "collinear_triples": len(tetraktys_triples),
        "seven_subsets_checked": 120,
        "fano_subsets_found": len(fano_subsets),
    },
    "fano": {"points": len(V), "lines": len(FANO_LINES),
             "pairs_on_exactly_one_line": True,
             "three_lines_through_each_point": True},
    "q6": {"states": len(Q6), "partition": list(orbit_profile.values()),
           "orbit_profile": orbit_profile},
    "claims_not_made": [
        "The Vesica canonically generates F_2^3.",
        "The classical Euclidean Tetraktys is a Fano plane.",
        "A geometric Vesica-to-Tetraktys map is established.",
        "The PSU/Anti-Twin physical interpretation is proved.",
    ],
}
out = Path("audits/VESICA_TETRAKTYS_FANO_Q6_COMMUTATIVE.json")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
print(json.dumps(result, indent=2, sort_keys=True))

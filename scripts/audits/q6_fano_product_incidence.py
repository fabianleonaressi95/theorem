#!/usr/bin/env python3
"""Exact Fano x Fano incidence embedding in Q6=(F2^3)x(F2^3)."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
import json

POINTS = tuple(range(1, 8))
VECTORS = tuple(range(8))


def line_set():
    return {
        tuple(sorted((a, b, a ^ b)))
        for a, b in combinations(POINTS, 2)
    }


LINES = line_set()
assert len(LINES) == 7
assert all(len(line) == 3 for line in LINES)


def mat_apply(columns, x):
    y = 0
    for i, column in enumerate(columns):
        if (x >> i) & 1:
            y ^= column
    return y


GL3_2 = []
for columns in product(POINTS, repeat=3):
    images = [mat_apply(columns, x) for x in POINTS]
    if set(images) == set(POINTS) and len(set(images)) == 7:
        GL3_2.append(columns)
assert len(GL3_2) == 168


def uvec(i):
    """Canonical balanced vector e_i - (1/3)(1,1,1), i=0,1,2."""
    return tuple(
        Fraction(1 if j == i else 0) - Fraction(1, 3)
        for j in range(3)
    )


for i in range(3):
    u_i = uvec(i)
    assert sum(u_i) == 0
    assert sum(x * x for x in u_i) == Fraction(2, 3)
    for j in range(3):
        if i != j:
            assert sum(x * y for x, y in zip(u_i, uvec(j))) == Fraction(-1, 3)

for g in GL3_2:
    image_lines = {
        tuple(sorted(mat_apply(g, x) for x in line))
        for line in LINES
    }
    assert image_lines == LINES
    for line in LINES:
        ordered = tuple(sorted(line))
        image = tuple(sorted(mat_apply(g, x) for x in ordered))
        old_pos = {x: i for i, x in enumerate(ordered)}
        new_pos = {x: i for i, x in enumerate(image)}
        for p in ordered:
            old_vector = uvec(old_pos[p])
            pushed = [Fraction(0)] * 3
            for q in ordered:
                pushed[new_pos[mat_apply(g, q)]] = old_vector[old_pos[q]]
            assert tuple(pushed) == uvec(new_pos[mat_apply(g, p)])

STATES = tuple(product(VECTORS, repeat=2))
ORIGIN = {(0, 0)}
LEFT = {(a, 0) for a in POINTS}
RIGHT = {(0, b) for b in POINTS}
MIXED = {(a, b) for a in POINTS for b in POINTS}
assert len(STATES) == 64
assert [len(ORIGIN), len(LEFT), len(RIGHT), len(MIXED)] == [1, 7, 7, 49]
assert ORIGIN | LEFT | RIGHT | MIXED == set(STATES)

HYPEREDGES = []
LABELS = []
for line in sorted(LINES):
    HYPEREDGES.append(frozenset((a, 0) for a in line))
    LABELS.append(("left", line))
for line in sorted(LINES):
    HYPEREDGES.append(frozenset((0, b) for b in line))
    LABELS.append(("right", line))
for b in POINTS:
    for line in sorted(LINES):
        HYPEREDGES.append(frozenset((a, b) for a in line))
        LABELS.append(("row", b, line))
for a in POINTS:
    for line in sorted(LINES):
        HYPEREDGES.append(frozenset((a, b) for b in line))
        LABELS.append(("column", a, line))

assert len(HYPEREDGES) == 112
assert len(set(HYPEREDGES)) == 112
assert all(len(edge) == 3 for edge in HYPEREDGES)
degree = Counter(state for edge in HYPEREDGES for state in edge)
assert degree[(0, 0)] == 0
assert all(degree[(a, 0)] == 3 for a in POINTS)
assert all(degree[(0, b)] == 3 for b in POINTS)
assert all(degree[(a, b)] == 6 for a in POINTS for b in POINTS)
assert sum(degree.values()) == 336

MIXED_HYPEREDGES = {
    edge for edge, label in zip(HYPEREDGES, LABELS)
    if label[0] in ("row", "column")
}
for g in GL3_2:
    for h in GL3_2:
        transformed = set()
        for b in POINTS:
            for line in LINES:
                transformed.add(
                    frozenset((mat_apply(g, a), mat_apply(h, b)) for a in line)
                )
        for a in POINTS:
            for line in LINES:
                transformed.add(
                    frozenset((mat_apply(g, a), mat_apply(h, b)) for b in line)
                )
        assert transformed == MIXED_HYPEREDGES


def sector(state):
    a, b = state
    if a == 0 and b == 0:
        return "origin"
    if a != 0 and b == 0:
        return "left"
    if a == 0 and b != 0:
        return "right"
    return "mixed"


def complement(state):
    a, b = state
    return (a ^ 7, b ^ 7)


complement_transitions = Counter(
    (sector(state), sector(complement(state)))
    for state in STATES
)
expected_transitions = Counter({
    ("origin", "mixed"): 1,
    ("left", "mixed"): 6,
    ("left", "right"): 1,
    ("right", "mixed"): 6,
    ("right", "left"): 1,
    ("mixed", "mixed"): 36,
    ("mixed", "left"): 6,
    ("mixed", "right"): 6,
    ("mixed", "origin"): 1,
})
assert complement_transitions == expected_transitions
assert all(complement(complement(s)) == s for s in STATES)

result = {
    "status": "EXACT_CERTIFICATE",
    "base": "Q6 state set = F2^3 x F2^3",
    "fano_model": "points are nonzero 3-bit vectors; lines are {a,b,a+b}",
    "counts": {
        "q6_states": 64,
        "sector_partition": {"origin": 1, "left_fano": 7, "right_fano": 7, "mixed_product": 49},
        "fano_points_per_copy": 7,
        "fano_lines_per_copy": 7,
        "gl3_2_order": 168,
        "product_group_order": 28224,
        "decorated_q6_triples": 112,
        "decorated_incidence_flags": 336,
        "mixed_rows": 49,
        "mixed_columns": 49,
    },
    "canonical_local_equilibrium": {
        "vector": "u_i=e_i-(1/3)(1,1,1)",
        "sum_of_three_vectors": [0, 0, 0],
        "squared_norm": "2/3",
        "pairwise_inner_product": "-1/3",
        "pairwise_angle_degrees": 120,
        "gl3_2_equivariant": True,
    },
    "vertex_incidence_degrees": {
        "origin": 0,
        "left_or_right_fano_state": 3,
        "mixed_state": 6,
    },
    "complement_sector_transitions": {
        f"{source}->{target}": count
        for (source, target), count in sorted(complement_transitions.items())
    },
    "interpretation": {
        "q6_fano_bridge": "two canonical Fano copies occupy the 7+7 axis sectors; the 49 mixed states form the Cartesian product with row and column Fano triples",
        "symmetry": "GL(3,2) x GL(3,2) preserves the complete decorated incidence structure",
        "complement": "bitwise complement is an involution but does not preserve the 1+7+7+49 strata",
        "connection_caveat": "this is an exact incidence and local-equilibrium bundle model; no edge connection, Q6 square holonomy, Cartan curvature or torsion has yet been defined",
    },
}
print(json.dumps(result, indent=2))

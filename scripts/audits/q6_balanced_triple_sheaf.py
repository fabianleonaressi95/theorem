#!/usr/bin/env python3
"""Exact balanced-triple sheaf compatibility and spectrum on Q6."""
from fractions import Fraction
from itertools import combinations, product
import json

POINTS = tuple(range(1, 8))
VECTORS = tuple(range(8))


def fano_lines():
    return {
        tuple(sorted((a, b, a ^ b)))
        for a, b in combinations(POINTS, 2)
    }


LINES = fano_lines()
assert len(LINES) == 7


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

ordered_lines = sorted(LINES)
M = [[int(p in line) for p in POINTS] for line in ordered_lines]
MMT = [
    [sum(M[i][k] * M[j][k] for k in range(7)) for j in range(7)]
    for i in range(7)
]
MTM = [
    [sum(M[k][i] * M[k][j] for k in range(7)) for j in range(7)]
    for i in range(7)
]
A = [[2 * int(i == j) + 1 for j in range(7)] for i in range(7)]
assert MMT == A
assert MTM == A


def uvec(i):
    return tuple(
        Fraction(int(j == i)) - Fraction(1, 3)
        for j in range(3)
    )


for i in range(3):
    assert sum(uvec(i)) == 0
    assert sum(x * x for x in uvec(i)) == Fraction(2, 3)
    for j in range(3):
        if i != j:
            assert sum(x * y for x, y in zip(uvec(i), uvec(j))) == Fraction(-1, 3)

states = tuple(product(VECTORS, repeat=2))
index = {state: i for i, state in enumerate(states)}
hyperedges = []
for line in ordered_lines:
    hyperedges.append(tuple((a, 0) for a in line))
for line in ordered_lines:
    hyperedges.append(tuple((0, b) for b in line))
for b in POINTS:
    for line in ordered_lines:
        hyperedges.append(tuple((a, b) for a in line))
for a in POINTS:
    for line in ordered_lines:
        hyperedges.append(tuple((a, b) for b in line))
assert len(states) == 64
assert len(hyperedges) == 112
assert len({frozenset(e) for e in hyperedges}) == 112

B = []
for edge in hyperedges:
    row = [0] * 64
    for state in edge:
        row[index[state]] = 1
    B.append(row)
assert len(B) == 112 and all(len(row) == 64 for row in B)

L = [
    [
        sum(B[r][i] * B[r][j] for r in range(112))
        for j in range(64)
    ]
    for i in range(64)
]


def matmul(X, Y):
    return [
        [sum(X[i][k] * Y[k][j] for k in range(len(Y))) for j in range(len(Y[0]))]
        for i in range(len(X))
    ]


def shift(X, c):
    n = len(X)
    return [[X[i][j] - (c if i == j else 0) for j in range(n)] for i in range(n)]


def zero_matrix(X):
    return all(value == 0 for row in X for value in row)


def trace(X):
    return sum(X[i][i] for i in range(len(X)))


def trace_square(X):
    return sum(
        sum(X[i][j] * X[j][i] for j in range(len(X)))
        for i in range(len(X))
    )


origin = [index[(0, 0)]]
left = [index[(a, 0)] for a in POINTS]
right = [index[(0, b)] for b in POINTS]
mixed = [index[(a, b)] for a in POINTS for b in POINTS]

assert all(L[origin[0]][j] == L[j][origin[0]] == 0 for j in range(64))
for block in (left, right):
    assert [[L[i][j] for j in block] for i in block] == A
for i in left:
    for j in right + mixed:
        assert L[i][j] == 0
for i in right:
    for j in left + mixed:
        assert L[i][j] == 0
for i in mixed:
    for j in left + right + origin:
        assert L[i][j] == 0

mixed_L = [[L[i][j] for j in mixed] for i in mixed]
expected_mixed = []
for ai in range(7):
    for bi in range(7):
        row = []
        for aj in range(7):
            for bj in range(7):
                row.append(
                    A[ai][aj] * int(bi == bj)
                    + int(ai == aj) * A[bi][bj]
                )
        expected_mixed.append(row)
assert mixed_L == expected_mixed

assert zero_matrix(matmul(shift(A, 2), shift(A, 9)))
assert trace(A) == 21
mixed_poly = matmul(matmul(shift(mixed_L, 4), shift(mixed_L, 11)), shift(mixed_L, 18))
assert zero_matrix(mixed_poly)
assert trace(mixed_L) == 294
assert trace_square(mixed_L) == 2352

assert trace(L) == 336
assert trace_square(L) == 2562
spectrum = {"0": 1, "2": 12, "4": 36, "9": 2, "11": 12, "18": 1}
assert sum(spectrum.values()) == 64
assert sum(int(eig) * mult for eig, mult in spectrum.items()) == trace(L)
assert sum(int(eig) ** 2 * mult for eig, mult in spectrum.items()) == trace_square(L)
assert all(sum(row) == 3 for row in B)
assert all(B[r][origin[0]] == 0 for r in range(112))

result = {
    "status": "EXACT_CERTIFICATE",
    "sheaf": {
        "vertex_stalk_rank": 1,
        "triple_stalk_rank": 2,
        "number_of_vertex_stalks": 64,
        "number_of_triple_stalks": 112,
        "number_of_incidence_restrictions": 336,
        "global_section_dimension": 1,
        "global_section_support": "origin (0,0) only",
        "reduced_or_rooted_global_section_dimension_if_origin_is_zero": 0,
    },
    "equilibrium_defect_operator": {
        "definition": "B x has component sum_{v in H} x_v for each decorated Fano triple H",
        "shape_B": [112, 64],
        "shape_gram": [64, 64],
        "gram": "L=B^T B",
        "spectrum_exact": spectrum,
        "rank": 63,
        "kernel_dimension": 1,
        "positive_spectral_gap_off_origin": 2,
        "trace": 336,
        "trace_square": 2562,
    },
    "block_structure": {
        "left": "A=2I_7+J_7; eigenvalues 2^6, 9^1",
        "right": "A=2I_7+J_7; eigenvalues 2^6, 9^1",
        "mixed": "A tensor I_7 + I_7 tensor A; eigenvalues 4^36, 11^12, 18^1",
        "origin": "zero block",
    },
    "interpretation": {
        "sheaf_global_sections": "a compatible global section is a scalar assignment whose sum on every decorated Fano triple is zero; only the origin coordinate remains free",
        "spectral_meaning": "the Fano-decorated Q6 equilibrium defect has an exact positive gap on the 63 non-origin states",
        "scope": "this is a balanced-triple sheaf compatibility operator, not the ordinary Q6 cubical DEC Laplacian and not Cartan curvature or torsion",
    },
}
print(json.dumps(result, indent=2))

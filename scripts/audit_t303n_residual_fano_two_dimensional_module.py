#!/usr/bin/env python3
"""T303n: exact residual 1+2 decomposition in the centered Fano module.

All calculations use fractions.Fraction and integer permutation matrices.
No numerical linear algebra or third-party dependency is required.
"""
from __future__ import annotations
from fractions import Fraction as F
import itertools
import json

BITS = (0, 1)
POINTS = [x for x in itertools.product(BITS, repeat=3) if x != (0, 0, 0)]
INDEX = {x: i for i, x in enumerate(POINTS)}
CAP = [x for x in POINTS if sum(x) % 2 == 1]
CAP_INDEX = {x: i for i, x in enumerate(CAP)}
PERMS = list(itertools.permutations(range(3)))
CLASSES = ["1111", "112", "22", "13", "4"]

def group_elements():
    return [(p, t) for p in PERMS
            for t in itertools.product(BITS, repeat=3)
            if sum(t) % 2 == 0]

def matrix_f2(g):
    p, t = g
    return tuple(tuple((1 if p[i] == j else 0) ^ t[i]
                       for j in range(3)) for i in range(3))

def apply_f2(M, x):
    return tuple(sum(M[i][j] * x[j] for j in range(3)) % 2
                 for i in range(3))

def signed_matrix(g):
    p, t = g
    return tuple(tuple((1 if t[i] == 0 else -1) if p[i] == j else 0
                       for j in range(3)) for i in range(3))

def permutation_matrix(g):
    M = matrix_f2(g)
    P = [[0] * 7 for _ in range(7)]
    for j, x in enumerate(POINTS):
        P[INDEX[apply_f2(M, x)]][j] = 1
    return P

def cap_class(g):
    M = matrix_f2(g)
    perm = [CAP_INDEX[apply_f2(M, x)] for x in CAP]
    seen, cycles = set(), []
    for i in range(4):
        if i in seen:
            continue
        j, length = i, 0
        while j not in seen:
            seen.add(j)
            length += 1
            j = perm[j]
        cycles.append(length)
    return "".join(str(k) for k in sorted(cycles))

def matmul(A, B):
    return [[sum((A[i][k] * B[k][j] for k in range(len(B))),
                 F(0)) for j in range(len(B[0]))] for i in range(len(A))]

def transpose(A):
    return [list(row) for row in zip(*A)]

def add(A, B):
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))]
            for i in range(len(A))]

def sub(A, B):
    return [[A[i][j] - B[i][j] for j in range(len(A[0]))]
            for i in range(len(A))]

def scale(c, A):
    return [[c * x for x in row] for row in A]

def trace(A):
    return sum((A[i][i] for i in range(len(A))), F(0))

def equal(A, B):
    return A == B

def audit():
    group = group_elements()
    assert len(group) == 24

    # T303m's exact integer intertwiner, in POINTS order 001,010,011,100,101,110,111.
    A_int = [
        [2, 2, -2], [2, -2, 2], [0, 0, 0], [-2, 2, 2],
        [0, 0, 0], [0, 0, 0], [-2, -2, -2]
    ]
    A = [[F(x) for x in row] for row in A_int]
    At = transpose(A)
    AAt = matmul(A, At)

    I = [[F(int(i == j)) for j in range(7)] for i in range(7)]
    J = [[F(1) for _ in range(7)] for _ in range(7)]
    # Orthogonal projection onto the 3D complement of <1> + im(A).
    P_res = sub(sub(I, scale(F(1, 7), J)), scale(F(1, 16), AAt))

    # S4 fixes the diagonal Fano line (three even-parity nonzero points)
    # and the complementary cap (four odd-parity points).
    # The unique fixed line in the centered permutation module is spanned by w.
    w_int = [-3, -3, 4, -3, 4, 4, -3]
    w = [[F(x)] for x in w_int]
    wt = transpose(w)
    w_norm_sq = matmul(wt, w)[0][0]
    assert w_norm_sq == 84
    P_triv = scale(F(1, 84), matmul(w, wt))
    P_two = sub(P_res, P_triv)

    # Exact projector and orthogonality identities.
    assert equal(matmul(P_res, P_res), P_res)
    assert equal(matmul(P_triv, P_triv), P_triv)
    assert equal(matmul(P_two, P_two), P_two)
    assert equal(matmul(P_res, P_triv), P_triv)
    assert equal(matmul(P_triv, P_two), [[F(0)] * 7 for _ in range(7)])
    assert trace(P_res) == 3
    assert trace(P_triv) == 1
    assert trace(P_two) == 2
    assert all(sum(row) == 0 for row in A_int) is False  # columns, not rows, are centered
    assert [sum(A_int[i][j] for i in range(7)) for j in range(3)] == [0, 0, 0]
    assert matmul(At, A) == [[F(16), F(0), F(0)],
                              [F(0), F(16), F(0)],
                              [F(0), F(0), F(16)]]
    assert matmul(P_res, A) == [[F(0)] * 3 for _ in range(7)]
    assert matmul(P_res, w) == w
    assert matmul(P_two, w) == [[F(0)] for _ in range(7)]

    class_sizes = {c: 0 for c in CLASSES}
    char_res = {c: F(0) for c in CLASSES}
    char_two = {c: F(0) for c in CLASSES}
    invariance_checks = 0
    for g in group:
        P = [[F(x) for x in row] for row in permutation_matrix(g)]
        Pt = transpose(P)
        assert equal(matmul(matmul(P, P_res), Pt), P_res)
        assert equal(matmul(matmul(P, P_triv), Pt), P_triv)
        assert equal(matmul(matmul(P, P_two), Pt), P_two)
        cl = cap_class(g)
        class_sizes[cl] += 1
        char_res[cl] += trace(matmul(P, P_res))
        char_two[cl] += trace(matmul(P, P_two))
        invariance_checks += 1

    assert [class_sizes[c] for c in CLASSES] == [1, 6, 3, 8, 6]
    avg_res = {c: char_res[c] / class_sizes[c] for c in CLASSES}
    avg_two = {c: char_two[c] / class_sizes[c] for c in CLASSES}
    assert [avg_res[c] for c in CLASSES] == [F(3), F(1), F(3), F(0), F(1)]
    assert [avg_two[c] for c in CLASSES] == [F(2), F(0), F(2), F(-1), F(0)]

    return {
        "audit": "T303N_RESIDUAL_FANO_TWO_DIMENSIONAL_MODULE",
        "status": "PASS",
        "point_order": ["001", "010", "011", "100", "101", "110", "111"],
        "residual_projection": {
            "formula": "P_res = I_7 - (1/7) J_7 - (1/16) A A^T",
            "rank": int(trace(P_res)),
            "idempotent": True,
            "orthogonal_to_centered_panel_image": True
        },
        "fixed_line": {
            "vector": w_int,
            "norm_squared": 84,
            "formula": "P_triv = w w^T / 84",
            "invariant_under_S4": True
        },
        "two_dimensional_component": {
            "projection_formula": "P_2 = P_res - P_triv",
            "rank": int(trace(P_two)),
            "idempotent": True,
            "orthogonal_to_fixed_line": True,
            "character_by_S4_class": {c: str(avg_two[c]) for c in CLASSES},
            "irreducible_character": " [2, 0, 2, -1, 0] "
        },
        "residual_three_dimensional_module": {
            "character_by_S4_class": {c: str(avg_res[c]) for c in CLASSES},
            "decomposition": "1 + 2"
        },
        "exact_checks": {
            "S4_elements": len(group),
            "projector_invariance_checks": invariance_checks,
            "all_arithmetic": "fractions.Fraction; no floating point"
        },
        "epistemic": {
            "residual_orthogonal_decomposition": "EXACT_RATIONAL_PROJECTOR_CERTIFICATE",
            "S4_irreducible_two_dimensional_component": "EXACT_CHARACTER_CERTIFICATE",
            "geometric_Jitterbug_motion_interpretation": "OPEN"
        }
    }

if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))

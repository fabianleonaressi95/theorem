#!/usr/bin/env python3
"""T303o: the S4 residual plane is not invariant under full GL(3,2).

Standard-library-only exact integer certificate. It reuses the T303m
intertwiner and T303n residual projector, then exhibits a GL(3,2) element
that moves the residual S4-fixed 2-plane.
"""
from __future__ import annotations
import itertools
import json

BITS = (0, 1)
POINTS = [x for x in itertools.product(BITS, repeat=3) if x != (0, 0, 0)]
INDEX = {x: i for i, x in enumerate(POINTS)}
A = [
    [2, 2, -2], [2, -2, 2], [0, 0, 0], [-2, 2, 2],
    [0, 0, 0], [0, 0, 0], [-2, -2, -2]
]
W = [-3, -3, 4, -3, 4, 4, -3]
DEN = 336

def det_mod2(M):
    a = [list(row) for row in M]
    n = 3
    r = 0
    for c in range(n):
        pivot = next((i for i in range(r, n) if a[i][c] % 2), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        for i in range(n):
            if i != r and a[i][c] % 2:
                a[i] = [(x ^ y) for x, y in zip(a[i], a[r])]
        r += 1
    return 1 if r == 3 else 0

def all_gl32():
    mats = []
    for flat in itertools.product(BITS, repeat=9):
        M = tuple(tuple(flat[3*i+j] for j in range(3)) for i in range(3))
        if det_mod2(M):
            mats.append(M)
    return mats

def apply(M, x):
    return tuple(sum(M[i][j] * x[j] for j in range(3)) % 2
                 for i in range(3))

def permutation_matrix(M):
    P = [[0] * 7 for _ in range(7)]
    for j, x in enumerate(POINTS):
        P[INDEX[apply(M, x)]][j] = 1
    return P

def transpose(M):
    return [list(row) for row in zip(*M)]

def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B)))
             for j in range(len(B[0]))] for i in range(len(A))]

def residual_projector_scaled():
    # Q = 336 P_2, where P_2 = I - J/7 - AA^T/16 - ww^T/84.
    return [
        [(DEN if i == j else 0) - 48
         - 21 * sum(A[i][k] * A[j][k] for k in range(3))
         - 4 * W[i] * W[j] for j in range(7)]
        for i in range(7)
    ]

def signed_s4_subgroup():
    # T303e: x'_i = x_{pi(i)} + t_i * (x_1+x_2+x_3),
    # where pi in S3 and t has even parity. This gives 24 elements.
    result = set()
    for p in itertools.permutations(range(3)):
        for t in itertools.product(BITS, repeat=3):
            if sum(t) % 2:
                continue
            M = tuple(tuple((1 if p[i] == j else 0) ^ t[i]
                            for j in range(3)) for i in range(3))
            result.add(M)
    return result

def orbit_count_ordered_pairs(group):
    # Count orbits on ordered pairs of nonzero F2^3 points.
    unseen = {(x, y) for x in POINTS for y in POINTS}
    count = 0
    while unseen:
        x, y = next(iter(unseen))
        orbit = {(apply(M, x), apply(M, y)) for M in group}
        assert orbit <= unseen
        unseen -= orbit
        count += 1
    return count

def audit():
    G = all_gl32()
    H = signed_s4_subgroup()
    assert len(G) == 168
    assert len(H) == 24
    assert H <= set(G)

    Q = residual_projector_scaled()
    assert all(Q[i][j] == Q[j][i] for i in range(7) for j in range(7))
    assert matmul(Q, Q) == [[DEN * Q[i][j] for j in range(7)]
                            for i in range(7)]

    # The S4 residual plane is invariant under every element of H.
    s4_checks = 0
    for M in H:
        P = permutation_matrix(M)
        assert matmul(matmul(P, Q), transpose(P)) == Q
        s4_checks += 1

    # A concrete GL(3,2) element outside H moves this plane.
    witness_M = ((1, 0, 1), (0, 1, 0), (1, 0, 0))
    assert witness_M in set(G)
    assert witness_M not in H
    P = permutation_matrix(witness_M)
    moved = matmul(matmul(P, Q), transpose(P))
    assert moved != Q
    moved_rows = moved

    # GL(3,2) is 2-transitive on its seven nonzero vectors:
    # exactly two orbits on ordered pairs (diagonal/off-diagonal).
    pair_orbits = orbit_count_ordered_pairs(G)
    assert pair_orbits == 2

    # Exact support of Q: the diagonal Fano line {011,101,110}.
    support = [POINTS[i] for i in range(7)
               if any(Q[i][j] for j in range(7))]
    assert support == [(0, 1, 1), (1, 0, 1), (1, 1, 0)]

    return {
        "audit": "T303O_FULL_FANO_SYMMETRY_BREAKS_S4_RESIDUAL_PLANE",
        "status": "PASS",
        "group_orders": {"GL(3,2)": len(G), "S4_line_stabilizer": len(H)},
        "residual_plane": {
            "projector": "P_2 = I_7 - J_7/7 - AA^T/16 - ww^T/84",
            "scaled_integer_matrix": Q,
            "denominator": DEN,
            "rank": 2,
            "support_points": ["011", "101", "110"],
            "invariant_under_all_S4_elements": s4_checks
        },
        "explicit_symmetry_breaking_witness": {
            "GL3_matrix_over_F2": [list(row) for row in witness_M],
            "belongs_to_GL3_2": True,
            "belongs_to_S4_line_stabilizer": False,
            "conjugated_scaled_projector": moved_rows,
            "projector_is_preserved": False
        },
        "full_group_irreducibility": {
            "ordered_pair_orbits_on_seven_points": pair_orbits,
            "two_transitive": True,
            "centered_permutation_module_dimension": 6,
            "centered_permutation_module_irreducible_over_R": True,
            "reason": "2-transitivity gives a 2-dimensional commutant on R^7; after removing the trivial line the centered module has scalar commutant, hence is irreducible."
        },
        "epistemic": {
            "S4_residual_plane_projector": "EXACT_INTEGER_CERTIFICATE",
            "failure_of_GL3_2_invariance": "EXACT_EXPLICIT_COUNTEREXAMPLE",
            "irreducibility_of_full_centered_Fano_module": "EXACT_2_TRANSITIVITY_ARGUMENT",
            "continuous_Jitterbug_or_Q6_channel_interpretation": "OPEN"
        }
    }

if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))

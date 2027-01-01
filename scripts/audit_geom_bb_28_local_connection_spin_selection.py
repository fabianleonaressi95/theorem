#!/usr/bin/env python3
"""GEOM-BB-28 exact audit: local connection, J_Q bundle and parity-even exchange."""
from fractions import Fraction as F
from itertools import permutations, product


def eye(n):
    return tuple(tuple(F(int(i == j)) for j in range(n)) for i in range(n))


def zero(n, m=None):
    m = n if m is None else m
    return tuple(tuple(F(0) for _ in range(m)) for _ in range(n))


def tr(a):
    return tuple(tuple(a[j][i] for j in range(len(a))) for i in range(len(a[0])))


def mm(a, b):
    return tuple(tuple(sum((a[i][k] * b[k][j] for k in range(len(b))), F(0))
                       for j in range(len(b[0]))) for i in range(len(a)))


def neg(a):
    return tuple(tuple(-x for x in row) for row in a)


def block(a, b, c, d):
    n, m = len(a), len(d)
    return tuple(
        tuple((a[i][j] if i < n and j < n else
               b[i][j-m] if i < n else
               c[i-n][j] if j < n else
               d[i-n][j-m])
              for j in range(n + m))
        for i in range(n + m)
    )


def diag(a, b):
    return block(a, zero(len(a), len(b)), zero(len(b), len(a)), b)


def det(a):
    x = [list(row) for row in a]
    n = len(x)
    out = F(1)
    for k in range(n):
        pivot = next((i for i in range(k, n) if x[i][k] != 0), None)
        if pivot is None:
            return F(0)
        if pivot != k:
            x[k], x[pivot] = x[pivot], x[k]
            out = -out
        p = x[k][k]
        out *= p
        for i in range(k + 1, n):
            factor = x[i][k] / p
            for j in range(k + 1, n):
                x[i][j] -= factor * x[k][j]
            x[i][k] = F(0)
    return out


def signed_permutation_so3():
    out = []
    for p in permutations(range(3)):
        for signs in product((-1, 1), repeat=3):
            a = [[0] * 3 for _ in range(3)]
            for j, i in enumerate(p):
                a[i][j] = signs[j]
            a = tuple(tuple(F(v) for v in row) for row in a)
            if det(a) == 1:
                out.append(a)
    return tuple(out)


def j_of(q):
    z = zero(3)
    return block(z, neg(tr(q)), q, z)


def audit():
    I3, I6 = eye(3), eye(6)
    Z3 = zero(3)
    M9 = ((-1, -4, 8), (-4, -7, -4), (8, -4, -1))
    M = tuple(tuple(F(v, 9) for v in row) for row in M9)
    assert tr(M) == M
    assert mm(M, M) == I3
    assert det(M) == 1

    E0 = block(Z3, M, M, Z3)
    E = block(Z3, M, neg(M), Z3)
    C = diag(neg(I3), I3)
    assert mm(E0, E0) == I6
    assert det(E0) == -1
    assert mm(E, E) == neg(I6)
    assert det(E) == 1
    assert mm(E0, C) == E
    assert det(C) == -1
    assert mm(C, C) == I6

    rotations = signed_permutation_so3()
    assert len(rotations) == 24
    transport_checks = 0
    for RL in rotations:
        for RR in rotations:
            D = diag(RL, RR)
            target = diag(mm(mm(M, RR), M), mm(mm(M, RL), M))
            assert mm(mm(E, D), tr(E)) == target
            assert mm(mm(E0, D), tr(E0)) == target
            assert mm(mm(C, D), tr(C)) == D
            transport_checks += 1

    Ax = ((0, 0, 0), (0, 0, -1), (0, 1, 0))
    Ay = ((0, 0, 1), (0, 0, 0), (-1, 0, 0))
    Az = ((0, -1, 0), (1, 0, 0), (0, 0, 0))
    basis = tuple(tuple(tuple(F(v) for v in row) for row in a)
                  for a in (Ax, Ay, Az))
    connection_checks = 0
    for AL in basis:
        for AR in basis:
            W = diag(AL, AR)
            target = diag(mm(mm(M, AR), M), mm(mm(M, AL), M))
            assert mm(mm(E, W), tr(E)) == target
            assert mm(mm(E0, W), tr(E0)) == target
            assert mm(mm(C, W), tr(C)) == W
            connection_checks += 1

    j_checks = 0
    for Q in rotations:
        Qp = mm(mm(M, tr(Q)), M)
        assert det(Qp) == 1
        J = j_of(Q)
        assert mm(mm(E, J), tr(E)) == j_of(Qp)
        assert mm(mm(E0, J), tr(E0)) == neg(j_of(Qp))
        assert det(neg(Qp)) == -1
        j_checks += 1

    return {
        "status": "PASS",
        "M_exact": {"symmetric": True, "square": "I3", "determinant": 1},
        "E0": {"square": "I6", "determinant": -1, "type": "Pin"},
        "E": {"square": "-I6", "determinant": 1, "type": "Spin"},
        "C": {"square": "I6", "determinant": -1, "outside_SO3xSO3": True},
        "transport_covariance_pairs": transport_checks,
        "connection_generator_pairs": connection_checks,
        "relative_complex_structure_checks": j_checks,
        "parity_orientation_character": {
            "E0_volume_sign": int(det(E0)),
            "E_volume_sign": int(det(E)),
            "E0_flips_total_fermion_parity": True,
            "E_preserves_total_fermion_parity": True,
        },
        "exact_arithmetic": "fractions.Fraction",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))

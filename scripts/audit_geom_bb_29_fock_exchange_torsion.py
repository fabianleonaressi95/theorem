#!/usr/bin/env python3
"""GEOM-BB-29 exact audit: order-four eye lift and BBGN torsion exchange orbit."""
from itertools import permutations, product
import sympy as sp

N = 6
DIM = 1 << N
M = sp.Matrix([[-1, -4, 8], [-4, -7, -4], [8, -4, -1]]) / 9
I3, I6 = sp.eye(3), sp.eye(6)
Z3 = sp.zeros(3)
E = Z3.row_join(M).col_join((-M).row_join(Z3))
E0 = Z3.row_join(M).col_join(M.row_join(Z3))


def indices(mask):
    return [i for i in range(N) if mask & (1 << i)]


def exterior_power_matrix(A):
    """Matrix of Lambda*(A), with column = source wedge basis mask."""
    U = sp.zeros(DIM)
    for source in range(DIM):
        cols = indices(source)
        for target in range(DIM):
            rows = indices(target)
            if len(rows) == len(cols):
                U[target, source] = A.extract(rows, cols).det() if rows else 1
    return U


def wedge_basis(indices_left, mask):
    occupied = set(indices(mask))
    if any(i in occupied for i in indices_left):
        return None
    seq = list(indices_left) + sorted(occupied)
    inv = sum(1 for i in range(len(seq)) for j in range(i + 1, len(seq))
              if seq[i] > seq[j])
    target = sum(1 << i for i in sorted(seq))
    return target, (-1 if inv % 2 else 1)


def wedge_matrix(form):
    L = sp.zeros(DIM)
    for mask in range(DIM):
        for tri, coeff in form:
            out = wedge_basis(tri, mask)
            if out is not None:
                target, sign = out
                L[target, mask] += coeff * sign
    return L


def K_of(form):
    L = wedge_matrix(form)
    return L + L.T


def so3_basis():
    return (
        sp.Matrix([[0, 0, 0], [0, 0, -1], [0, 1, 0]]),
        sp.Matrix([[0, 0, 1], [0, 0, 0], [-1, 0, 0]]),
        sp.Matrix([[0, -1, 0], [1, 0, 0], [0, 0, 0]]),
    )


def signed_permutation_so3():
    out = []
    for p in permutations(range(3)):
        for signs in product((-1, 1), repeat=3):
            q = sp.zeros(3)
            for j, i in enumerate(p):
                q[i, j] = signs[j]
            if q.det() == 1:
                out.append(q)
    return out


def audit():
    assert M.T == M and M * M == I3 and M.det() == 1
    assert E.T * E == I6 and E.det() == 1 and E * E == -I6
    assert E0.T * E0 == I6 and E0.det() == -1 and E0 * E0 == I6

    j_checks = 0
    for Q in signed_permutation_so3():
        J = sp.zeros(6)
        J[:3, 3:] = -Q.T
        J[3:, :3] = Q
        Qp = M * Q.T * M
        Jp = sp.zeros(6)
        Jp[:3, 3:] = -Qp.T
        Jp[3:, :3] = Qp
        assert E * J * E.T == Jp
        j_checks += 1

    A = so3_basis()
    connection_checks = 0
    for AL in A:
        for AR in A:
            W = sp.zeros(6)
            W[:3, :3] = AL
            W[3:, 3:] = AR
            target = sp.zeros(6)
            target[:3, :3] = M * AR * M
            target[3:, 3:] = M * AL * M
            assert E * W * E.T == target
            assert E0 * W * E0.T == target
            connection_checks += 1

    U = exterior_power_matrix(E)
    U0 = exterior_power_matrix(E0)
    assert U.T * U == sp.eye(DIM)
    degree_square_checks = 0
    U2 = U * U
    for mask in range(DIM):
        degree = len(indices(mask))
        assert U2[mask, mask] == (-1) ** degree
        for other in range(DIM):
            if other != mask:
                assert U2[other, mask] == 0
        degree_square_checks += 1

    Hminus = [((0, 1, 2), sp.Integer(1)), ((3, 4, 5), sp.Integer(-1))]
    Hplus = [((0, 1, 2), sp.Integer(1)), ((3, 4, 5), sp.Integer(1))]
    Hm = sp.zeros(DIM, 1)
    Hp = sp.zeros(DIM, 1)
    Hm[7], Hm[56] = 1, -1
    Hp[7], Hp[56] = 1, 1

    U3 = sp.zeros(DIM)
    U03 = sp.zeros(DIM)
    for source in range(DIM):
        if len(indices(source)) != 3:
            continue
        for target in range(DIM):
            if len(indices(target)) == 3:
                rows, cols = indices(target), indices(source)
                U3[target, source] = E.extract(rows, cols).det()
                U03[target, source] = E0.extract(rows, cols).det()

    assert U3 * Hm == -Hp
    assert U3 * Hp == Hm
    assert U03 * Hm == -Hm

    Km, Kp = K_of(Hminus), K_of(Hplus)
    KminusHplus = K_of([((0, 1, 2), -1), ((3, 4, 5), -1)])
    assert Km == Km.T and Km != sp.zeros(DIM)
    assert U * Km * U.T == KminusHplus
    assert U * Km * U.T == -Kp
    assert U0 * Km * U0.T == -Km
    assert Km != -Km.T

    return {
        "status": "PASS",
        "M": {"symmetric": True, "square": "I3", "determinant": 1},
        "E": {"orthogonal": True, "determinant": 1, "square": "-I6", "lift_order": 4},
        "E0": {"orthogonal": True, "determinant": -1, "square": "I6"},
        "relative_complex_structure_checks": j_checks,
        "connection_generator_pairs": connection_checks,
        "exterior_degree_square_checks": degree_square_checks,
        "torsion_form_action": {
            "E_Hminus": "-Hplus",
            "E_Hplus": "Hminus",
            "E0_Hminus": "-Hminus",
            "Hminus_line_E_invariant": False,
            "span_Hminus_Hplus_E_invariant": True,
        },
        "torsion_operator": {
            "dimension": DIM,
            "self_adjoint": True,
            "nonzero": True,
            "E_conjugate": "K(-Hplus)",
            "E0_conjugate": "-K(Hminus)",
            "real_skew_adjoint_connection_coefficient": False,
        },
        "exact_arithmetic": "sympy Rational",
    }


if __name__ == "__main__":
    print(audit())

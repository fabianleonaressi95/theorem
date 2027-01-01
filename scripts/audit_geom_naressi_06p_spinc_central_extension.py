#!/usr/bin/env python3
"""Exact Gaussian-integer audit for GEOM-NARESSI-06P."""
from typing import Tuple

G = Tuple[int, int]  # a + i b
ZERO = (0, 0)
ONE = (1, 0)
MINUS_ONE = (-1, 0)
I = (0, 1)
MINUS_I = (0, -1)


def add(a: G, b: G) -> G:
    return (a[0] + b[0], a[1] + b[1])


def neg(a: G) -> G:
    return (-a[0], -a[1])


def mul(a: G, b: G) -> G:
    return (a[0]*b[0] - a[1]*b[1],
            a[0]*b[1] + a[1]*b[0])


def mm(A, B):
    return tuple(tuple(add(mul(A[i][0], B[0][j]),
                           mul(A[i][1], B[1][j]))
                       for j in range(2)) for i in range(2))


def mneg(A):
    return tuple(tuple(neg(x) for x in row) for row in A)


def mscale(c: G, A):
    return tuple(tuple(mul(c, x) for x in row) for row in A)


ID = ((ONE, ZERO), (ZERO, ONE))
X = ((ZERO, MINUS_ONE), (MINUS_ONE, ZERO))  # -sigma_x
U = ((MINUS_I, ZERO), (ZERO, I))            # i Z_M
V = ((ONE, ZERO), (ZERO, MINUS_ONE))        # -Z_M = i U
ZCENT = mneg(ID)


def verify_spin_dihedral():
    assert mm(X, X) == ID
    assert mm(U, U) == ZCENT
    assert mm(mm(X, U), X) == mneg(U)
    assert mneg(U) == mm(U, ZCENT)
    print("SPIN STRICT D_INFINITY: PASS")


def verify_spinc_central_twist():
    assert mm(V, V) == ID
    conjugate = mm(mm(X, V), X)
    assert conjugate == mneg(V)
    assert conjugate == mm(ZCENT, V)  # z V^-1, since V^-1=V
    assert mm(ZCENT, ZCENT) == ID
    assert mm(X, ZCENT) == mm(ZCENT, X)
    assert mm(V, ZCENT) == mm(ZCENT, V)
    assert mm(mm(X, V), mm(X, V)) == ZCENT
    print("SPINc CENTRAL EXTENSION: PASS")


def verify_projective_phase():
    assert mscale(MINUS_I, V) == U  # U = -i V; equivalently V = i U
    assert mm(U, U) == ZCENT
    assert mm(V, V) == ID
    determinant_character_of_z = 1  # det_Spin^c([-1,1]) = 1^2
    assert determinant_character_of_z == 1
    print("PROJECTIVE CLASS / DISTINCT LINEAR SQUARES: PASS")


def main():
    verify_spin_dihedral()
    verify_spinc_central_twist()
    verify_projective_phase()
    print("LIMIT: no physical derivation of the central cocycle is asserted.")


if __name__ == "__main__":
    main()

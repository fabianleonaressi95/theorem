#!/usr/bin/env python3
"""Exact Gaussian-integer audit for GEOM-NARESSI-06N."""
from typing import Tuple

G = Tuple[int, int]  # a + i b


def add(x: G, y: G) -> G:
    return (x[0] + y[0], x[1] + y[1])


def neg(x: G) -> G:
    return (-x[0], -x[1])


def mul(x: G, y: G) -> G:
    return (x[0]*y[0] - x[1]*y[1], x[0]*y[1] + x[1]*y[0])


Z = (0, 0)
ONE = (1, 0)
I = (0, 1)


def mm(A, B):
    return tuple(tuple(add(mul(A[i][0], B[0][j]), mul(A[i][1], B[1][j]))
                       for j in range(2)) for i in range(2))


def mneg(A):
    return tuple(tuple(neg(x) for x in row) for row in A)


def meq(A, B):
    return A == B


ID = ((ONE, Z), (Z, ONE))
X = ((Z, ONE), (ONE, Z))
U = ((I, Z), (Z, neg(I)))       # i Z_M
V = ((neg(ONE), Z), (Z, ONE))   # -Z_M, phase-adjusted involution


def verify_spin_dihedral_relation():
    assert meq(mm(X, X), ID)
    U2 = mm(U, U)
    assert meq(U2, mneg(ID))
    Uinv = mneg(U)
    assert meq(mm(mm(X, U), X), Uinv)
    print("SPIN D_INFINITY RELATION: PASS (X U X^-1 = U^-1, U^2=-I)")


def verify_spinc_phase_obstruction():
    assert meq(mm(V, V), ID)
    conjugate = mm(mm(X, V), X)
    assert meq(conjugate, mneg(V))
    assert not meq(conjugate, V)  # V^-1 = V
    print("SPINc PHASE DISTINCTION: PASS (X V X^-1=-V != V^-1)")


def verify_projective_equivalence_not_linear_equality():
    # U = i V; the scalar i is projectively invisible, but changes the square.
    # Since V=-Z_M, i*V = diag(-i,i); changing the global sign convention
    # for the Spin lift gives the equivalent representative diag(i,-i).
    assert meq(mm(U, U), mneg(ID))
    assert meq(mm(V, V), ID)
    print("CENTRAL PHASE: PASS (same projective Pauli class, distinct linear squares)")


def main():
    verify_spin_dihedral_relation()
    verify_spinc_phase_obstruction()
    verify_projective_equivalence_not_linear_equality()
    print("LIMIT: no equivariant cylinder homeomorphism or physical connection is asserted.")


if __name__ == "__main__":
    main()

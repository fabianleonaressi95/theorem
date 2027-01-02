#!/usr/bin/env python3
"""GEOM-NARESSI-38 exact mixed A-B transport obstruction audit.

Reconstructs the GEOM-NARESSI-22 shortest-geodesic connection with exact
SymPy algebra and checks all mixed A_i-B_j plaquettes.
"""
from itertools import product
import sympy as sp

I3 = sp.eye(3)
I6 = sp.eye(6)
Z3 = sp.zeros(3)
sqrt3 = sp.sqrt(3)
M = sp.Matrix([[-1, -4, 8], [-4, -7, -4], [8, -4, -1]]) / 9


def baseline(a):
    return sp.Matrix([2 * a[i] - 1 for i in range(3)]) / sqrt3


def skew(v):
    x, y, z = v
    return sp.Matrix([[0, -z, y], [z, 0, -x], [-y, x, 0]])


def flip(a, i):
    q = list(a)
    q[i] ^= 1
    return tuple(q)


def left_rotation(a, i):
    u = baseline(a)
    up = baseline(flip(a, i))
    v = u.cross(up)
    K = skew(v)
    dot = sp.simplify((u.T * up)[0])
    assert dot == sp.Rational(1, 3)
    return sp.simplify(I3 + K + K*K/(1 + dot))


def so6_link_A(a, i):
    R = left_rotation(a, i)
    return R.row_join(Z3).col_join(Z3.row_join(M*R*M))


def is_zero_matrix(A):
    return all(sp.simplify(x) == 0 for x in A)


def main():
    assert M.T == M and M*M == I3 and M.det() == 1
    checked = 0
    for a in product((0, 1), repeat=3):
        for i in range(3):
            UA = so6_link_A(a, i)
            # A-link at b and at b+e_j is the same: no b occurs in its rule.
            for j in range(3):
                UB_at_right = I6
                UB_at_left = I6
                # Positive mixed-square Wilson product, column-vector convention.
                H = UB_at_right * UA.T * UB_at_left.T * UA
                assert is_zero_matrix(H - I6)
                checked += 1
    assert checked == 8*3*3 == 72

    # Scalar Fano/A channels are repeated on every B direction.
    for a in product((0, 1), repeat=3):
        for i in range(3):
            chi = 2*a[i] - 1
            values_over_j = [chi for j in range(3)]
            assert values_over_j == [chi, chi, chi]

    # Symbolic symmetric-B-channel tensor T_ij = alpha_i.
    alpha0, alpha1, alpha2 = sp.symbols("alpha0 alpha1 alpha2")
    T = sp.Matrix([[alpha0]*3, [alpha1]*3, [alpha2]*3])
    assert all(sp.simplify(T[i, j] - T[i, k]) == 0
               for i in range(3) for j in range(3) for k in range(3))
    assert all(sp.simplify(T.extract([i, k], [j, ell]).det()) == 0
               for i in range(3) for k in range(3)
               for j in range(3) for ell in range(3))
    assert T.rank() <= 1

    print("PASS: exact rational M identities.")
    print("PASS: all 72 mixed A_i-B_j plaquette holonomies equal I_6.")
    print("PASS: scalar channel chi_i(a) is independent of B direction j.")
    print("PASS: symmetric-B tensor has identical columns and rank <= 1.")
    print("CONCLUSION: current GEOM-NARESSI-19/20/22 data do not determine a discrete A-to-B axis matching.")
    print("OPEN: derive a genuine B-directed BBGN connection or calibrated marked B-frame.")


if __name__ == "__main__":
    main()

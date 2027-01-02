#!/usr/bin/env python3
"""Exact rational audit for GEOM-NARESSI-06O.

Checks the square-perimeter PL parametrization, its reflection law,
the induced cylinder boundary correspondence, and the PR2013 logical
D_infinity matrix representation.
"""
from fractions import Fraction as F


def p(q):
    """Square perimeter point; q is arclength modulo 4."""
    q = q % 4
    if 0 <= q <= 1:
        return (q, F(0))
    if 1 <= q <= 2:
        return (F(1), q - 1)
    if 2 <= q <= 3:
        return (3 - q, F(1))
    return (F(0), 4 - q)


def cylinder_map(s, t):
    """F(s,t)=(p(4t),s), with t normalized modulo one."""
    return (p(4*t), s)


def swap(xy):
    return (xy[1], xy[0])


def verify_perimeter_homeomorphism():
    # Four closed unit edges, traversed once with matching endpoints.
    assert p(F(0)) == (F(0), F(0))
    assert p(F(1)) == (F(1), F(0))
    assert p(F(2)) == (F(1), F(1))
    assert p(F(3)) == (F(0), F(1))
    assert p(F(4)) == p(F(0))
    # On each side the parametrization is affine and injective; adjacent
    # sides meet only at their common endpoint.
    assert p(F(1, 2)) == (F(1, 2), F(0))
    assert p(F(3, 2)) == (F(1), F(1, 2))
    assert p(F(5, 2)) == (F(1, 2), F(1))
    assert p(F(7, 2)) == (F(0), F(1, 2))
    print("SQUARE PERIMETER PL HOMEOMORPHISM: PASS")


def verify_reflection_intertwining():
    # Both sides of p(-q)=swap(p(q)) are piecewise affine on each
    # interval [k,k+1]. Checking all interval endpoints certifies the
    # affine identity on every interval.
    for q in map(F, range(5)):
        assert p(-q) == swap(p(q))
    # Additional exact interior checks catch parametrization mistakes.
    for n in range(1, 64):
        q = F(n, 16)
        assert p(-q) == swap(p(q))
    print("REFLECTION LAW p(-q)=swap(p(q)): PASS")


def verify_cylinder_boundary_correspondence():
    # The two cut banks map to the two square perimeters surrounding
    # the removed faces x3=0 and x3=1.
    for t in (F(0), F(1, 7), F(1, 2), F(6, 7)):
        lower = cylinder_map(F(0), t)
        upper = cylinder_map(F(1), t)
        assert lower[1] == 0
        assert upper[1] == 1
        assert lower[0] == upper[0]
    print("CUT BANKS <-> REMOVED-FACE BOUNDARIES: PASS")


# Gaussian integers a+i*b for the exact logical matrices.
Z0 = (0, 0)
ONE = (1, 0)
I = (0, 1)


def gmul(a, b):
    return (a[0]*b[0] - a[1]*b[1], a[0]*b[1] + a[1]*b[0])


def gadd(a, b):
    return (a[0]+b[0], a[1]+b[1])


def mprod(A, B):
    return tuple(tuple(gadd(gmul(A[i][0], B[0][j]),
                            gmul(A[i][1], B[1][j]))
                       for j in range(2)) for i in range(2))


def mneg(A):
    return tuple(tuple((-x[0], -x[1]) for x in row) for row in A)


def verify_logical_dihedral_representation():
    ID = ((ONE, Z0), (Z0, ONE))
    X = ((Z0, (-1, 0)), ((-1, 0), Z0))  # X_M=-sigma_x
    U = (((0, -1), Z0), (Z0, I))        # i Z_M=diag(-i,i)
    assert mprod(X, X) == ID
    assert mprod(U, U) == mneg(ID)
    assert mprod(mprod(X, U), X) == mneg(U)
    print("LOGICAL D_INFINITY REPRESENTATION: PASS")


def main():
    verify_perimeter_homeomorphism()
    verify_reflection_intertwining()
    verify_cylinder_boundary_correspondence()
    verify_logical_dihedral_representation()
    print("LIMIT: no physical derivation of X_M or BGN/Q6 connection is asserted.")


if __name__ == "__main__":
    main()

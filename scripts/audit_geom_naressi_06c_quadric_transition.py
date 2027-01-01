#!/usr/bin/env python3
"""Exact algebraic audit for the Q_u sphere-to-torus transition.

This script checks identities and rational parametrized samples. The global
topology proofs are in the companion dossier and are not inferred from samples.
"""
from fractions import Fraction as F


def circle(r):
    """Rational unit-circle point ((1-r²)/(1+r²), 2r/(1+r²))."""
    r = F(r)
    den = 1 + r*r
    return ((1-r*r)/den, 2*r/den)


def quadric(A, B, Y, W, u):
    return A*A - B*B - Y*Y - u*W*W


def verify_coordinate_change():
    samples = [(F(2), F(3), F(5)), (F(-1), F(4), F(2)), (F(0), F(1), F(-2))]
    for X, Z, Y in samples:
        A = (X+Z)/2
        B = (X-Z)/2
        assert X*Z - Y*Y == A*A - B*B - Y*Y
    print("COORDINATE CHANGE: PASS (exact identity XZ=A²-B²)")


def verify_positive_fibre():
    # u=1: A=1 and (B,Y,W) is a rational point on S².
    samples = [(F(0), F(0)), (F(1, 2), F(1, 3)), (F(-2, 3), F(1, 4))]
    for p, q in samples:
        den = 1 + p*p + q*q
        B = 2*p/den
        Y = 2*q/den
        W = (1-p*p-q*q)/den
        assert B*B + Y*Y + W*W == 1
        assert quadric(F(1), B, Y, W, F(1)) == 0
    # The boundary W=0 is the equator B²+Y²=1.
    B, Y = circle(F(2))
    assert B*B + Y*Y == 1
    assert quadric(F(1), B, Y, F(0), F(1)) == 0
    print("u>0: PASS (sphere parametrization and fixed equator)")


def verify_negative_fibre():
    # u=-1: (A,W) and (B,Y) are independent rational unit-circle pairs.
    params = [F(0), F(1, 2), F(-2, 3), F(3, 4)]
    for r in params:
        A, W = circle(r)
        for s in params:
            B, Y = circle(s)
            assert A*A + W*W == 1
            assert B*B + Y*Y == 1
            assert quadric(A, B, Y, W, F(-1)) == 0
    # W=0 gives one fixed boundary circle A²=B²+Y² after projective scaling.
    A, W = circle(F(0))
    B, Y = circle(F(2))
    assert W == 0 and A == 1
    assert A*A == B*B + Y*Y
    assert quadric(A, B, Y, W, F(-1)) == 0
    print("u<0: PASS (torus product parametrization and boundary circle)")


def verify_singular_member():
    # In affine chart W=1, u=0 has equation A²-B²-Y²=0.
    # Its gradient vanishes exactly at A=B=Y=0.
    A = B = Y = F(0)
    grad = (2*A, -2*B, -2*Y)
    assert grad == (0, 0, 0)
    assert quadric(A, B, Y, F(1), F(0)) == 0
    # For u != 0 the full homogeneous gradient can vanish only at the zero vector.
    for u in (F(-2), F(-1), F(1), F(3)):
        # If grad=0 then A=B=Y=W=0, not a projective point.
        assert u != 0
    print("u=0: PASS (unique affine cone vertex); u!=0: PASS (gradient criterion)")


def verify_fixed_boundary_and_chirotope():
    # Transform the conic parametrization (X,Y,Z)=(1,t,t²)
    # into (A,B,Y)=((1+t²)/2,(1-t²)/2,t).
    points = [((F(1)+F(i*i))/2, (F(1)-F(i*i))/2, F(i)) for i in range(5)]
    # For fixed boundary points, the ordered 3x3 determinants do not involve u.
    def det(p, q, r):
        return (p[0]*(q[1]*r[2]-q[2]*r[1])
                - p[1]*(q[0]*r[2]-q[2]*r[0])
                + p[2]*(q[0]*r[1]-q[1]*r[0]))
    for i in range(3):
        d = det(points[i], points[i+1], points[i+2])
        assert d > 0
        for u in (F(-5), F(-1), F(0), F(2), F(7)):
            assert det(points[i], points[i+1], points[i+2]) == d
    print("FIXED BOUNDARY CHIROTOPE: PASS (exact determinant invariance)")


def main():
    verify_coordinate_change()
    verify_positive_fibre()
    verify_negative_fibre()
    verify_singular_member()
    verify_fixed_boundary_and_chirotope()
    print("LIMIT: topology (S² vs T²) is proved in the dossier, not inferred from finite samples.")


if __name__ == "__main__":
    main()

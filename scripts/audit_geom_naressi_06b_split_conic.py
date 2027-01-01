#!/usr/bin/env python3
"""Exact rational incidence audit for the split real lift of XZ-Y^2=0."""
from fractions import Fraction as F


def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1],
            a[2]*b[0]-a[0]*b[2],
            a[0]*b[1]-a[1]*b[0])


def det3(a, b, c):
    return a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0]) + a[2]*(b[0]*c[1]-b[1]*c[0])


def conic_point(t):
    return (F(1), t, t*t)


def chord(s, t):
    # Cross product of (1,s,s^2) and (1,t,t^2), rescaled projectively.
    return (s*t, -(s+t), F(1))


def tangent(t):
    # Gradient of XZ-Y^2 at (1,t,t^2).
    return (t*t, -2*t, F(1))


def verify_split_lift():
    # For every nonzero (s,t), v=(s^2,st,t^2) is nonzero and satisfies F=0.
    samples = [(F(1), F(0)), (F(1), F(2)), (F(2), F(-3)), (F(0), F(1))]
    for s, t in samples:
        v = (s*s, s*t, t*t)
        assert any(v)
        assert v[0]*v[2] - v[1]*v[1] == 0
        assert all(z >= 0 for z in (v[0], v[2]))
        vm = tuple(-z for z in v)
        assert all(z <= 0 for z in (vm[0], vm[2]))
        assert v != vm
    print("SPLIT CONIC LIFT: PASS (two disjoint antipodal branches)")


def verify_pascal():
    ts = [F(i) for i in range(6)]
    sides = [chord(ts[i], ts[(i+1) % 6]) for i in range(6)]
    p1 = cross(sides[0], sides[3])
    p2 = cross(sides[1], sides[4])
    p3 = cross(sides[2], sides[5])
    assert det3(p1, p2, p3) == 0
    print("PASCAL: PASS (exact rational collinearity determinant = 0)")


def verify_brianchon():
    ts = [F(i) for i in range(6)]
    tangents = [tangent(t) for t in ts]
    vertices = [cross(tangents[i], tangents[(i+1) % 6]) for i in range(6)]
    diagonals = [cross(vertices[i], vertices[i+3]) for i in range(3)]
    assert det3(diagonals[0], diagonals[1], diagonals[2]) == 0
    print("BRIANCHON: PASS (exact rational concurrency determinant = 0)")



def verify_sheet_exchange_and_chirotope():
    ts = [F(i) for i in range(6)]
    plus = [conic_point(t) for t in ts]
    minus = [tuple(-x for x in v) for v in plus]

    # Global sheet exchange leaves every chord line unchanged.
    for i in range(6):
        for j in range(i+1, 6):
            assert cross(plus[i], plus[j]) == cross(minus[i], minus[j])

    # But every ordered triple determinant changes sign.
    for i in range(6):
        for j in range(i+1, 6):
            for k in range(j+1, 6):
                d_plus = det3(plus[i], plus[j], plus[k])
                d_minus = det3(minus[i], minus[j], minus[k])
                assert d_plus != 0
                assert d_minus == -d_plus
                assert d_plus > 0
    print("SHEET EXCHANGE: PASS (Pascal chords unchanged; chirotope reverses)")


def verify_fixed_boundary():
    # Q_u|_{W=0} = XZ-Y^2 for all u: the u coefficient is -W^2 = 0.
    for u in (F(-7), F(0), F(1), F(13)):
        X, Y, Z, W = F(2), F(3), F(5), F(0)
        value = X*Z - Y*Y - u*W*W
        assert value == X*Z-Y*Y
    print("FIXED QUADRIC BOUNDARY: PASS (exact rational identity)")


def main():
    verify_split_lift()
    verify_pascal()
    verify_brianchon()
    verify_sheet_exchange_and_chirotope()
    verify_fixed_boundary()
    print("NOTE: exact finite certificates; general Pascal/Brianchon statements use their classical theorems.")
    print("NOTE: signs of derived intersection/concurrency lifts remain OPEN.")


if __name__ == "__main__":
    main()

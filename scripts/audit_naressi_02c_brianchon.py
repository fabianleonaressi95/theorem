#!/usr/bin/env python3
"""Exact symbolic audit for GEOM-NARESSI-02C (Brianchon duality).

Requires SymPy. Uses exact rational coefficients; no floating point.
"""
import sympy as sp


def chord(a, b):
    return sp.Matrix([a * b, -(a + b), sp.Integer(1)])


def tangent(a):
    return sp.Matrix([a**2, -2 * a, sp.Integer(1)])


def vertex(a, b):
    # Intersection of tangent(a) and tangent(b), up to a nonzero scalar.
    return sp.Matrix([2, a + b, 2 * a * b])


def main():
    t1, t2, t3, t4, t5, t6 = sp.symbols("t1 t2 t3 t4 t5 t6")

    # Pascal points: intersections of opposite sides of the inscribed hexagon.
    p1 = chord(t1, t2).cross(chord(t4, t5))
    p2 = chord(t2, t3).cross(chord(t5, t6))
    p3 = chord(t3, t4).cross(chord(t6, t1))

    # Brianchon vertices and principal diagonals of the circumscribed hexagon.
    v1, v2 = vertex(t1, t2), vertex(t2, t3)
    v3, v4 = vertex(t3, t4), vertex(t4, t5)
    v5, v6 = vertex(t5, t6), vertex(t6, t1)
    d1 = v1.cross(v4)
    d2 = v2.cross(v5)
    d3 = v3.cross(v6)

    M = sp.Matrix([
        [0, 0, sp.Rational(1, 2)],
        [0, -1, 0],
        [sp.Rational(1, 2), 0, 0],
    ])

    # Each principal diagonal is the polar of the corresponding Pascal point.
    for diagonal, pascal_point in ((d1, p1), (d2, p2), (d3, p3)):
        assert all(sp.expand(x) == 0 for x in diagonal.cross(M * pascal_point))

    # Three line coefficient vectors are linearly dependent: concurrency.
    diagonal_matrix = sp.Matrix.vstack(d1.T, d2.T, d3.T)
    brianchon_determinant = sp.factor(diagonal_matrix.det())
    assert brianchon_determinant == 0, brianchon_determinant

    # Tangency check: tangent(a) contains A(a)=[1:a:a^2].
    for a in (t1, t2, t3, t4, t5, t6):
        assert sp.expand((tangent(a).T * sp.Matrix([1, a, a**2]))[0]) == 0

    print("GEOM-NARESSI-02C: PASS")
    print("polar/diagonal proportionality: exact")
    print("det(d1,d2,d3) =", brianchon_determinant)
    print("Brianchon concurrency certificate: exact zero polynomial")


    # Homogeneous boundary audit: place the first parameter at infinity [0:1]
    # and keep the other five parameters generic and finite.
    def hchord(s, t, u, v):
        return sp.Matrix([t * v, -(s * v + t * u), s * u])

    def htangent(s, t):
        return sp.Matrix([t**2, -2 * s * t, s**2])

    def hvertex(s, t, u, v):
        return sp.Matrix([2 * s * u, s * v + t * u, 2 * t * v])

    S = [sp.Integer(0), sp.Integer(1), sp.Integer(1),
         sp.Integer(1), sp.Integer(1), sp.Integer(1)]
    T = [sp.Integer(1), t2, t3, t4, t5, t6]

    hp1 = hchord(S[0], T[0], S[1], T[1]).cross(
        hchord(S[3], T[3], S[4], T[4]))
    hp2 = hchord(S[1], T[1], S[2], T[2]).cross(
        hchord(S[4], T[4], S[5], T[5]))
    hp3 = hchord(S[2], T[2], S[3], T[3]).cross(
        hchord(S[5], T[5], S[0], T[0]))

    hv = [
        hvertex(S[i], T[i], S[(i + 1) % 6], T[(i + 1) % 6])
        for i in range(6)
    ]
    hd = [
        hv[0].cross(hv[3]),
        hv[1].cross(hv[4]),
        hv[2].cross(hv[5]),
    ]
    for diagonal, pascal_point in zip(hd, (hp1, hp2, hp3)):
        assert all(sp.expand(x) == 0
                   for x in diagonal.cross(M * pascal_point))
    homogeneous_det = sp.factor(
        sp.Matrix.vstack(hd[0].T, hd[1].T, hd[2].T).det())
    assert homogeneous_det == 0, homogeneous_det

    for s, t in zip(S, T):
        point = sp.Matrix([s**2, s * t, t**2])
        assert sp.expand((htangent(s, t).T * point)[0]) == 0

    print("homogeneous boundary case [0:1]: exact PASS")


if __name__ == "__main__":
    main()

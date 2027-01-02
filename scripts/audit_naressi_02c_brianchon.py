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


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact symbolic certificate for GEOM-NARESSI-02B (Pascal).

Requires SymPy. No floating point arithmetic is used.
"""
import sympy as sp


def chord(u, v):
    """Homogeneous line coefficients for the chord A(u)A(v)."""
    return sp.Matrix([u * v, -(u + v), sp.Integer(1)])


def intersection(line_a, line_b):
    """Homogeneous point from the cross product of two line rows."""
    return line_a.cross(line_b)


def main():
    t1, t2, t3, t4, t5, t6 = sp.symbols("t1 t2 t3 t4 t5 t6")
    p1 = intersection(chord(t1, t2), chord(t4, t5))
    p2 = intersection(chord(t2, t3), chord(t5, t6))
    p3 = intersection(chord(t3, t4), chord(t6, t1))

    matrix = sp.Matrix.vstack(p1.T, p2.T, p3.T)
    determinant = sp.expand(matrix.det())

    assert determinant == 0, f"Pascal determinant is not zero: {determinant}"
    assert all(any(component != 0 for component in point) for point in (p1, p2, p3))

    print("GEOM-NARESSI-02B: PASS")
    print("field: Z[t1,t2,t3,t4,t5,t6] (exact symbolic polynomial ring)")
    print("P1 =", tuple(sp.expand(x) for x in p1))
    print("P2 =", tuple(sp.expand(x) for x in p2))
    print("P3 =", tuple(sp.expand(x) for x in p3))
    print("det(P1,P2,P3) =", determinant)
    print("certificate: exact zero polynomial")


if __name__ == "__main__":
    main()

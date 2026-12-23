#!/usr/bin/env python3
"""Exact symbolic audit of Desargues' theorem in P^2(K).

No floating-point arithmetic is used. SymPy expands the determinant as a
polynomial over ZZ and checks that it is identically zero.
"""
from __future__ import annotations

import sympy as sp


def cross(left: sp.Matrix, right: sp.Matrix) -> sp.Matrix:
    return left.cross(right)


def desargues_determinant():
    a, b, u, up, c, d, v, vp, e, f, w, wp = sp.symbols(
        "a b u up c d v vp e f w wp"
    )
    A = sp.Matrix([a, b, u])
    Ap = sp.Matrix([a, b, up])
    B = sp.Matrix([c, d, v])
    Bp = sp.Matrix([c, d, vp])
    C = sp.Matrix([e, f, w])
    Cp = sp.Matrix([e, f, wp])

    # Homogeneous representatives of AB ∩ A'B', AC ∩ A'C', BC ∩ B'C'.
    X = cross(cross(A, B), cross(Ap, Bp))
    Y = cross(cross(A, C), cross(Ap, Cp))
    Z = cross(cross(B, C), cross(Bp, Cp))
    return sp.factor(sp.det(sp.Matrix.hstack(X, Y, Z)))


def exact_rational_specialization() -> bool:
    # A rational instance checked with exact integer arithmetic.
    A = sp.Matrix([1, 0, 1])
    Ap = sp.Matrix([1, 0, 2])
    B = sp.Matrix([0, 1, 1])
    Bp = sp.Matrix([0, 1, 3])
    C = sp.Matrix([1, 1, 1])
    Cp = sp.Matrix([1, 1, 4])
    X = cross(cross(A, B), cross(Ap, Bp))
    Y = cross(cross(A, C), cross(Ap, Cp))
    Z = cross(cross(B, C), cross(Bp, Cp))
    return sp.det(sp.Matrix.hstack(X, Y, Z)) == 0


def main() -> None:
    determinant = desargues_determinant()
    if determinant != 0:
        raise AssertionError(f"Desargues determinant is not zero: {determinant}")
    if not exact_rational_specialization():
        raise AssertionError("Exact rational specialization failed")
    print("PASS: symbolic determinant is identically zero over ZZ")
    print("PASS: exact rational specialization is collinear")


if __name__ == "__main__":
    main()

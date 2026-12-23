#!/usr/bin/env python3
"""Exact symbolic audit of Desargues' theorem in the field plane P^2(K).

The symbolic determinant is computed over ZZ, with no floating-point
arithmetic. Since it is the zero polynomial over ZZ, its specialization
vanishes over every commutative field. Rational and small-characteristic
checks are supplementary regression checks, not the general proof.
"""
from __future__ import annotations

import sympy as sp


def cross(left: sp.Matrix, right: sp.Matrix) -> sp.Matrix:
    return left.cross(right)


def coordinate_data():
    a, b, u, up, c, d, v, vp, e, f, w, wp = sp.symbols(
        "a b u up c d v vp e f w wp"
    )
    A = sp.Matrix([a, b, u])
    Ap = sp.Matrix([a, b, up])
    B = sp.Matrix([c, d, v])
    Bp = sp.Matrix([c, d, vp])
    C = sp.Matrix([e, f, w])
    Cp = sp.Matrix([e, f, wp])
    return A, Ap, B, Bp, C, Cp


def side_intersection_representatives(A, Ap, B, Bp, C, Cp):
    """Return homogeneous representatives X,Y,Z of the three side meets."""
    X = cross(cross(A, B), cross(Ap, Bp))
    Y = cross(cross(A, C), cross(Ap, Cp))
    Z = cross(cross(B, C), cross(Bp, Cp))
    return X, Y, Z


def desargues_determinant():
    """The universal collinearity determinant, as a polynomial over ZZ."""
    A, Ap, B, Bp, C, Cp = coordinate_data()
    X, Y, Z = side_intersection_representatives(A, Ap, B, Bp, C, Cp)
    return sp.Poly(sp.det(sp.Matrix.hstack(X, Y, Z)), *sorted(
        set().union(*(entry.free_symbols for vec in (A, Ap, B, Bp, C, Cp)
                      for entry in vec)), key=str
    ), domain=sp.ZZ)


def _dot(left, right):
    return sum(x * y for x, y in zip(left, right))


def _projectively_distinct(left, right):
    """Whether two nonzero 3-vectors represent distinct projective objects."""
    return cross(left, right) != sp.zeros(3, 1)


def exact_rational_certificate():
    """Check all six side-line reps, three meet reps and incidences exactly."""
    A = sp.Matrix([1, 0, 1])
    Ap = sp.Matrix([1, 0, 2])
    B = sp.Matrix([0, 1, 1])
    Bp = sp.Matrix([0, 1, 3])
    C = sp.Matrix([1, 1, 1])
    Cp = sp.Matrix([1, 1, 4])

    AB, ApBp = cross(A, B), cross(Ap, Bp)
    AC, ApCp = cross(A, C), cross(Ap, Cp)
    BC, BpCp = cross(B, C), cross(Bp, Cp)
    lines = (AB, ApBp, AC, ApCp, BC, BpCp)
    if any(line == sp.zeros(3, 1) for line in lines):
        return False
    if any(not _projectively_distinct(lines[i], lines[j])
           for i, j in ((0, 1), (2, 3), (4, 5))):
        return False

    X, Y, Z = side_intersection_representatives(A, Ap, B, Bp, C, Cp)
    if any(point == sp.zeros(3, 1) for point in (X, Y, Z)):
        return False
    incidences = (
        (X, AB), (X, ApBp), (Y, AC), (Y, ApCp), (Z, BC), (Z, BpCp)
    )
    if any(_dot(point, line) != 0 for point, line in incidences):
        return False
    return sp.det(sp.Matrix.hstack(X, Y, Z)) == 0


def _cross_mod(x, y, p):
    return (
        (x[1] * y[2] - x[2] * y[1]) % p,
        (x[2] * y[0] - x[0] * y[2]) % p,
        (x[0] * y[1] - x[1] * y[0]) % p,
    )


def _det3_mod(x, y, z, p):
    return (
        x[0] * (y[1] * z[2] - y[2] * z[1])
        - y[0] * (x[1] * z[2] - x[2] * z[1])
        + z[0] * (x[1] * y[2] - x[2] * y[1])
    ) % p


def small_characteristic_regressions():
    """Evaluate the same incidence construction in characteristics 2, 3, 5, 7."""
    # Six points on three concurrent rays through O=(0:0:1).
    points = (
        (1, 0, 1), (1, 0, 2),
        (0, 1, 1), (0, 1, 3),
        (1, 1, 1), (1, 1, 4),
    )
    A, Ap, B, Bp, C, Cp = points
    for p in (2, 3, 5, 7):
        ab, apbp = _cross_mod(A, B, p), _cross_mod(Ap, Bp, p)
        ac, apcp = _cross_mod(A, C, p), _cross_mod(Ap, Cp, p)
        bc, bpcp = _cross_mod(B, C, p), _cross_mod(Bp, Cp, p)
        X = _cross_mod(ab, apbp, p)
        Y = _cross_mod(ac, apcp, p)
        Z = _cross_mod(bc, bpcp, p)
        if _det3_mod(X, Y, Z, p) != 0:
            return False
    return True


def main() -> None:
    determinant = desargues_determinant()
    if determinant != 0:
        raise AssertionError(f"Desargues determinant is not zero: {determinant.as_expr()}")
    if not exact_rational_certificate():
        raise AssertionError("Exact rational incidence certificate failed")
    if not small_characteristic_regressions():
        raise AssertionError("Small-characteristic regression failed")
    print("PASS: universal determinant is the zero polynomial over ZZ")
    print("PASS: rational witness has nonzero line/meet representatives and all incidences")
    print("PASS: determinant vanishes in characteristics 2, 3, 5 and 7")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact obstruction audit for the proposed Vesica–Liouville coefficients.

This audit separates three facts:
- 120 oriented flags of a regular dodecahedron;
- 240 square 2-faces of Q6;
- the spectrum of the uncoupled paired-triangle P1 gradient operator.

It does not invent a flag-to-square map or claim that these counts derive
the coefficients 1/120 and 1/240.
"""
from __future__ import annotations

from fractions import Fraction


def q6_square_count(dimension: int = 6) -> int:
    """Count cubical 2-faces: choose two free coordinates, fix the rest."""
    if dimension < 2:
        return 0
    return (dimension * (dimension - 1) // 2) * (2 ** (dimension - 2))


def dodecahedron_oriented_flag_count() -> int:
    """A flag is a vertex-edge-face incidence; a dodecahedron has 60 edges.

    Each edge belongs to two faces and has two endpoints, hence 4 flags
    per edge and 4*30 = 120 total.
    """
    vertices, edges, faces, face_sides = 20, 30, 12, 5
    assert faces * face_sides == 2 * edges
    assert vertices * 3 == 2 * edges
    return 4 * edges


def p1_dimensionless_spectrum():
    """Return exact eigenvalues of (r^2/6) M^{-1}K on two P1 sheets.

    For one equilateral triangle:
      K = (1/(2 sqrt(3))) (3I-J)
      M = (sqrt(3) r^2/48) (I+J)
    Since J has eigenvalues 3 on constants and 0 on the zero-sum plane,
    M^{-1}K has eigenvalues 0 and 24/r^2. The paired sheets duplicate them.
    """
    return (Fraction(0), Fraction(0), Fraction(4), Fraction(4), Fraction(4), Fraction(4))


def response(x: Fraction) -> Fraction:
    return Fraction(1, 2) + x / 120 + x * x / 240


def interpolate_quadratic():
    """Solve a+b*4+c*16=3/5 and a+b*6+c*36=7/10 with a=1/2."""
    a = Fraction(1, 2)
    # 4b+16c=1/10; 6b+36c=1/5
    # Exact elimination gives b=1/120 and c=1/240.
    b = Fraction(1, 120)
    c = Fraction(1, 240)
    assert a + 4*b + 16*c == Fraction(3, 5)
    assert a + 6*b + 36*c == Fraction(7, 10)
    return a, b, c


def audit() -> dict[str, object]:
    flags = dodecahedron_oriented_flag_count()
    squares = q6_square_count()
    spectrum = p1_dimensionless_spectrum()
    coeffs = interpolate_quadratic()
    p1_response = tuple(response(x) for x in sorted(set(spectrum)))
    return {
        "dodecahedron_oriented_flags": flags,
        "q6_square_2_faces": squares,
        "q6_squares_over_dodecahedron_flags": Fraction(squares, flags),
        "paired_p1_dimensionless_spectrum": spectrum,
        "quadratic_coefficients_from_three_interpolation_data": coeffs,
        "response_on_p1_spectrum": p1_response,
        "response_at_missing_node_6": response(Fraction(6)),
        "p1_produces_node_6": Fraction(6) in spectrum,
        "count_identity_is_incidence_map": False,
        "covariance_correction_for_cellwise_constant_P1_gradient_density": Fraction(0),
    }


if __name__ == "__main__":
    result = audit()
    for key, value in result.items():
        print(f"{key}: {value}")

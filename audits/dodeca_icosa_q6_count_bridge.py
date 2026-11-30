"""Exact count-level audit for the dodecahedron/icosahedron/Q6 bridge.

This deliberately does not pretend that equal cardinalities define a geometric map.
Run: python -m unittest tests.test_dodeca_icosa_q6_count_bridge
"""
from fractions import Fraction
from math import comb


def platonic_flag_counts():
    # A flag v < e < face has 2 choices of endpoint and 2 incident faces per edge.
    dodecahedron_edges = 30
    icosahedron_edges = 30
    return 4 * dodecahedron_edges, 4 * icosahedron_edges


def q6_square_count():
    return comb(6, 2) * (2 ** 4)


def interpolate_quadratic():
    # Unique degree <= 2 polynomial through (0,1/2), (4,3/5), (6,7/10).
    a = Fraction(1, 2)
    b = Fraction(1, 120)
    c = Fraction(1, 240)
    assert a + 4*b + 16*c == Fraction(3, 5)
    assert a + 6*b + 36*c == Fraction(7, 10)
    return a, b, c


def evaluate(coefficients, x):
    a, b, c = coefficients
    return a + b*x + c*x*x


def count_level_rewrite():
    dodeca_flags, icosa_flags = platonic_flag_counts()
    squares = q6_square_count()
    a, b, c = interpolate_quadratic()
    return {
        "dodecahedron_flags": dodeca_flags,
        "icosahedron_flags": icosa_flags,
        "q6_squares": squares,
        "two_sheet_count_matches": 2 * dodeca_flags == squares,
        "coefficients": (a, b, c),
        "rewrite_matches_counts": b == Fraction(1, dodeca_flags)
        and c == Fraction(1, squares),
        "spectral_values": tuple(evaluate((a, b, c), x) for x in (0, 4, 6)),
        "geometric_map_proved": False,
    }


if __name__ == "__main__":
    print(count_level_rewrite())

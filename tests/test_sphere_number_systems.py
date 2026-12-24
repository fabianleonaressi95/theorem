from fractions import Fraction

from scripts.sphere_number_systems import (
    abs_p_rational,
    rational_two_sphere_section,
    ultrametric_check,
    vp_rational,
)


def test_two_unit_spheres_at_unit_separation_have_exact_circle():
    s = rational_two_sphere_section(Fraction(1), Fraction(1), Fraction(1))
    assert s.axial_offset == Fraction(1, 2)
    assert s.radius_squared == Fraction(3, 4)
    assert s.kind == "circle"


def test_external_tangency_and_disjointness_are_distinguished():
    tangent = rational_two_sphere_section(Fraction(1), Fraction(1), Fraction(2))
    disjoint = rational_two_sphere_section(Fraction(1), Fraction(1), Fraction(3))
    assert tangent.kind == "tangent"
    assert disjoint.kind == "empty"


def test_p_adic_valuation_and_absolute_value():
    assert vp_rational(Fraction(12, 25), 5) == -2
    assert abs_p_rational(Fraction(12, 25), 5) == 25


def test_ultrametric_inequality_for_rational_samples():
    samples = [Fraction(a, b) for a in range(-4, 5) for b in range(1, 5)]
    for p in (2, 3, 5, 7):
        for x in samples:
            for y in samples:
                assert ultrametric_check(x, y, p)

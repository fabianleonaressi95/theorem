from fractions import Fraction

from scripts.audit_vesica_liouville_coefficient_origin import (
    audit,
    dodecahedron_oriented_flag_count,
    interpolate_quadratic,
    p1_dimensionless_spectrum,
    q6_square_count,
    response,
)


def test_dodecahedron_flag_and_q6_square_counts_are_exact():
    assert dodecahedron_oriented_flag_count() == 120
    assert q6_square_count() == 240
    assert q6_square_count() == 2 * dodecahedron_oriented_flag_count()


def test_interpolant_coefficients_are_exact_but_only_interpolation_data():
    assert interpolate_quadratic() == (
        Fraction(1, 2), Fraction(1, 120), Fraction(1, 240)
    )
    assert response(Fraction(0)) == Fraction(1, 2)
    assert response(Fraction(4)) == Fraction(3, 5)
    assert response(Fraction(6)) == Fraction(7, 10)


def test_uncoupled_vesica_p1_operator_does_not_generate_six():
    assert p1_dimensionless_spectrum() == (
        Fraction(0), Fraction(0), Fraction(4), Fraction(4), Fraction(4), Fraction(4)
    )
    assert Fraction(6) not in p1_dimensionless_spectrum()
    # The response is therefore only sampled at 1/2 and 3/5.
    assert response(Fraction(4)) == Fraction(3, 5)


def test_covariance_term_vanishes_for_cellwise_constant_p1_gradient_density():
    result = audit()
    assert result["covariance_correction_for_cellwise_constant_P1_gradient_density"] == 0


def test_count_coincidence_is_not_misreported_as_a_map():
    result = audit()
    assert result["q6_squares_over_dodecahedron_flags"] == 2
    assert result["count_identity_is_incidence_map"] is False

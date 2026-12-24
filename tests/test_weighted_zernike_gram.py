from fractions import Fraction as Q

from research.audits.audit_weighted_zernike_gram import (
    audit_gram_selection_rule,
    audit_gram_symmetry,
    audit_closed_form_moments,
    gram_block,
)


def test_weighted_radial_moments_are_exact():
    assert audit_closed_form_moments(40) == 41


def test_weighted_gram_is_symmetric():
    assert audit_gram_symmetry(12) > 0


def test_angular_selection_rule():
    assert audit_gram_selection_rule() > 0


def test_lowest_m_zero_block_exact_coefficients():
    degrees, matrix = gram_block(0, 2)
    assert degrees == [0, 2]
    assert matrix == [
        [(Q(1), Q(0)), (Q(-3), Q(4))],
        [(Q(-3), Q(4)), (Q(17), Q(-24))],
    ]

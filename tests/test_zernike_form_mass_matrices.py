from fractions import Fraction as Q

from research.audits.audit_zernike_form_mass_matrices import (
    audit_hodge_star_oneforms,
    audit_oneform_orthogonality,
    audit_twoform_symmetry,
    oneform_mass_entry,
    twoform_radial_pair,
)


def test_oneform_mass_is_flat_and_orthogonal():
    assert audit_oneform_orthogonality(12) > 0
    assert oneform_mass_entry("du", 0, 0, "du", 0, 0) == Q(1, 2)
    assert oneform_mass_entry("du", 0, 0, "dv", 0, 0) == 0


def test_twoform_mass_is_exact_and_symmetric():
    assert audit_twoform_symmetry(12) > 0
    assert twoform_radial_pair(0, 0, 0, 0) == Q(7, 24)


def test_oneform_hodge_star():
    assert audit_hodge_star_oneforms() == 4

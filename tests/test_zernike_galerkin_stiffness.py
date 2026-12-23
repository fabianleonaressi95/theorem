from fractions import Fraction as Q

from research.audits.audit_zernike_galerkin_stiffness import (
    audit_angular_selection_rule,
    audit_constant_kernel,
    audit_stiffness_symmetry,
    mass_block,
    stiffness_block,
)


def test_stiffness_exact_symmetry():
    assert audit_stiffness_symmetry(12) > 0


def test_stiffness_angular_selection_rule():
    assert audit_angular_selection_rule() > 0


def test_constant_is_in_neumann_kernel():
    assert audit_constant_kernel() > 0


def test_axisymmetric_stiffness_block():
    degrees, matrix = stiffness_block(0, 2)
    assert degrees == [0, 2]
    assert matrix == [[Q(0), Q(0)], [Q(0), Q(4)]]


def test_axisymmetric_mass_block():
    degrees, matrix = mass_block(0, 2)
    assert degrees == [0, 2]
    assert matrix == [
        [(Q(1), Q(0)), (Q(-3), Q(4))],
        [(Q(-3), Q(4)), (Q(17), Q(-24))],
    ]

from scripts.audit_geom_naressi_25_mobius_logical_holonomy import (
    I2, MINUS_I2, Z, X, classify_involution, conjugate,
)


def test_all_three_z2_involution_classes():
    assert classify_involution(I2) == "plus_identity"
    assert classify_involution(MINUS_I2) == "minus_identity"
    assert classify_involution(Z) == "mixed_eigenspaces"


def test_scalar_nontrivial_line_holonomy_is_global_phase():
    assert conjugate(MINUS_I2, X) == X
    assert conjugate(MINUS_I2, Z) == Z


def test_non_scalar_involution_changes_one_pauli_axis():
    assert conjugate(Z, X) == ((0, -1), (-1, 0))
    assert conjugate(Z, Z) == Z

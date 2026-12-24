from research.audits.audit_zernike_polynomial_derham import (
    audit_complex,
    audit_mass_symmetry,
    audit_weak_adjoint_shapes,
    d0_matrix,
    d1_matrix,
    matmul,
)


def test_polynomial_de_rham_complex_exact():
    assert audit_complex(6) == 5


def test_metric_mass_symmetry():
    assert audit_mass_symmetry(4) > 0


def test_weak_adjoint_pairings_have_expected_shapes():
    assert audit_weak_adjoint_shapes(4) > 0


def test_smallest_nontrivial_complex_dimensions_and_chain_identity():
    _, one, d0 = d0_matrix(2)
    source, two, d1 = d1_matrix(2)
    assert len(d0[0]) == 6
    assert len(one) == 6
    assert len(source) == 6
    assert len(two) == 1
    assert matmul(d1, d0) == [[0]*6]

from research.audits.audit_zernike_global_hodge import (
    audit_global_hodge_n2, exact_global_hodge,
)
from research.audits.audit_zernike_hodge_laplacians import (
    ZERO, mmul, mtranspose, assert_matrix_equal,
)


def test_global_hodge_mass_pullbacks_and_adjoint_identities():
    assert audit_global_hodge_n2() == 16


def test_global_hodge_operators_are_mass_weighted_symmetric():
    masses, _, laps = exact_global_hodge(2)
    for mass, lap in zip(masses, laps):
        assert_matrix_equal(mmul(mass, lap), mtranspose(mmul(mass, lap)))


def test_global_constant_area_form_is_harmonic():
    _, (_, d1star), (_, _, l2) = exact_global_hodge(2)
    area = [[1], [1]]
    assert all(x == ZERO for row in mmul(d1star, area) for x in row)
    assert all(x == ZERO for row in mmul(l2, area) for x in row)

from research.audits.audit_stereographic_zernike_hodge import (
    audit_hodge_star_one_forms,
    audit_laplace_prefactor,
    audit_pullback_metric,
)


def test_exact_stereographic_pullback_metric():
    assert audit_pullback_metric() == 5


def test_spherical_laplace_beltrami_conformal_factor():
    assert audit_laplace_prefactor() == 4


def test_hodge_star_on_one_forms_is_conformally_invariant():
    assert audit_hodge_star_one_forms() == 1

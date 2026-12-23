from research.audits.audit_zeckendorf_zernike_leibniz_hodge import (
    audit_hodge_triangle,
    audit_leibniz,
    audit_mode_bijection,
    audit_radial_orthogonality,
    audit_zeckendorf,
    mode_from_rank,
    rank_from_mode,
)


def test_zeckendorf_round_trips():
    assert audit_zeckendorf(500) == 500


def test_zernike_mode_rank_is_bijective():
    assert audit_mode_bijection(24) == 325
    for n in range(10):
        for m in range(-n, n + 1, 2):
            assert mode_from_rank(rank_from_mode(n, m)) == (n, m)


def test_exact_radial_orthogonality():
    assert audit_radial_orthogonality(12) > 0


def test_exact_leibniz_rule():
    assert audit_leibniz() > 0


def test_filled_triangle_cochain_hodge_sanity():
    assert audit_hodge_triangle() == (2, 1, 1)

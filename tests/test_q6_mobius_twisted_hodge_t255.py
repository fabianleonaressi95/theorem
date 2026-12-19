from scripts.audits.q6_mobius_twisted_hodge_t255 import (
    _charpoly_integer_matrix,
    _expected_sector_polynomials,
    _sector_laplacian,
    _twisted_incidence,
    _matmul,
    _transpose,
    audit,
)


def test_twisted_incidence_has_nontrivial_sign_holonomy():
    d = _twisted_incidence()
    assert d[0][1] == 1
    assert d[10][11] == 1
    assert d[11][0] == -1
    assert all(d[i][i] == -1 for i in range(12))


def test_twisted_hodge_laplacian_is_exact_and_invertible():
    d = _twisted_incidence()
    delta0 = _matmul(_transpose(d), d)
    delta1 = _matmul(d, _transpose(d))
    assert delta0 == delta1 == _sector_laplacian(-1)
    assert _charpoly_integer_matrix(delta0)[0] == 4


def test_deck_even_and_odd_characteristic_polynomials():
    expected_periodic, expected_twisted = _expected_sector_polynomials()
    assert _charpoly_integer_matrix(_sector_laplacian(+1)) == expected_periodic
    assert _charpoly_integer_matrix(_sector_laplacian(-1)) == expected_twisted
    assert expected_periodic[0] == 0
    assert expected_twisted[0] == 4


def test_t255_full_exact_audit_and_scope():
    result = audit()
    assert result["cover"]["deck_sector_dimensions"] == {"even": 12, "odd": 12}
    assert result["twisted_cochain_complex"]["H0_dimension"] == 0
    assert result["twisted_cochain_complex"]["H1_dimension"] == 0
    assert result["sector_spectra"]["deck_even_periodic"]["numeric_eigenvalues"][0] == 0.0
    assert result["scope"]["extension_to_full_B6_order_complex"] == "OPEN"
    assert result["scope"]["frolov_thorne_or_kerr_spectral_identification"] == "OPEN"

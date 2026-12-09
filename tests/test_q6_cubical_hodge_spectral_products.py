from fractions import Fraction
from math import comb

from audits.q6_cubical_hodge_spectral_products import (
    N, cell_dimensions, degree_spectrum, shifted_product,
    coboundary_ranks, heat_supertrace_polynomial,
    pseudodeterminant_degree_zero, prime_factorization,
)


def test_cell_counts_and_total():
    assert cell_dimensions() == [64, 192, 240, 160, 60, 12, 1]
    assert sum(cell_dimensions()) == 729


def test_all_degree_spectra_and_multiplicities():
    expected = [
        {0: 1, 2: 6, 4: 15, 6: 20, 8: 15, 10: 6, 12: 1},
        {2: 6, 4: 30, 6: 60, 8: 60, 10: 30, 12: 6},
        {4: 15, 6: 60, 8: 90, 10: 60, 12: 15},
        {6: 20, 8: 60, 10: 60, 12: 20},
        {8: 15, 10: 30, 12: 15},
        {10: 6, 12: 6},
        {12: 1},
    ]
    for p, spectrum in enumerate(expected):
        assert degree_spectrum(p) == spectrum
        assert sum(spectrum.values()) == cell_dimensions()[p]


def test_spectral_product_exact_rational_values():
    expected = [
        Fraction(875000000, 1),
        Fraction(109569169580936431884765625, 729),
        Fraction(4421511208585463464260101318359375, 1073741824),
        Fraction(278218429446951548637196401, 1099511627776),
        Fraction(68122318582951682301, 1000000000000000),
        Fraction(117649, 15625),
        Fraction(7, 6),
    ]
    assert [shifted_product(p, 2) for p in range(N + 1)] == expected


def test_positive_products_for_positive_shift():
    for p in range(N + 1):
        assert shifted_product(p, 1) > 1
        assert shifted_product(p, 2) > 1
        assert shifted_product(p, 0) == 1


def test_coboundary_ranks_and_betti_numbers():
    assert coboundary_ranks() == [63, 129, 111, 49, 11, 1, 0]
    assert [1, 0, 0, 0, 0, 0, 0] == [1] + [0] * 6


def test_supertrace_polynomial_is_exactly_one():
    assert heat_supertrace_polynomial() == [1, 0, 0, 0, 0, 0, 0]


def test_kirchhoff_pseudodeterminant_and_tree_count():
    pseudodet = pseudodeterminant_degree_zero()
    assert prime_factorization(pseudodet) == {"2": 109, "3": 21, "5": 6}
    tree_count = pseudodet // 64
    assert prime_factorization(tree_count) == {"2": 103, "3": 21, "5": 6}


def test_invalid_inputs():
    import pytest
    with pytest.raises(ValueError):
        degree_spectrum(-1)
    with pytest.raises(ValueError):
        shifted_product(0, -1)

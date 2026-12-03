from fractions import Fraction
import pytest

from audits.psu_antitwin_q6_sheet_coupling import (
    N, degree_spectrum, shifted_product_plus, shifted_product_minus,
    sector_spectrum, supertrace_polynomial_coefficients,
)


def test_two_sector_spectra_and_dimensions():
    expected_dims = [64, 192, 240, 160, 60, 12, 1]
    for p, dim in enumerate(expected_dims):
        plus = sector_spectrum(p)
        minus = sector_spectrum(p, kappa=1, antisymmetric=True)
        assert sum(plus.values()) == dim
        assert sum(minus.values()) == dim
        assert set(minus) == {lam + 2 for lam in plus}


def test_exact_plus_products_at_a2():
    expected = [
        Fraction(875000000, 1),
        Fraction(109569169580936431884765625, 729),
        Fraction(4421511208585463464260101318359375, 1073741824),
        Fraction(278218429446951548637196401, 1099511627776),
        Fraction(68122318582951682301, 1000000000000000),
        Fraction(117649, 15625),
        Fraction(7, 6),
    ]
    assert [shifted_product_plus(p) for p in range(N + 1)] == expected


def test_exact_minus_products_at_a2_kappa1():
    expected = [
        Fraction(52521875, 8),
        Fraction(139662717676432916098329, 262144),
        Fraction(1535432119932096786013254413087536474981655949,
                 30517578125000000000000000),
        Fraction(6676079717550944929176811092546946072576,
                 9094947017729282379150390625),
        Fraction(5097655355238390956032, 437893890380859375),
        Fraction(4096, 729),
        Fraction(8, 7),
    ]
    assert [shifted_product_minus(p) for p in range(N + 1)] == expected


def test_products_are_strictly_greater_than_one():
    for p in range(N + 1):
        assert shifted_product_plus(p, a=1) > 1
        assert shifted_product_minus(p, a=1, kappa=1) > 1


def test_supertrace_polynomial_is_exactly_one_per_sheet():
    assert supertrace_polynomial_coefficients() == [1, 0, 0, 0, 0, 0, 0]


def test_only_antisymmetric_harmonic_mode_is_lifted():
    assert sector_spectrum(0, kappa=1, antisymmetric=True)[2] == 1
    assert sector_spectrum(0, kappa=1, antisymmetric=True)[0] == 0
    assert sector_spectrum(0, kappa=1, antisymmetric=False)[0] == 1


def test_invalid_inputs():
    with pytest.raises(ValueError):
        degree_spectrum(-1)
    with pytest.raises(ValueError):
        shifted_product_minus(0, kappa=0)

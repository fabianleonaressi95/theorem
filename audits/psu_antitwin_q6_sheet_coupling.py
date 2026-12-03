#!/usr/bin/env python3
"""Exact audit of a two-sheet PSU/Anti-Twin coupling over cubical Q6."""
from __future__ import annotations

from fractions import Fraction
from math import comb
import json

N = 6


def degree_spectrum(p: int, n: int = N) -> dict[int, int]:
    if not 0 <= p <= n:
        raise ValueError("degree outside cubical complex")
    return {
        2 * (p + j): comb(n, p) * comb(n - p, j)
        for j in range(n - p + 1)
    }


def shifted_product_plus(p: int, a: int = 2, n: int = N) -> Fraction:
    if a < 0:
        raise ValueError("a must be nonnegative")
    out = Fraction(1)
    for lam, mult in degree_spectrum(p, n).items():
        if lam > 0:
            out *= Fraction(lam + a, lam) ** mult
    return out


def shifted_product_minus(
    p: int, a: int = 2, kappa: int = 1, n: int = N
) -> Fraction:
    if a < 0 or kappa <= 0:
        raise ValueError("a must be nonnegative and kappa positive")
    out = Fraction(1)
    for lam, mult in degree_spectrum(p, n).items():
        out *= Fraction(lam + 2 * kappa + a, lam + 2 * kappa) ** mult
    return out


def sector_spectrum(p: int, kappa: int = 1, antisymmetric: bool = False):
    shift = 2 * kappa if antisymmetric else 0
    return {lam + shift: mult for lam, mult in degree_spectrum(p).items()}


def supertrace_polynomial_coefficients(n: int = N) -> list[int]:
    """Coefficients of sum_p (-1)^p C(n,p) x^p (1+x)^(n-p)."""
    coeff = [0] * (n + 1)
    for p in range(n + 1):
        sign = -1 if p % 2 else 1
        for j in range(n - p + 1):
            coeff[p + j] += sign * comb(n, p) * comb(n - p, j)
    return coeff


def audit() -> dict:
    spectra = [degree_spectrum(p) for p in range(N + 1)]
    plus = [shifted_product_plus(p) for p in range(N + 1)]
    minus = [shifted_product_minus(p) for p in range(N + 1)]
    return {
        "cell_dimensions": [sum(s.values()) for s in spectra],
        "plus_spectra": [
            {str(k): v for k, v in sector_spectrum(p).items()}
            for p in range(N + 1)
        ],
        "minus_spectra_kappa_1": [
            {str(k): v for k, v in sector_spectrum(p, 1, True).items()}
            for p in range(N + 1)
        ],
        "P_plus_a2": [
            {"numerator": x.numerator, "denominator": x.denominator}
            for x in plus
        ],
        "P_minus_a2_kappa1": [
            {"numerator": x.numerator, "denominator": x.denominator}
            for x in minus
        ],
        "supertrace_polynomial_coefficients": supertrace_polynomial_coefficients(),
        "coupled_supertrace_formula": "1 + exp(-2*kappa*t)",
        "uncoupled_betti_numbers_each_sheet": [1, 0, 0, 0, 0, 0, 0],
        "coupled_kernel_dimension_for_kappa_positive": 1,
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2))

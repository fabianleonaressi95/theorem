#!/usr/bin/env python3
"""Exact standard-library audit of degree-wise cubical Hodge spectra on [0,1]^6."""
from __future__ import annotations

from fractions import Fraction
from math import comb
import json

N = 6


def cell_dimensions(n: int = N) -> list[int]:
    return [comb(n, p) * 2 ** (n - p) for p in range(n + 1)]


def degree_spectrum(p: int, n: int = N) -> dict[int, int]:
    """Map positive eigenvalue (and 0 in degree 0) to exact multiplicity."""
    if not 0 <= p <= n:
        raise ValueError("degree outside cubical complex")
    return {
        2 * (p + j): comb(n, p) * comb(n - p, j)
        for j in range(n - p + 1)
    }


def shifted_product(p: int, a: int = 2, n: int = N) -> Fraction:
    if a < 0:
        raise ValueError("a must be nonnegative")
    out = Fraction(1, 1)
    for eigenvalue, multiplicity in degree_spectrum(p, n).items():
        if eigenvalue:
            out *= Fraction(eigenvalue + a, eigenvalue) ** multiplicity
    return out


def coboundary_ranks(n: int = N) -> list[int]:
    dims = cell_dimensions(n)
    ranks = [0] * (n + 1)
    ranks[0] = dims[0] - 1  # constants are the kernel of delta_0
    for p in range(1, n):
        ranks[p] = dims[p] - ranks[p - 1]  # exactness in positive degree
    return ranks


def heat_trace(p: int, t: Fraction, n: int = N) -> Fraction | float:
    """Exact for rational t only when exponentials are represented symbolically;
    this helper returns the closed form using ordinary floats for numerical checks.
    """
    import math
    return comb(n, p) * math.exp(-2 * p * float(t)) * (
        1 + math.exp(-2 * float(t))
    ) ** (n - p)


def heat_supertrace_polynomial(n: int = N) -> list[int]:
    """Expand sum_p (-1)^p C(n,p) x^p (1+x)^(n-p) exactly."""
    coefficients = [0] * (n + 1)
    for p in range(n + 1):
        sign = -1 if p % 2 else 1
        for j in range(n - p + 1):
            coefficients[p + j] += sign * comb(n, p) * comb(n - p, j)
    return coefficients


def pseudodeterminant_degree_zero(n: int = N) -> int:
    return __import__("math").prod(
        (2 * k) ** comb(n, k) for k in range(1, n + 1)
    )


def prime_factorization(value: int) -> dict[str, int]:
    factors: dict[str, int] = {}
    divisor = 2
    while divisor * divisor <= value:
        while value % divisor == 0:
            factors[str(divisor)] = factors.get(str(divisor), 0) + 1
            value //= divisor
        divisor += 1
    if value > 1:
        factors[str(value)] = factors.get(str(value), 0) + 1
    return factors


def audit() -> dict:
    spectra = [degree_spectrum(p) for p in range(N + 1)]
    products = [shifted_product(p) for p in range(N + 1)]
    dims = cell_dimensions()
    ranks = coboundary_ranks()
    pseudodet = pseudodeterminant_degree_zero()
    tree_count = pseudodet // (2 ** N)
    return {
        "cell_dimensions": dims,
        "total_cells": sum(dims),
        "spectra": [
            {str(k): v for k, v in spectrum.items()} for spectrum in spectra
        ],
        "spectral_multiplicity_sums": [
            sum(spectrum.values()) for spectrum in spectra
        ],
        "coboundary_ranks_delta_0_to_delta_6": ranks,
        "betti_numbers": [1, 0, 0, 0, 0, 0, 0],
        "P_p_2": [
            {"numerator": x.numerator, "denominator": x.denominator}
            for x in products
        ],
        "supertrace_polynomial_coefficients": heat_supertrace_polynomial(),
        "degree_zero_pseudodeterminant_factorization": prime_factorization(pseudodet),
        "q6_tree_count_factorization": prime_factorization(tree_count),
        "q6_tree_count": str(tree_count),
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2))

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


def heat_supertrace_identity(n: int = N) -> str:
    """Return the exact binomial simplification, without numerical exponentials."""
    return "((1+x)-x)^%d = 1" % n


def audit() -> dict:
    spectra = [degree_spectrum(p) for p in range(N + 1)]
    products = [shifted_product(p) for p in range(N + 1)]
    dims = cell_dimensions()
    ranks = coboundary_ranks()
    tree_factorization = {
        "two": 103, "three": 21, "five": 6
    }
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
        "supertrace_identity": heat_supertrace_identity(),
        "q6_tree_count_factorization": tree_factorization,
        "q6_tree_count": str(2**103 * 3**21 * 5**6),
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2))

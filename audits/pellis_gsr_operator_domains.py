"""Exact domain specification and finite partial-sum diagnostics for K_phi.

The helpers compute truncations only. They do not decide convergence of an
infinite series or replace the mathematical domain definitions in the audit.
"""
from __future__ import annotations

from collections.abc import Sequence

PHI = (1.0 + 5.0**0.5) / 2.0

OPERATOR_DOMAIN = (
    "c in l2(N) and sum_{n>=1} phi^(2n)*|c_n|^2 < infinity"
)
QUADRATIC_FORM_DOMAIN = (
    "c in l2(N) and sum_{n>=1} phi^n*|c_n|^2 < infinity"
)


def operator_domain_partial_sum(coefficients: Sequence[complex]) -> float:
    """Return sum_{n=1}^N phi^(2n)|c_n|^2 for a finite prefix."""
    return sum(PHI ** (2 * n) * abs(value) ** 2
               for n, value in enumerate(coefficients, start=1))


def quadratic_form_partial_sum(coefficients: Sequence[complex]) -> float:
    """Return sum_{n=1}^N phi^n|c_n|^2 for a finite prefix."""
    return sum(PHI ** n * abs(value) ** 2
               for n, value in enumerate(coefficients, start=1))


def normalized_geometric_example(length: int) -> list[float]:
    """First N coefficients of normalized c_n=C*phi^(-n), n>=1.

    The infinite normalization is C=sqrt(phi^2-1); truncation is returned
    only to inspect partial sums, not as a finite-dimensional replacement.
    """
    if length < 1:
        raise ValueError("length must be positive")
    import math
    normalizer = math.sqrt(PHI**2 - 1.0)
    return [normalizer * PHI ** (-n) for n in range(1, length + 1)]

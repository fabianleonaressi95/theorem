#!/usr/bin/env python3
"""Exact audit for the affine triangular-cubic lattice identities.

Uses integer arithmetic only. Run:
    python3 audits/triangular_cubic_lattice_audit.py
"""
from __future__ import annotations

from fractions import Fraction


def triangular(m: int) -> int:
    if m < 0:
        raise ValueError("triangular index must be non-negative")
    return m * (m + 1) // 2


def increment(a: int, b: int, n: int) -> int:
    return triangular(a * n + b)


def cumulative_closed(a: int, b: int, n: int) -> int:
    numerator = (
        a * a * n * (n - 1) * (2 * n - 1)
        + 3 * a * (2 * b + 1) * n * (n - 1)
        + 6 * b * (b + 1) * n
    )
    assert numerator % 12 == 0
    return numerator // 12


def cumulative_sum(a: int, b: int, n: int) -> int:
    return sum(increment(a, b, k) for k in range(n))


def forward_difference(values: list[int]) -> list[int]:
    return [right - left for left, right in zip(values, values[1:])]


def audit() -> None:
    cases = 0
    for a in range(1, 11):
        for b in range(0, 11):
            values = [cumulative_closed(a, b, n) for n in range(37)]
            for n in range(36):
                assert cumulative_closed(a, b, n) == cumulative_sum(a, b, n)
                assert values[n + 1] - values[n] == increment(a, b, n)
                cases += 1

            d1 = forward_difference(values)
            d2 = forward_difference(d1)
            d3 = forward_difference(d2)
            assert all(value == a * a for value in d3)

    # Special case: V1'(n) = T_(4n+1), and the cumulative sum is W_(4,1).
    for n in range(36):
        derivative_polynomial = 8 * n * n + 6 * n + 1
        assert derivative_polynomial == (2 * n + 1) * (4 * n + 1)
        assert derivative_polynomial == triangular(4 * n + 1)
        assert derivative_polynomial % 2 == 1
        assert cumulative_closed(4, 1, n) == cumulative_sum(4, 1, n)

    # The lattice quadratic form Q(x,y)=xy/2 has
    # H=[[0,1/2],[1/2,0]]. For d=(a,a), d^T H d=a^2.
    for a in range(1, 11):
        d_h_d = a * Fraction(a, 2) + a * Fraction(a, 2)
        assert d_h_d == a * a

    assert triangular(17) == 153
    assert 541 - 100 == 21**2
    assert 1301 - 212 == 33**2
    assert 66 * 7 == 22 * 21  # equivalent to 66/21 = 22/7
    assert 4 * 36525 == 1461 * 100  # exact integer check of 4 * 365.25

    print(f"PASS: {cases} affine triangular cumulative values checked")
    print("PASS: third forward difference equals a^2 for a=1..10, b=0..10")
    print("PASS: special case q(n)=T_(4n+1)=(2n+1)(4n+1)")
    print("PASS: quadratic-lattice invariant d^T H d=a^2")
    print("PASS: auxiliary arithmetic observations checked (not interpreted as a common code)")


if __name__ == "__main__":
    audit()

#!/usr/bin/env python3
"""Exact combinatorics for degree-five splines on the type-A5 braid fan.

The braid fan is the smooth fan whose rays are indexed by nonempty proper
subsets F of [6], with cones indexed by chains. Its Stanley--Reisner ring
has monomial basis indexed by positive-exponent chains of total degree 5.
"""
from __future__ import annotations

from itertools import combinations
from math import factorial, prod


def compositions(n: int, k: int):
    """Ordered compositions of n into k positive parts, lexicographic."""
    if k == 1:
        yield (n,)
        return
    for first in range(1, n - k + 2):
        for tail in compositions(n - first, k - 1):
            yield (first,) + tail


def multinomial(parts: tuple[int, ...]) -> int:
    return factorial(sum(parts)) // prod(factorial(x) for x in parts)


def degree_five_orbit_data():
    """Return all S_6 orbit labels (exponents, ordered block sizes).

    A chain F_1 < ... < F_k determines the ordered nonempty blocks
    F_1, F_2\F_1, ..., [6]\F_k. S_6-orbits are classified by the
    composition of 6 giving these block sizes, together with the positive
    exponents on the chain summing to 5.
    """
    data = []
    for k in range(1, 6):
        for exponents in compositions(5, k):
            for block_sizes in compositions(6, k + 1):
                data.append((exponents, block_sizes))
    return data


def degree_five_monomial_count() -> int:
    """Count all degree-five Stanley--Reisner monomials."""
    return sum(
        multinomial(block_sizes)
        for _, block_sizes in degree_five_orbit_data()
    )


def main() -> None:
    data = degree_five_orbit_data()
    assert len(data) == 126
    assert degree_five_monomial_count() == 19502
    assert len(set(data)) == len(data)
    print("degree=5")
    print("S6_invariant_orbit_basis_dimension=126")
    print("full_Stanley_Reisner_monomial_basis_dimension=19502")
    print("orbit_size_sum=19502")


if __name__ == "__main__":
    main()

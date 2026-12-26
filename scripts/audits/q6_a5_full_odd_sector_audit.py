#!/usr/bin/env python3
"""Exact character obstruction on the full Q6 antipodal-odd sector.

A5 acts on five coordinate labels and fixes the sixth. The antipodal
translation j=(1,...,1) is fixed. The odd Walsh characters are the affine
hyperplane of covectors a with a(j)=1 (32 characters).

For a coordinate permutation g, an invariant covector is constant on cycles.
The script counts invariant odd covectors exactly by enumerating unions of
cycles, then computes inner products with the two 3D A5 characters using
phi + phi' = 1. No floating point is used.
"""
from itertools import product

# Representatives in S5: identity, double transposition, 3-cycle, 5-cycle.
# Append the fixed sixth coordinate. Entries are cycle lengths.
CLASSES = {
    "1A": (1, 1, 1, 1, 1, 1),
    "2A": (2, 2, 1, 1),
    "3A": (3, 1, 1, 1),
    "5A": (5, 1),
}
CLASS_SIZES = {"1A": 1, "2A": 15, "3A": 20, "5A": 12}


def odd_fixed_covectors(cycles):
    """Count unions of coordinate cycles of odd total size."""
    count = 0
    for choices in product((0, 1), repeat=len(cycles)):
        evaluation_on_j = sum(c for c, chosen in zip(cycles, choices) if chosen) % 2
        if evaluation_on_j == 1:
            count += 1
    return count


def main():
    fixed = {name: odd_fixed_covectors(cycles)
             for name, cycles in CLASSES.items()}
    assert fixed == {"1A": 32, "2A": 8, "3A": 8, "5A": 2}

    # Character of either 3D irreducible on classes 1A,2A,3A,5A,5B:
    # (3,-1,0,phi,phi'), with phi+phi'=1.
    # Since the two 5-cycle classes have equal fixed-point count 2,
    # their combined contribution uses phi+phi'=1.
    numerator = (
        CLASS_SIZES["1A"] * fixed["1A"] * 3
        + CLASS_SIZES["2A"] * fixed["2A"] * (-1)
        + CLASS_SIZES["3A"] * fixed["3A"] * 0
        + 2 * CLASS_SIZES["5A"] * fixed["5A"] * 1
    )
    assert numerator == 0
    multiplicity = numerator // 60
    assert multiplicity == 0

    print("PASS: fixed odd-character counts by A5 class:", fixed)
    print("PASS: inner-product numerator for 3 and 3' =", numerator)
    print("PASS: multiplicity of each 3D irreducible in the full odd sector = 0")
    print("CONCLUSION: no A5-equivariant map from 3 or 3' into this 32D odd module.")


if __name__ == "__main__":
    main()

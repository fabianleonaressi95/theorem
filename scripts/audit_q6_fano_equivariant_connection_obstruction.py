#!/usr/bin/env python3
"""Exact character audit for Hom_GL(3,2)(V, wedge^2 V) = 0.

V is the six-dimensional augmentation module on the seven nonzero vectors
of F_2^3. Everything is computed with integer bit operations.
"""
from __future__ import annotations

import itertools
import json
from collections import Counter


def apply(rows: tuple[int, int, int], v: int) -> int:
    """Apply a binary matrix encoded by three row bitmasks to v in 1..7."""
    out = 0
    for i, row in enumerate(rows):
        bit = (row & v).bit_count() & 1
        out |= bit << i
    return out


def enumerate_gl32():
    for rows in itertools.product(range(8), repeat=3):
        images = [apply(rows, v) for v in range(1, 8)]
        if len(set(images)) == 7 and 0 not in images:
            yield rows, images


def run():
    triples = Counter()
    count = 0
    for _rows, images in enumerate_gl32():
        count += 1
        # The seven nonzero vectors are encoded by integers 1,...,7.
        chi = sum(images[v - 1] == v for v in range(1, 8)) - 1
        chi_g2 = sum(
            images[images[v - 1] - 1] == v
            for v in range(1, 8)
        ) - 1
        chi_wedge2 = (chi * chi - chi_g2) // 2
        triples[(chi, chi_g2, chi_wedge2)] += 1

    expected = {
        (6, 6, 15): 1,
        (2, 6, -1): 21,
        (-1, -1, 1): 48,
        (0, 2, -1): 42,
        (0, 0, 0): 56,
    }
    numerator = sum(
        multiplicity * chi * chi_wedge2
        for (chi, _chi_g2, chi_wedge2), multiplicity in triples.items()
    )
    result = {
        "group_order": count,
        "character_triples": {
            ",".join(map(str, key)): value
            for key, value in sorted(triples.items())
        },
        "expected_distribution_matches": dict(triples) == expected,
        "inner_product_numerator": numerator,
        "hom_dimension": numerator // count,
        "arithmetic_exact": True,
    }
    assert count == 168
    assert dict(triples) == expected
    assert numerator == 0
    assert result["hom_dimension"] == 0
    return result


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))

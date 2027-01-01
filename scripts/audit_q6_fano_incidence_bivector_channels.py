#!/usr/bin/env python3
"""Exact character audit for the full Fano incidence module W (dimension 14).

Computes dim Hom_GL(3,2)(W, wedge^2 W) and its V6/V8 contributions.
Only integer and finite-field arithmetic is used.
"""
from __future__ import annotations

import itertools
import json
from collections import Counter


def apply(rows: tuple[int, int, int], v: int) -> int:
    out = 0
    for i, row in enumerate(rows):
        out |= (((row & v).bit_count() & 1) << i)
    return out


def enumerate_gl32():
    for rows in itertools.product(range(8), repeat=3):
        images = [apply(rows, v) for v in range(1, 8)]
        if len(set(images)) == 7:
            yield rows, {v: images[v - 1] for v in range(1, 8)}


def fano_lines():
    lines = set()
    for a, b in itertools.combinations(range(1, 8), 2):
        lines.add(frozenset((a, b, a ^ b)))
    return tuple(sorted(lines, key=lambda L: tuple(sorted(L))))


LINES = fano_lines()


def character_w(g):
    total = 0
    for line in LINES:
        image_line = frozenset(g[p] for p in line)
        if image_line == line:
            fixed_on_line = sum(g[p] == p for p in line)
            total += fixed_on_line - 1
    return total


def inner_product(a, b):
    assert len(a) == len(b) == 168
    numerator = sum(x * y for x, y in zip(a, b))
    assert numerator % 168 == 0
    return numerator // 168, numerator


def run():
    rows_data = []
    chi6_values, chi8_values, wedge_values = [], [], []
    count = 0
    for _rows, g in enumerate_gl32():
        count += 1
        g2 = {p: g[g[p]] for p in range(1, 8)}
        chi6 = sum(g[p] == p for p in range(1, 8)) - 1
        character = character_w(g)
        character_g2 = character_w(g2)
        chi8 = character - chi6
        chi_wedge = (character * character - character_g2) // 2
        chi6_values.append(chi6)
        chi8_values.append(chi8)
        wedge_values.append(chi_wedge)
        rows_data.append((chi6, chi8, chi_wedge))

    distribution = Counter(rows_data)
    expected = {
        (6, 8, 91): 1,
        (2, 0, -5): 21,
        (-1, 1, 0): 48,
        (0, 0, -1): 42,
        (0, -1, 1): 56,
    }
    norm6, norm6_num = inner_product(chi6_values, chi6_values)
    norm8, norm8_num = inner_product(chi8_values, chi8_values)
    orth68, orth68_num = inner_product(chi6_values, chi8_values)
    mult6, mult6_num = inner_product(chi6_values, wedge_values)
    mult8, mult8_num = inner_product(chi8_values, wedge_values)
    # Frobenius-Schur indicators distinguish real, complex, and quaternionic type.
    fs6_num = 0
    fs8_num = 0
    for _rows, g in enumerate_gl32():
        g2 = {p: g[g[p]] for p in range(1, 8)}
        a2 = sum(g2[p] == p for p in range(1, 8)) - 1
        b2 = character_w(g2) - a2
        fs6_num += a2
        fs8_num += b2
    assert fs6_num % 168 == fs8_num % 168 == 0
    fs6, fs8 = fs6_num // 168, fs8_num // 168

    result = {
        "group_order": count,
        "fano_line_count": len(LINES),
        "incidence_module_dimension": 14,
        "v6_dimension": 6,
        "v8_dimension": 8,
        "wedge2_w_dimension": 91,
        "character_distribution": {
            ",".join(map(str, key)): value
            for key, value in sorted(distribution.items())
        },
        "expected_distribution_matches": dict(distribution) == expected,
        "v6_character_norm": norm6,
        "v8_character_norm": norm8,
        "v6_v8_inner_product": orth68,
        "v6_frobenius_schur_indicator": fs6,
        "v8_frobenius_schur_indicator": fs8,
        "v6_multiplicity_in_wedge2_w": mult6,
        "v8_multiplicity_in_wedge2_w": mult8,
        "hom_w_to_wedge2_w_dimension": mult6 + mult8,
        "exact_numerators": {
            "v6_norm": norm6_num,
            "v8_norm": norm8_num,
            "v6_v8": orth68_num,
            "v6_wedge2w": mult6_num,
            "v8_wedge2w": mult8_num,
        },
        "arithmetic_exact": True,
    }
    assert count == 168
    assert len(LINES) == 7
    assert dict(distribution) == expected
    assert (norm6, norm8, orth68) == (1, 1, 0)
    assert (fs6, fs8) == (1, 1)
    assert (mult6, mult8) == (2, 4)
    assert result["hom_w_to_wedge2_w_dimension"] == 6
    return result


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))

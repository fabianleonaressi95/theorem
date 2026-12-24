#!/usr/bin/env python3
"""Exact affine-flat audit for Dürer's magic square and its Q6 extension.

All arithmetic on bit vectors is over GF(2); magic-square sums are ordinary
integer sums.  Standard library only.
"""
from __future__ import annotations

from itertools import combinations
from typing import Iterable


DURER = (
    (16, 3, 2, 13),
    (5, 10, 11, 8),
    (9, 6, 7, 12),
    (4, 15, 14, 1),
)


def parity(x: int) -> int:
    return x.bit_count() & 1


def durer_label(i: int, j: int, k: int, ell: int) -> int:
    """Sudbery's affine-binary labelling, returning the original 1..16."""
    a = j ^ k ^ ell ^ 1
    b = i ^ k ^ ell ^ 1
    # Reconstructed from the displayed 4x4 array. The last two output
    # coordinates are the reverse of the natural (k, ell) order.
    c = i ^ j ^ k ^ 1
    d = i ^ j ^ ell ^ 1
    return 8 * a + 4 * b + 2 * c + d + 1


def even_dim_label(x: int, n: int) -> int:
    """Generalize Sudbery's map: y_i = XOR_{j != i} x_j XOR 1."""
    if n % 2:
        raise ValueError("the I+J bit transform used here is invertible for even n")
    y = 0
    total = parity(x)
    for i in range(n):
        bit = total ^ ((x >> i) & 1) ^ 1
        y |= bit << i
    return y + 1


def span2(u: int, v: int) -> tuple[int, int, int, int]:
    if not u or not v or u == v:
        raise ValueError("u and v must be distinct nonzero vectors")
    return tuple(sorted((0, u, v, u ^ v)))


def two_dimensional_subspaces(n: int) -> set[tuple[int, int, int, int]]:
    out = set()
    for u, v in combinations(range(1, 1 << n), 2):
        out.add(span2(u, v))
    return out


def affine_cosets(direction: Iterable[int], n: int):
    direction = tuple(direction)
    seen: set[int] = set()
    for x in range(1 << n):
        if x in seen:
            continue
        coset = tuple(sorted(x ^ v for v in direction))
        seen.update(coset)
        yield coset


def transformed_bit_varies(direction: tuple[int, ...], n: int, bit: int) -> bool:
    """Whether output bit y_bit changes along at least one direction vector."""
    return any(
        (parity(v) ^ ((v >> bit) & 1)) != 0
        for v in direction
    )


def good_directions(n: int) -> list[tuple[int, int, int, int]]:
    return [
        s for s in two_dimensional_subspaces(n)
        if all(transformed_bit_varies(s, n, bit) for bit in range(n))
    ]


def affine_magic_flat_sums(n: int) -> list[int]:
    directions = good_directions(n)
    sums = []
    for direction in directions:
        for coset in affine_cosets(direction, n):
            if n == 4:
                # x = i + 2j + 4k + 8ell; use Dürer's actual cell labels.
                labels = (
                    durer_label(
                        (x >> 0) & 1, (x >> 1) & 1,
                        (x >> 2) & 1, (x >> 3) & 1,
                    )
                    for x in coset
                )
            else:
                labels = (even_dim_label(x, n) for x in coset)
            sums.append(sum(labels))
    return sums


def count_four_subsets_sum_34() -> int:
    values = range(1, 17)
    return sum(1 for c in combinations(values, 4) if sum(c) == 34)


def audit() -> dict[str, int | bool]:
    q4_sums = affine_magic_flat_sums(4)
    q6_sums = affine_magic_flat_sums(6)
    labels4 = {durer_label(i, j, k, ell)
               for i in range(2) for j in range(2)
               for k in range(2) for ell in range(2)}
    labels6 = {even_dim_label(x, 6) for x in range(64)}
    antipodal6 = all(even_dim_label(x, 6) +
                     even_dim_label(x ^ 63, 6) == 65
                     for x in range(64))
    return {
        "q4_labels_are_permutation_1_16": labels4 == set(range(1, 17)),
        "q4_good_directions": len(good_directions(4)),
        "q4_affine_magic_flats": len(q4_sums),
        "q4_all_affine_flat_sums_34": all(s == 34 for s in q4_sums),
        "all_4_subsets_sum_34": count_four_subsets_sum_34(),
        "q6_labels_are_permutation_1_64": labels6 == set(range(1, 65)),
        "q6_good_directions": len(good_directions(6)),
        "q6_affine_magic_flats": len(q6_sums),
        "q6_all_affine_flat_sums_130": all(s == 130 for s in q6_sums),
        "q6_antipodal_pairs_sum_65": antipodal6,
    }


if __name__ == "__main__":
    for key, value in audit().items():
        print(f"{key}: {value}")

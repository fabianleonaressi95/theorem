#!/usr/bin/env python3
"""Exact AHK degree vector on the S6-invariant degree-five spline basis.

The braid-fan Stanley--Reisner ring has variables x_F indexed by nonempty
proper subsets F of [6], with x_F x_G = 0 for incomparable F,G. The linear
relations are sum_{F contains i} x_F - sum_{F contains j} x_F = 0.

A maximal chain monomial has degree one. Repeated powers are reduced exactly
using one of the linear relations. The recursion increases the number of
distinct chain rays at every step, so it terminates after at most five steps.
No floating-point arithmetic is used.
"""
from __future__ import annotations

import csv
import sys
from fractions import Fraction
from functools import lru_cache
from math import factorial, prod
from typing import Iterator

N = 6
DIM = N - 1
FULL = (1 << N) - 1


def compositions(total: int, parts: int) -> Iterator[tuple[int, ...]]:
    """Ordered compositions of total into positive parts."""
    if parts == 1:
        yield (total,)
        return
    for first in range(1, total - parts + 2):
        for tail in compositions(total - first, parts - 1):
            yield (first,) + tail


def is_chain(masks: list[int]) -> bool:
    return all(
        masks[j] != masks[j + 1]
        and (masks[j] & masks[j + 1]) == masks[j]
        for j in range(len(masks) - 1)
    )


@lru_cache(maxsize=None)
def degree_state(
    state: tuple[tuple[int, int], ...],
    prefer_largest: bool = False,
) -> int:
    """Degree of a degree-five monomial in the permutohedral Chow ring.

    state is a sorted tuple (subset_bitmask, positive_exponent). Sorting by
    bitmask agrees with inclusion order whenever the support is a chain.
    """
    masks = [mask for mask, _ in state]
    if not is_chain(masks):
        return 0

    # A degree-five monomial supported on five distinct rays is a maximal
    # cone monomial, hence has toric intersection number one.
    if len(masks) == DIM:
        return int(all(exponent == 1 for _, exponent in state))

    idx = next(j for j, (_, exponent) in enumerate(state) if exponent >= 2)
    F = masks[idx]
    previous = masks[idx - 1] if idx else 0
    following = masks[idx + 1] if idx + 1 < len(masks) else FULL

    # Choose i in F but outside the previous support ray, and j outside F
    # but inside the following support ray. This makes the linear relation
    # vanish on every other ray already present in the monomial.
    i_choices = [i for i in range(N) if ((F & ~previous) >> i) & 1]
    j_choices = [j for j in range(N) if ((following & ~F) >> j) & 1]
    if not i_choices or not j_choices:
        raise AssertionError("a proper chain ray must admit i and j")
    i = i_choices[-1] if prefer_largest else i_choices[0]
    j = j_choices[-1] if prefer_largest else j_choices[0]

    # From sum_{S contains i} x_S - sum_{S contains j} x_S = 0,
    # after multiplication by the remaining monomial:
    # x_F^2 = -sum_{S subsetneq F, i in S} x_S x_F
    #         -sum_{S supseteqneq F, j not in S} x_S x_F.
    # Incomparable S vanish by Stanley--Reisner; all listed S are new rays.
    replacement_rays: list[int] = []
    for S in range(1, FULL):
        if S == F:
            continue
        if (S & F) == S and ((S >> i) & 1):
            replacement_rays.append(S)
        elif (S & F) == F and not ((S >> j) & 1):
            replacement_rays.append(S)

    if len(replacement_rays) != len(set(replacement_rays)):
        raise AssertionError("duplicate ray in linear-relation reduction")
    if any(S in masks for S in replacement_rays):
        raise AssertionError("chosen i,j must eliminate all existing support rays")

    total = 0
    for S in replacement_rays:
        exponents = dict(state)
        exponents[F] -= 1
        exponents[S] = exponents.get(S, 0) + 1
        new_state = tuple(sorted((mask, exponent) for mask, exponent in exponents.items()
                                 if exponent > 0))
        total += degree_state(new_state, prefer_largest)
    return -total


def orbit_records() -> list[dict[str, object]]:
    """Return the 126 S6-orbit coordinates of the invariant degree vector."""
    records: list[dict[str, object]] = []
    for chain_length in range(1, N):
        for exponents in compositions(DIM, chain_length):
            for block_sizes in compositions(N, chain_length + 1):
                cumulative = 0
                masks = []
                for block_size in block_sizes[:-1]:
                    cumulative += block_size
                    masks.append((1 << cumulative) - 1)
                state = tuple(sorted(zip(masks, exponents)))
                representative_degree = degree_state(state)
                orbit_size = factorial(N) // prod(factorial(s) for s in block_sizes)
                records.append({
                    "exponents": exponents,
                    "block_sizes": block_sizes,
                    "orbit_size": orbit_size,
                    "representative_degree": representative_degree,
                    "degree_coordinate": orbit_size * representative_degree,
                    "state": state,
                })
    return records


def degree_five_monomial_count(records: list[dict[str, object]]) -> int:
    return sum(int(row["orbit_size"]) for row in records)


def permutohedral_divisor_coefficient(rank: int) -> Fraction:
    """Support coefficient of the centered standard permutohedron."""
    return Fraction(rank * (N - rank), 2)


def top_self_intersection(records: list[dict[str, object]]) -> Fraction:
    """Compute D^5 from the exact invariant degree vector."""
    total = Fraction(0)
    for row in records:
        exponents = row["exponents"]
        blocks = row["block_sizes"]
        coefficient = Fraction(factorial(DIM), prod(factorial(a) for a in exponents))
        rank = 0
        for exponent, block_size in zip(exponents, blocks[:-1]):
            rank += block_size
            coefficient *= permutohedral_divisor_coefficient(rank) ** exponent
        total += int(row["degree_coordinate"]) * coefficient
    return total


def main() -> None:
    records = orbit_records()
    assert len(records) == 126
    assert degree_five_monomial_count(records) == 19502
    assert all(isinstance(row["degree_coordinate"], int) for row in records)
    assert top_self_intersection(records) == factorial(5) * 6**4

    writer = csv.writer(sys.stdout)
    writer.writerow([
        "exponents", "ordered_block_sizes", "orbit_size",
        "representative_degree", "degree_coordinate",
    ])
    for row in records:
        writer.writerow([
            ":".join(map(str, row["exponents"])),
            ":".join(map(str, row["block_sizes"])),
            row["orbit_size"],
            row["representative_degree"],
            row["degree_coordinate"],
        ])
    print(f"# orbit_basis_dimension={len(records)}", file=sys.stderr)
    print(f"# stanley_reisner_degree5_monomials={degree_five_monomial_count(records)}",
          file=sys.stderr)
    print(f"# D5={top_self_intersection(records)}", file=sys.stderr)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact AHK degree vector on the 126 S6-orbit sums in PP^5(Sigma_A5).

Uses equivariant toric localization over Q, then checks every degree-four
Stanley--Reisner monomial against all 15 generating linear relations.
"""
from __future__ import annotations

from fractions import Fraction
from itertools import combinations, permutations, product
from math import factorial, prod


def compositions(n: int, k: int):
    if k == 1:
        yield (n,)
        return
    for first in range(1, n - k + 2):
        for tail in compositions(n - first, k - 1):
            yield (first,) + tail


def ordered_partitions(labels: tuple[int, ...], sizes: tuple[int, ...]):
    if len(sizes) == 1:
        yield (tuple(labels),)
        return
    for block in combinations(labels, sizes[0]):
        chosen = set(block)
        remainder = tuple(x for x in labels if x not in chosen)
        for tail in ordered_partitions(remainder, sizes[1:]):
            yield (tuple(block),) + tail


def orbit_size(block_sizes: tuple[int, ...]) -> int:
    return factorial(6) // prod(factorial(n) for n in block_sizes)


def localization_degree(
    exponents: tuple[int, ...],
    block_sizes: tuple[int, ...],
    coordinates: tuple[int, ...],
) -> Fraction:
    """Degree of one chain monomial by the smooth toric fixed-point formula.

    For a maximal cone indexed by a permutation pi, the dual-cone weights
    evaluate as d_j=x_{pi_j}-x_{pi_{j+1}}. A fixed point contributes
    product(d_{s_r}^{a_r}) / product(d_1,...,d_5), where s_r are the
    cumulative block sizes. Only permutations refining the prescribed
    ordered partition contribute.
    """
    blocks = []
    start = 0
    for size in block_sizes:
        blocks.append(tuple(range(start, start + size)))
        start += size

    total = Fraction(0)
    internal_orders = [tuple(permutations(block)) for block in blocks]
    prefix_positions = []
    cumulative = 0
    for size in block_sizes[:-1]:
        cumulative += size
        prefix_positions.append(cumulative - 1)
    prefix_set = set(prefix_positions)

    for chosen_orders in product(*internal_orders):
        pi = tuple(x for block_order in chosen_orders for x in block_order)
        differences = tuple(
            Fraction(coordinates[pi[j]] - coordinates[pi[j + 1]])
            for j in range(5)
        )
        term = Fraction(1)
        for position, exponent in zip(prefix_positions, exponents):
            term *= differences[position] ** (exponent - 1)
        for j, value in enumerate(differences):
            if j not in prefix_set:
                term /= value
        total += term
    return total


def chain_and_blocks(blocks):
    chain = []
    current = set()
    for block in blocks[:-1]:
        current.update(block)
        chain.append(frozenset(current))
    return chain


def block_sizes_from_chain(chain):
    previous = set()
    sizes = []
    for flat in chain:
        current = set(flat)
        sizes.append(len(current - previous))
        previous = current
    sizes.append(6 - len(previous))
    return tuple(sizes)


def relation_audit(degree_lookup):
    """Check deg(L_ij * m)=0 for every degree-four SR monomial m."""
    checked = 0
    labels = tuple(range(6))
    all_flats = [
        frozenset(i for i in labels if mask & (1 << i))
        for mask in range(1, 63)
    ]

    for k in range(1, 5):
        for exponents4 in compositions(4, k):
            for sizes4 in compositions(6, k + 1):
                for blocks in ordered_partitions(labels, sizes4):
                    chain = chain_and_blocks(blocks)
                    for i in range(6):
                        for j in range(i + 1, 6):
                            value = Fraction(0)
                            for flat in all_flats:
                                coefficient = (
                                    1 if i in flat and j not in flat
                                    else -1 if j in flat and i not in flat
                                    else 0
                                )
                                if coefficient == 0:
                                    continue
                                if not all(
                                    flat <= ray or ray <= flat for ray in chain
                                ):
                                    # Stanley--Reisner product is zero.
                                    continue
                                new_chain = list(chain)
                                new_exponents = list(exponents4)
                                if flat in chain:
                                    new_exponents[chain.index(flat)] += 1
                                else:
                                    new_chain.append(flat)
                                    new_chain.sort(key=len)
                                    insertion = new_chain.index(flat)
                                    new_exponents.insert(insertion, 1)
                                key = (
                                    tuple(new_exponents),
                                    block_sizes_from_chain(new_chain),
                                )
                                value += coefficient * degree_lookup[key]
                            if value != 0:
                                raise AssertionError(
                                    ("linear relation failed", exponents4,
                                     sizes4, blocks, i, j, value)
                                )
                            checked += 1
    return checked


def compute_certificate(run_relation_audit=True):
    labels = []
    degree_lookup = {}
    coordinates = (1, 2, 4, 8, 16, 32)
    alternate_coordinates = (1, 3, 7, 15, 31, 63)

    for k in range(1, 6):
        for exponents in compositions(5, k):
            for sizes in compositions(6, k + 1):
                degree = localization_degree(exponents, sizes, coordinates)
                alternate = localization_degree(
                    exponents, sizes, alternate_coordinates
                )
                if degree != alternate:
                    raise AssertionError(("localization depends on generic point",
                                          exponents, sizes, degree, alternate))
                if degree.denominator != 1:
                    raise AssertionError(("nonintegral top degree", exponents,
                                          sizes, degree))
                degree_lookup[(exponents, sizes)] = degree
                labels.append({
                    "index": len(labels) + 1,
                    "exponents": list(exponents),
                    "block_sizes": list(sizes),
                    "orbit_size": orbit_size(sizes),
                    "representative_degree": int(degree),
                    "orbit_sum_degree": orbit_size(sizes) * int(degree),
                })

    if len(labels) != 126:
        raise AssertionError(f"expected 126 orbit sums, got {len(labels)}")
    if localization_degree((1, 1, 1, 1, 1), (1, 1, 1, 1, 1, 1),
                           coordinates) != 1:
        raise AssertionError("maximal-chain degree normalization is not one")

    checked = relation_audit(degree_lookup) if run_relation_audit else 0
    return {
        "ring": "A^*(U_{6,6}) = PP^*(Sigma_A5)/(global linear forms)",
        "degree": 5,
        "basis_dimension": 126,
        "normalization": "degree of every maximal-chain monomial is 1",
        "localization_generic_points": [
            list(coordinates), list(alternate_coordinates)
        ],
        "linear_relation_checks": checked,
        "linear_relation_failures": 0,
        "basis": labels,
        "degree_vector": [row["orbit_sum_degree"] for row in labels],
    }


def main():
    import json
    result = compute_certificate()
    print(json.dumps(result, indent=2))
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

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


if __name__ == "__main__":
    main()

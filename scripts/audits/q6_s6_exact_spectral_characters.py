#!/usr/bin/env python3
"""Exact S6-isotypic decomposition of the scalar Q6 Hodge eigenspaces.

No floating-point matrices or eigenspace clustering are used.  A degree-k
cubical eigenspace with eigenvalue 2(k+j) is the signed permutation module
on disjoint pairs (I,J), |I|=k, |J|=j: S6 permutes the k oriented cochain
axes with their orientation sign and permutes the j Walsh axes trivially.
The 2-skeleton positive L2 sectors are identified equivariantly with the
corresponding L1 sectors after removing the graph-gradient sector.
"""
from __future__ import annotations

from itertools import combinations
from math import factorial

from src.q6_s6_character_decomposition import (
    _cell_action_traces,
    _class_size,
    _hook_dimension,
    irreducible_character,
    partitions,
)

N = 6
CYCLE_TYPES = tuple(partitions(N))
SHAPES = CYCLE_TYPES


def class_representative(cycle_type: tuple[int, ...]) -> tuple[int, ...]:
    permutation = list(range(N))
    start = 0
    for length in cycle_type:
        for offset in range(length):
            permutation[start + offset] = start + (offset + 1) % length
        start += length
    return tuple(permutation)


def _sign_of_restricted_permutation(indices: tuple[int, ...],
                                    permutation: tuple[int, ...]) -> int:
    image = [permutation[i] for i in indices]
    inversions = sum(
        image[a] > image[b]
        for a in range(len(image))
        for b in range(a + 1, len(image))
    )
    return -1 if inversions % 2 else 1


def eigenspace_character(k: int, j: int,
                         cycle_type: tuple[int, ...]) -> int:
    """Character on the exact eigenvalue-2(k+j) cubical eigenspace."""
    if k < 0 or j < 0 or k + j > N:
        raise ValueError("invalid (k,j)")
    permutation = class_representative(cycle_type)
    total = 0
    axes = tuple(range(N))
    for oriented_axes in combinations(axes, k):
        image_i = tuple(sorted(permutation[i] for i in oriented_axes))
        if image_i != oriented_axes:
            continue
        orientation_sign = _sign_of_restricted_permutation(
            oriented_axes, permutation
        )
        remaining = tuple(i for i in axes if i not in oriented_axes)
        for walsh_axes in combinations(remaining, j):
            if tuple(sorted(permutation[i] for i in walsh_axes)) == walsh_axes:
                total += orientation_sign
    return total


def _decompose(character: dict[tuple[int, ...], int]) -> dict:
    result = {}
    order = factorial(N)
    for shape in SHAPES:
        numerator = sum(
            _class_size(cycle_type) * character[cycle_type]
            * irreducible_character(shape, cycle_type)
            for cycle_type in CYCLE_TYPES
        )
        if numerator % order:
            raise ArithmeticError(
                f"nonintegral S6 inner product for {shape}: {numerator}/{order}"
            )
        multiplicity = numerator // order
        if multiplicity < 0:
            raise ArithmeticError(f"negative multiplicity for {shape}: {multiplicity}")
        if multiplicity:
            result[" ".join(map(str, shape))] = {
                "multiplicity": multiplicity,
                "irrep_dimension": _hook_dimension(shape),
            }
    return result


def _dimension(decomposition: dict) -> int:
    return sum(
        item["multiplicity"] * item["irrep_dimension"]
        for item in decomposition.values()
    )


def _character_difference(left, right):
    return {cycle: left[cycle] - right[cycle] for cycle in CYCLE_TYPES}


def exact_scalar_q6_s6_spectral_audit() -> dict:
    """Return exact S6 decompositions for L0, L1, L2-skeleton and L2-full."""
    l0 = {}
    for j in range(7):
        character = {
            cycle: eigenspace_character(0, j, cycle)
            for cycle in CYCLE_TYPES
        }
        decomposition = _decompose(character)
        expected = 1 if j == 0 else __import__("math").comb(6, j)
        assert _dimension(decomposition) == expected
        l0[str(2 * j)] = {
            "multiplicity": expected,
            "s6_irreducibles": decomposition,
        }

    l1 = {}
    for j in range(6):
        character = {
            cycle: eigenspace_character(1, j, cycle)
            for cycle in CYCLE_TYPES
        }
        decomposition = _decompose(character)
        expected = 6 * __import__("math").comb(5, j)
        assert _dimension(decomposition) == expected
        l1[str(2 * (1 + j))] = {
            "multiplicity": expected,
            "s6_irreducibles": decomposition,
        }

    l2_full = {}
    for j in range(5):
        character = {
            cycle: eigenspace_character(2, j, cycle)
            for cycle in CYCLE_TYPES
        }
        decomposition = _decompose(character)
        expected = 15 * __import__("math").comb(4, j)
        assert _dimension(decomposition) == expected
        l2_full[str(2 * (2 + j))] = {
            "multiplicity": expected,
            "s6_irreducibles": decomposition,
        }

    # For lambda=2r, r=2,...,6, the positive L2 eigenspace of the
    # 2-skeleton is equivariantly isomorphic via B2 to the orthogonal
    # complement of im(B1^T) in the L1(lambda)-eigenspace.
    l2_skeleton = {"0": {
        "multiplicity": 111,
        "s6_irreducibles": {},
    }}
    c2_character = {
        cycle: _cell_action_traces(cycle)[2]
        for cycle in CYCLE_TYPES
    }
    positive_characters = {}
    for r in range(2, 7):
        l1_character = {
            cycle: eigenspace_character(1, r - 1, cycle)
            for cycle in CYCLE_TYPES
        }
        graph_character = {
            cycle: eigenspace_character(0, r, cycle)
            for cycle in CYCLE_TYPES
        }
        character = _character_difference(l1_character, graph_character)
        decomposition = _decompose(character)
        expected = [15, 40, 45, 24, 5][r - 2]
        assert _dimension(decomposition) == expected
        l2_skeleton[str(2 * r)] = {
            "multiplicity": expected,
            "s6_irreducibles": decomposition,
        }
        positive_characters[r] = character

    harmonic_character = dict(c2_character)
    for character in positive_characters.values():
        harmonic_character = _character_difference(harmonic_character, character)
    harmonic = _decompose(harmonic_character)
    assert _dimension(harmonic) == 111
    l2_skeleton["0"]["s6_irreducibles"] = harmonic

    return {
        "status": "EXACT_S6_ISOTYPIC_SPECTRAL_DECOMPOSITION",
        "group": "S6",
        "conjugacy_classes": len(CYCLE_TYPES),
        "operators": {
            "L0_graph": l0,
            "L1_cellular_1_forms": l1,
            "L2_2_skeleton": l2_skeleton,
            "L2_full_cube": l2_full,
        },
        "harmonic_dimensions": {
            "L0": 1,
            "L1": 0,
            "L2_2_skeleton": 111,
            "L2_full_cube": 0,
        },
        "method": (
            "Exact signed-permutation characters of cubical Walsh/cochain "
            "eigenspaces; Murnaghan-Nakayama irreducible characters and exact "
            "integer character inner products. No floating-point eigenspaces."
        ),
        "epistemic_status": "EXACT_REPRESENTATION_THEORETIC_CERTIFICATE",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(exact_scalar_q6_s6_spectral_audit(), indent=2))

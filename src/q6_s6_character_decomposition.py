"""Exact S6 character decomposition for the rank-five Q6 coefficient complex.

All character and multiplicity calculations are integer/rational combinatorics.
No floating-point matrices or numerical eigensolvers are used here.
"""
from __future__ import annotations

from collections import Counter
from functools import lru_cache
from math import factorial


def partitions(n: int, maximum: int | None = None):
    if n == 0:
        yield ()
        return
    if maximum is None:
        maximum = n
    for first in range(min(n, maximum), 0, -1):
        for tail in partitions(n - first, first):
            yield (first,) + tail


def _diagram(partition: tuple[int, ...]) -> set[tuple[int, int]]:
    return {(row, column) for row, width in enumerate(partition)
            for column in range(width)}


def _rim_hook_removals(partition: tuple[int, ...], length: int):
    """Enumerate removable border strips of given size, with their heights."""
    diagram = _diagram(partition)
    target_size = sum(partition) - length
    for remainder in partitions(target_size):
        if len(remainder) > len(partition):
            continue
        if any((remainder[i] if i < len(remainder) else 0) > partition[i]
               for i in range(len(partition))):
            continue
        strip = diagram - _diagram(remainder)
        if len(strip) != length:
            continue
        first = next(iter(strip))
        reached = {first}
        frontier = [first]
        while frontier:
            row, column = frontier.pop()
            for neighbour in ((row - 1, column), (row + 1, column),
                              (row, column - 1), (row, column + 1)):
                if neighbour in strip and neighbour not in reached:
                    reached.add(neighbour)
                    frontier.append(neighbour)
        if len(reached) != length:
            continue
        has_block = any(
            all((row + dr, column + dc) in strip
                for dr in (0, 1) for dc in (0, 1))
            for row, column in strip
        )
        if has_block:
            continue
        height = len({row for row, _ in strip}) - 1
        yield remainder, height


@lru_cache(maxsize=None)
def irreducible_character(shape: tuple[int, ...],
                          cycle_type: tuple[int, ...]) -> int:
    """Murnaghan–Nakayama character value chi^shape(cycle_type)."""
    if not cycle_type:
        return int(not shape)
    length = cycle_type[0]
    return sum(
        (-1) ** height * irreducible_character(remainder, cycle_type[1:])
        for remainder, height in _rim_hook_removals(shape, length)
    )


def _centralizer_size(cycle_type: tuple[int, ...]) -> int:
    counts = Counter(cycle_type)
    result = 1
    for length, multiplicity in counts.items():
        result *= length ** multiplicity * factorial(multiplicity)
    return result


def _cell_action_traces(cycle_type: tuple[int, ...]) -> tuple[int, int, int]:
    """Traces on 0-, 1-, and 2-cells for coordinate permutations of Q6."""
    cycles = len(cycle_type)
    counts = Counter(cycle_type)
    fixed_axes = counts[1]
    transposed_axis_pairs = counts[2]

    trace0 = 2 ** cycles
    trace1 = fixed_axes * (2 ** (cycles - 1)) if fixed_axes else 0
    trace2 = 0
    if fixed_axes >= 2:
        trace2 += (fixed_axes * (fixed_axes - 1) // 2) * (2 ** (cycles - 2))
    trace2 -= transposed_axis_pairs * (2 ** (cycles - 1))
    return trace0, trace1, trace2


def _standard_fiber_character(cycle_type: tuple[int, ...]) -> int:
    return cycle_type.count(1) - 1


def _hook_dimension(shape: tuple[int, ...]) -> int:
    hooks = 1
    for row, width in enumerate(shape):
        for column in range(width):
            below = sum(1 for other in range(row + 1, len(shape))
                        if shape[other] > column)
            right = width - column - 1
            hooks *= 1 + below + right
    return factorial(sum(shape)) // hooks


def _class_size(cycle_type: tuple[int, ...]) -> int:
    return factorial(sum(cycle_type)) // _centralizer_size(cycle_type)


def _multiplicity(character_values: dict[tuple[int, ...], int],
                  shape: tuple[int, ...],
                  cycle_types: tuple[tuple[int, ...], ...]) -> int:
    numerator = sum(
        _class_size(cycle_type) * character_values[cycle_type]
        * irreducible_character(shape, cycle_type)
        for cycle_type in cycle_types
    )
    order = factorial(6)
    if numerator % order:
        raise ArithmeticError(
            f"nonintegral character inner product for {shape}: {numerator}/{order}"
        )
    return numerator // order


def exact_s6_decomposition() -> dict:
    """Decompose C^k and H^k(Q6;Vstd) into S6 irreducibles exactly."""
    cycle_types = tuple(partitions(6))
    shapes = cycle_types
    cell_traces = {
        cycle_type: _cell_action_traces(cycle_type)
        for cycle_type in cycle_types
    }
    fiber_chars = {
        cycle_type: _standard_fiber_character(cycle_type)
        for cycle_type in cycle_types
    }
    cochain_characters = []
    for degree in range(3):
        cochain_characters.append({
            cycle_type: cell_traces[cycle_type][degree] * fiber_chars[cycle_type]
            for cycle_type in cycle_types
        })

    cochain_multiplicities = []
    for degree in range(3):
        cochain_multiplicities.append({
            shape: _multiplicity(cochain_characters[degree], shape, cycle_types)
            for shape in shapes
        })

    # Q6 is the 2-skeleton of the 6-cube: H^0 is the coefficient fiber,
    # H^1=0, and dim H^2 = 5 * 111. The S6 action on H^0 is standard.
    h0 = {shape: int(shape == (5, 1)) for shape in shapes}
    h1 = {shape: 0 for shape in shapes}
    h2 = {
        shape: (cochain_multiplicities[0][shape]
                - cochain_multiplicities[1][shape]
                + cochain_multiplicities[2][shape]
                - h0[shape] + h1[shape])
        for shape in shapes
    }

    def dimension_sum(multiplicities):
        return sum(multiplicities[shape] * _hook_dimension(shape)
                   for shape in shapes)

    expected_dimensions = (64 * 5, 192 * 5, 240 * 5)
    actual_dimensions = tuple(
        dimension_sum(cochain_multiplicities[degree]) for degree in range(3)
    )
    if actual_dimensions != expected_dimensions:
        raise AssertionError(
            f"cochain decomposition dimensions {actual_dimensions} "
            f"!= {expected_dimensions}"
        )
    if any(value < 0 for value in h2.values()):
        raise AssertionError(f"negative H2 multiplicity: {h2}")
    if dimension_sum(h0) != 5 or dimension_sum(h1) != 0:
        raise AssertionError("incorrect H0/H1 dimensions")
    if dimension_sum(h2) != 555:
        raise AssertionError("H2 dimension does not equal 5*111")

    def serialise(multiplicities):
        return {
            " ".join(map(str, shape)): {
                "multiplicity": multiplicities[shape],
                "irrep_dimension": _hook_dimension(shape),
            }
            for shape in shapes if multiplicities[shape]
        }

    return {
        "status": "EXACT_CHARACTER_DECOMPOSITION",
        "group": "S6",
        "coefficient_fiber": "standard Specht module [5,1]",
        "class_count": len(cycle_types),
        "cochain_dimensions": list(expected_dimensions),
        "cochain_irreducibles": [
            serialise(multiplicities) for multiplicities in cochain_multiplicities
        ],
        "cohomology_dimensions": {"H0": 5, "H1": 0, "H2": 555},
        "cohomology_irreducibles": {
            "H0": serialise(h0),
            "H1": serialise(h1),
            "H2": serialise(h2),
        },
        "method": (
            "Murnaghan-Nakayama characters and exact character inner products "
            "over the eleven conjugacy classes of S6; H2 obtained from the "
            "equivariant Euler-character identity."
        ),
        "epistemic_status": "EXACT_REPRESENTATION_THEORETIC_CERTIFICATE",
    }

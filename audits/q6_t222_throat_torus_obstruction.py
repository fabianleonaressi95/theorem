"""Exact T222 audit: the opposite-face torus quotient forgets throat-side data."""

from itertools import combinations, product


def vertices_of_cell(free_axes, fixed_bits):
    free_axes = tuple(free_axes)
    fixed_axes = tuple(i for i in range(6) if i not in free_axes)
    out = []
    for free_bits in product((0, 1), repeat=len(free_axes)):
        v = [0] * 6
        for i, b in zip(free_axes, free_bits):
            v[i] = b
        for i, b in zip(fixed_axes, fixed_bits):
            v[i] = b
        out.append(tuple(v))
    return out


def latitude(v):
    return sum(v) - 3


def side(vertices):
    lo = min(map(latitude, vertices))
    hi = max(map(latitude, vertices))
    if hi <= 0:
        return "minus"
    if lo >= 0:
        return "plus"
    return "cross"


def run_audit():
    axis_pairs = list(combinations(range(6), 2))
    fixed_assignments = list(product((0, 1), repeat=4))
    orbit_mixtures = []
    cross_count = minus_count = plus_count = 0

    for S in axis_pairs:
        labels = []
        for eps in fixed_assignments:
            label = side(vertices_of_cell(S, eps))
            labels.append(label)
            cross_count += label == "cross"
            minus_count += label == "minus"
            plus_count += label == "plus"
        assert "minus" in labels and "plus" in labels and "cross" in labels
        orbit_mixtures.append({
            "free_axes": S,
            "labels": {
                "minus": labels.count("minus"),
                "plus": labels.count("plus"),
                "cross": labels.count("cross"),
            },
        })

    # Every quotient 2-cell has a representative in K_- and K_+.
    all_zero_in_minus = all(
        side(vertices_of_cell(S, (0, 0, 0, 0))) == "minus"
        for S in axis_pairs
    )
    all_one_in_plus = all(
        side(vertices_of_cell(S, (1, 1, 1, 1))) == "plus"
        for S in axis_pairs
    )
    assert all_zero_in_minus and all_one_in_plus
    assert (minus_count, plus_count, cross_count) == (75, 75, 90)

    # A descended cochain must be constant on every quotient fiber.
    # The wall indicator is 0 on side squares and 1 on crossing squares.
    wall_descends = all(
        len(set(1 if label == "cross" else 0
                for label in (
                    side(vertices_of_cell(S, eps))
                    for eps in fixed_assignments
                ))) == 1
        for S in axis_pairs
    )
    assert not wall_descends

    return {
        "quotient_2_cells": len(axis_pairs),
        "squares_per_quotient_cell": len(fixed_assignments),
        "source_square_partition": {
            "minus": minus_count, "plus": plus_count, "cross": cross_count
        },
        "each_orbit_contains_minus_plus_cross": True,
        "every_quotient_2_cell_has_Kminus_and_Kplus_representatives": True,
        "qA_contains_full_2_skeleton": True,
        "wall_cochain_descends": wall_descends,
        "relative_target_C2_dimension": 0,
        "relative_target_H2_dimension": 0,
    }


if __name__ == "__main__":
    print(run_audit())

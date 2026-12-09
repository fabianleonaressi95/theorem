"""Exact combinatorial audit for T223's side-preserving throat subdivision."""
from itertools import combinations, product


def weight(v):
    return sum(v)


def square_vertices(free_axes, fixed_bits):
    fixed_axes = tuple(i for i in range(6) if i not in free_axes)
    out = {}
    for a, b in product((0, 1), repeat=2):
        v = [0] * 6
        v[free_axes[0]] = a
        v[free_axes[1]] = b
        for i, bit in zip(fixed_axes, fixed_bits):
            v[i] = bit
        out[(a, b)] = tuple(v)
    return out


def classify(vertices):
    ws = [weight(v) for v in vertices]
    if max(ws) <= 3:
        return "minus"
    if min(ws) >= 3:
        return "plus"
    return "cross"


def oriented_boundary(vertices):
    """Return an oriented edge chain with canonical undirected edge keys."""
    boundary = {}
    for a, b in zip(vertices, vertices[1:] + vertices[:1]):
        key = tuple(sorted((a, b)))
        sign = 1 if (a, b) == key else -1
        boundary[key] = boundary.get(key, 0) + sign
    return {edge: coefficient for edge, coefficient in boundary.items() if coefficient}


def add_chains(*chains):
    result = {}
    for chain in chains:
        for edge, coefficient in chain.items():
            result[edge] = result.get(edge, 0) + coefficient
    return {edge: coefficient for edge, coefficient in result.items() if coefficient}


def audit():
    minus = plus = crossing = 0
    lower_triangles = upper_triangles = diagonals = 0
    for axes in combinations(range(6), 2):
        fixed_axes = tuple(i for i in range(6) if i not in axes)
        for fixed in product((0, 1), repeat=4):
            q = square_vertices(axes, fixed)
            kind = classify(q.values())
            if kind == "minus":
                minus += 1
            elif kind == "plus":
                plus += 1
            else:
                crossing += 1
                # A crossing square has fixed weight two. Its equatorial
                # vertices are (1,0) and (0,1), the subdivision diagonal.
                assert sum(fixed) == 2
                v00, v10, v01, v11 = q[(0, 0)], q[(1, 0)], q[(0, 1)], q[(1, 1)]
                assert [weight(v) for v in (v00, v10, v01, v11)] == [2, 3, 3, 4]
                lower = (v00, v10, v01)
                upper = (v10, v11, v01)
                assert max(map(weight, lower)) <= 3
                assert min(map(weight, upper)) >= 3
                # Verify the full oriented subdivision identity:
                # boundary(lower) + boundary(upper) = boundary(square).
                original_square = (v00, v10, v11, v01)
                assert add_chains(
                    oriented_boundary(lower), oriented_boundary(upper)
                ) == oriented_boundary(original_square)
                # In particular, the common diagonal cancels exactly.
                lower_triangles += 1
                upper_triangles += 1
                diagonals += 1
    assert (minus, plus, crossing) == (75, 75, 90)
    assert (lower_triangles, upper_triangles, diagonals) == (90, 90, 90)
    return {
        "original_square_partition": {"minus": minus, "plus": plus, "crossing": crossing},
        "crossing_squares_split": crossing,
        "new_lower_triangles": lower_triangles,
        "new_upper_triangles": upper_triangles,
        "shared_equatorial_diagonals": diagonals,
        "refined_2_cells": minus + plus + lower_triangles + upper_triangles,
        "refined_1_cells": 192 + diagonals,
        "vertices": 64,
        "side_label_preserved": True,
        "each_crossing_square_has_one_lower_and_one_upper_triangle": True,
        "shared_diagonal_orientation_cancels": True,
    }


if __name__ == "__main__":
    print(audit())

"""Exact cellular-chain audit for the diagonal quotient Q6 -> Q3.

Q6 is the 2-skeleton of the 6-cube, with coordinates
(x0,x1,x2,y0,y1,y2).  The quotient vertex map is
    Delta(x,y) = x XOR y.
Each source coordinate i and i+3 maps to target coordinate i.
On oriented cubical chains, a cell whose directions collide is sent to
zero; otherwise its orientation sign is determined by the induced
coordinate permutation and by whether the target basepoint reverses
the corresponding edge orientation.

This is a chain map between the 2-skeleta.  It is not asserted to be
a homeomorphism, a covering map, or an isomorphism of cubical complexes.
"""
from __future__ import annotations

from itertools import combinations
from typing import TypeAlias

Cell: TypeAlias = tuple[int, tuple[int, ...]]


def cubical_cells(dimension: int, degree: int) -> tuple[Cell, ...]:
    """Canonical oriented cells of the degree-skeleton of an n-cube."""
    if dimension < 0 or degree < 0 or degree > dimension:
        raise ValueError("invalid cube dimension or cell degree")
    result = []
    for axes in combinations(range(dimension), degree):
        for base in range(1 << dimension):
            if any((base >> axis) & 1 for axis in axes):
                continue
            result.append((base, axes))
    return tuple(result)


def cubical_boundary(cell: Cell) -> dict[Cell, int]:
    """Oriented cubical boundary: sum_j (-1)^j (upper_j - lower_j)."""
    base, axes = cell
    result: dict[Cell, int] = {}
    for j, axis in enumerate(axes):
        remaining = tuple(a for a in axes if a != axis)
        lower = (base, remaining)
        upper = (base | (1 << axis), remaining)
        sign = (-1) ** j
        result[upper] = result.get(upper, 0) + sign
        result[lower] = result.get(lower, 0) - sign
    return {cell: coefficient for cell, coefficient in result.items()
            if coefficient}


def quotient_vertex(base: int) -> int:
    """Apply Delta to a 6-bit vertex, with x in low bits and y in high."""
    if base not in range(64):
        raise ValueError("Q6 vertex must be an integer in 0..63")
    return (base & 7) ^ ((base >> 3) & 7)


def permutation_sign(values: tuple[int, ...]) -> int:
    inversions = sum(
        values[i] > values[j]
        for i in range(len(values))
        for j in range(i + 1, len(values))
    )
    return (-1) ** inversions


def quotient_cell(cell: Cell) -> tuple[Cell | None, int]:
    """Map a Q6 oriented cell to Q3, returning (None,0) if degenerate."""
    base, axes = cell
    target_axes_in_source_order = tuple(axis % 3 for axis in axes)
    if len(set(target_axes_in_source_order)) != len(axes):
        return None, 0

    target_vertex = quotient_vertex(base)
    orientation = permutation_sign(target_axes_in_source_order)
    for axis in target_axes_in_source_order:
        if (target_vertex >> axis) & 1:
            orientation *= -1

    sorted_axes = tuple(sorted(target_axes_in_source_order))
    target_base = target_vertex
    for axis in sorted_axes:
        target_base &= ~(1 << axis)
    return (target_base, sorted_axes), orientation


def section_cell(cell: Cell) -> Cell:
    """Choose the chain-level section Q3 -> Q6 using the x coordinates."""
    base, axes = cell
    if base not in range(8) or any(axis not in range(3) for axis in axes):
        raise ValueError("expected a canonical Q3 cell")
    return base, axes


def push_boundary(cell: Cell) -> dict[Cell, int]:
    """Apply quotient chain map to the boundary of a Q6 cell."""
    result: dict[Cell, int] = {}
    for face, coefficient in cubical_boundary(cell).items():
        image, sign = quotient_cell(face)
        if image is not None:
            result[image] = result.get(image, 0) + coefficient * sign
    return {face: coefficient for face, coefficient in result.items()
            if coefficient}


def boundary_of_image(cell: Cell) -> dict[Cell, int]:
    """Take the boundary after applying the quotient chain map."""
    image, sign = quotient_cell(cell)
    if image is None:
        return {}
    return {face: sign * coefficient
            for face, coefficient in cubical_boundary(image).items()}


def graph_laplacian(values: dict[int, int], dimension: int) -> dict[int, int]:
    """Unnormalized vertex Laplacian on the n-cube."""
    if set(values) != set(range(1 << dimension)):
        raise ValueError("a value is required at every cube vertex")
    result = {}
    for vertex in range(1 << dimension):
        result[vertex] = sum(
            values[vertex] - values[vertex ^ (1 << axis)]
            for axis in range(dimension)
        )
    return result


def pullback_vertex_function(values: dict[int, int]) -> dict[int, int]:
    if set(values) != set(range(8)):
        raise ValueError("a value is required at every Q3 vertex")
    return {vertex: values[quotient_vertex(vertex)] for vertex in range(64)}


def audit_cellular_quotient() -> dict[str, int | bool]:
    source = {k: cubical_cells(6, k) for k in range(3)}
    target = {k: cubical_cells(3, k) for k in range(3)}

    chain_map = True
    for degree in (1, 2):
        for cell in source[degree]:
            if push_boundary(cell) != boundary_of_image(cell):
                chain_map = False
                break

    section = all(
        quotient_cell(section_cell(cell)) == (cell, 1)
        for degree in range(3) for cell in target[degree]
    )

    vertex_fiber_sizes = [
        sum(1 for v in source[0] if quotient_cell(v)[0] == (q, ()))
        for q in range(8)
    ]
    edge_preimages = [
        sum(1 for cell in source[1] if quotient_cell(cell)[0] == target_cell)
        for target_cell in target[1]
    ]
    square_preimages = [
        sum(1 for cell in source[2] if quotient_cell(cell)[0] == target_cell)
        for target_cell in target[2]
    ]
    degenerate_squares = sum(
        1 for cell in source[2] if quotient_cell(cell)[0] is None
    )

    test_function = {v: (3 * v * v + 5 * v + 1) % 17 for v in range(8)}
    lhs = graph_laplacian(pullback_vertex_function(test_function), 6)
    rhs_base = graph_laplacian(test_function, 3)
    rhs = {v: 2 * rhs_base[quotient_vertex(v)] for v in range(64)}

    return {
        "q6_cells_0_1_2": len(source[0]) + len(source[1]) + len(source[2]),
        "q6_vertices": len(source[0]),
        "q6_edges": len(source[1]),
        "q6_squares": len(source[2]),
        "q3_vertices": len(target[0]),
        "q3_edges": len(target[1]),
        "q3_squares": len(target[2]),
        "all_vertex_fibers_have_size_8": set(vertex_fiber_sizes) == {8},
        "all_target_edges_have_16_lifts": set(edge_preimages) == {16},
        "all_target_squares_have_32_lifts": set(square_preimages) == {32},
        "degenerate_source_squares": degenerate_squares,
        "chain_map_commutes_in_degrees_1_and_2": chain_map,
        "chain_level_section_exists": section,
        "vertex_laplacian_scales_by_two": lhs == rhs,
    }


if __name__ == "__main__":
    for key, value in audit_cellular_quotient().items():
        print(f"{key}: {value}")

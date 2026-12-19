#!/usr/bin/env python3
"""Construct and audit a non-invertible chain map from the 600-cell boundary
complex to one square disk in the Q6 cubical 2-skeleton.

The vertex map is a deliberately non-equivariant sign projection in the H4
root realization.  It is an existence witness, not a canonical geometric
bridge and not a PSU--Anti-Twin identification.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

# Executing this file directly puts audits/ (not the repository root) on sys.path.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from audits.q6_600cell_boundary_chain import (
    cube_boundary_columns,
    cube_cells,
    six_hundred_cell_facets,
    simplicial_boundary_columns,
    tetrahedron_orientation_sign,
)


def add_scaled(target, source, scale=1):
    for row, value in source.items():
        updated = target.get(row, 0) + scale * value
        if updated:
            target[row] = updated
        else:
            target.pop(row, None)


def compose(upper_columns, lower_columns):
    """Return lower o upper, both represented by sparse columns."""
    result = []
    for upper in upper_columns:
        column = {}
        for middle, coefficient in upper.items():
            add_scaled(column, lower_columns[middle], coefficient)
        result.append(column)
    return result


def same_columns(left, right):
    return len(left) == len(right) and all(a == b for a, b in zip(left, right))


def build_square_projection(target_pair=(0, 1), return_data=False):
    vertices, edges, triangles, tetrahedra, _ = six_hundred_cell_facets()
    source_vertices = [(i,) for i in range(len(vertices))]
    b1 = simplicial_boundary_columns(edges, source_vertices)
    b2 = simplicial_boundary_columns(triangles, edges)
    orientations = {
        tetrahedron: tetrahedron_orientation_sign(vertices, tetrahedron)
        for tetrahedron in tetrahedra
    }
    b3 = simplicial_boundary_columns(
        tetrahedra, triangles, orientations=orientations
    )

    if (
        len(target_pair) != 2
        or target_pair[0] == target_pair[1]
        or any(coordinate not in range(6) for coordinate in target_pair)
    ):
        raise ValueError("target_pair must contain two distinct Q6 coordinates")

    # The target is the Q6 square through the origin on target_pair.
    target_vertices = cube_cells(6, 0)
    target_edges = cube_cells(6, 1)
    target_squares = cube_cells(6, 2)
    target_vertex_index = {cell: i for i, cell in enumerate(target_vertices)}
    target_edge_index = {cell: i for i, cell in enumerate(target_edges)}
    target_square_index = {cell: i for i, cell in enumerate(target_squares)}
    d1 = cube_boundary_columns(6, 1)
    d2 = cube_boundary_columns(6, 2)
    zero_base = (0, 0, 0, 0, 0, 0)
    square_cell = (tuple(sorted(target_pair)), zero_base)
    square_index = target_square_index[square_cell]

    # Positive boundary cycle of dx_0 wedge dx_1:
    # (0,0) -> (1,0) -> (1,1) -> (0,1) -> (0,0).
    corners = [(0, 0), (1, 0), (1, 1), (0, 1)]
    corner_index = {corner: i for i, corner in enumerate(corners)}

    def vertex_image(vertex_id):
        v = vertices[vertex_id]
        bits = (1 if v[0] > 0 else 0, 1 if v[1] > 0 else 0)
        return target_vertex_index[(((), (bits[0], bits[1], 0, 0, 0, 0)),)]

    # cube_cells(6,0) stores each vertex as ((), full_bit_tuple).
    def target_vertex_for_corner(corner):
        bits = [0] * 6
        bits[target_pair[0]] = corner[0]
        bits[target_pair[1]] = corner[1]
        return target_vertex_index[((), tuple(bits))]

    f0 = []
    source_corner = []
    for v in vertices:
        corner = (1 if v[0] > 0 else 0, 1 if v[1] > 0 else 0)
        source_corner.append(corner)
        f0.append({target_vertex_for_corner(corner): 1})

    # Each source edge maps to the deterministic shortest path in the
    # square's perimeter graph; ties are resolved in the positive direction.
    def oriented_cycle_step(start_corner, end_corner):
        """Return the oriented Q6 edge for one directed perimeter step."""
        differing = [
            local_coordinate
            for local_coordinate in range(2)
            if start_corner[local_coordinate] != end_corner[local_coordinate]
        ]
        if len(differing) != 1:
            raise ValueError(
                f"not a perimeter edge: {start_corner} -> {end_corner}"
            )
        local_coordinate = differing[0]
        coordinate = target_pair[local_coordinate]
        base = [0] * 6
        base[target_pair[0]], base[target_pair[1]] = start_corner
        # A cubical edge is indexed by its free coordinate and the base
        # vertex with that coordinate set to zero.
        base[coordinate] = 0
        edge_key = ((coordinate,), tuple(base))
        try:
            edge_id = target_edge_index[edge_key]
        except KeyError as exc:
            raise AssertionError(f"missing target edge {edge_key}") from exc
        coefficient = (
            1 if start_corner[coordinate] == 0 else -1
        )
        return edge_id, coefficient

    def path_chain(start_corner, end_corner):
        start = corner_index[start_corner]
        end = corner_index[end_corner]
        forward = (end - start) % 4
        backward = (start - end) % 4
        direction = 1 if forward <= backward else -1
        steps = forward if direction == 1 else backward
        chain = {}
        current = start
        for _ in range(steps):
            nxt = (current + direction) % 4
            if direction == 1:
                edge_id, coefficient = oriented_cycle_step(
                    corners[current], corners[nxt]
                )
            else:
                edge_id, coefficient = oriented_cycle_step(
                    corners[nxt], corners[current]
                )
                coefficient *= -1
            add_scaled(chain, {edge_id: coefficient})
            current = nxt
        return chain

    f1 = [
        path_chain(source_corner[left], source_corner[right])
        for left, right in edges
    ]

    # The image of each triangle boundary is a cycle in the square perimeter.
    # Since H_1(perimeter) is Z, it is an integer multiple of the square
    # boundary; use that coefficient as the image 2-cell.
    square_boundary = d2[square_index]
    pivot_base = [0] * 6
    pivot_base[target_pair[1]] = 0
    pivot_edge = target_edge_index[((target_pair[0],), tuple(pivot_base))]
    pivot_coefficient = square_boundary[pivot_edge]
    f2 = []
    for triangle in triangles:
        image_boundary = {}
        for edge_id, sign in b2[len(f2)].items():
            add_scaled(image_boundary, f1[edge_id], sign)
        coefficient = image_boundary.get(pivot_edge, 0) // pivot_coefficient
        expected = {
            row: coefficient * value for row, value in square_boundary.items()
            if coefficient * value
        }
        assert image_boundary == expected, (
            "triangle boundary did not become an integral multiple "
            "of the selected square boundary"
        )
        f2.append({square_index: coefficient} if coefficient else {})

    # F_3 is zero because the target has no 3-cells.  The chain-map identity
    # in degree 3 is checked explicitly below.
    f3_boundary_image = compose(b3, f2)
    assert all(not column for column in f3_boundary_image)

    # Chain-map equations: d_Q F_k = F_{k-1} d_600.
    assert same_columns(compose(f1, d1), compose(b1, f0))
    assert same_columns(compose(f2, d2), compose(b2, f1))
    assert all(not column for column in f3_boundary_image)

    nonzero_f1 = sum(bool(column) for column in f1)
    nonzero_f2 = sum(bool(column) for column in f2)
    assert nonzero_f1 > 0
    assert nonzero_f2 > 0

    result = {
        "source_cells": [120, 720, 1200, 600],
        "target_cells": [64, 192, 240],
        "target_support": (
            f"single Q6 square (free coordinates {target_pair[0]},{target_pair[1]})"
        ),
        "vertex_rule": "sign of first two H4 coordinates; zero maps to bit 0",
        "edge_rule": "deterministic shortest path on square perimeter; positive tie-break",
        "chain_map_equations": [
            "d_Q1 F_1 = F_0 B_1",
            "d_Q2 F_2 = F_1 B_2",
            "F_2 B_3 = 0 (F_3=0)",
        ],
        "verified_over": "Z",
        "nonzero_source_edges_with_nonzero_image": nonzero_f1,
        "nonzero_source_triangles_with_nonzero_image": nonzero_f2,
        "nonzero_F0": sum(bool(column) for column in f0),
        "equivariant": False,
        "canonical": False,
        "psu_anti_twin_identification": False,
        "status": "EXACT_CERTIFICATE for this explicit non-equivariant chain map",
    }
    if return_data:
        return {
            "summary": result,
            "f0": f0,
            "f1": f1,
            "f2": f2,
            "b1": b1,
            "b2": b2,
            "b3": b3,
            "d1": d1,
            "d2": d2,
            "target_square_index": square_index,
        }
    return result


def sum_columns(column_families):
    total = [dict() for _ in column_families[0]]
    for family in column_families:
        if len(family) != len(total):
            raise ValueError("cannot sum chain maps with different source bases")
        for index, column in enumerate(family):
            add_scaled(total[index], column)
    return total


def build_multi_square_projection():
    pairs = [(i, j) for i in range(6) for j in range(i + 1, 6)]
    components = [
        build_square_projection(target_pair=pair, return_data=True)
        for pair in pairs
    ]
    f0 = sum_columns([component["f0"] for component in components])
    f1 = sum_columns([component["f1"] for component in components])
    f2 = sum_columns([component["f2"] for component in components])
    b1, b2, b3 = components[0]["b1"], components[0]["b2"], components[0]["b3"]
    d1, d2 = components[0]["d1"], components[0]["d2"]

    assert same_columns(compose(f1, d1), compose(b1, f0))
    assert same_columns(compose(f2, d2), compose(b2, f1))
    assert all(not column for column in compose(b3, f2))

    square_support = {
        component["target_square_index"]
        for component in components
        if any(column.get(component["target_square_index"], 0) for column in component["f2"])
    }
    assert len(square_support) == 15
    assert any(f0) and any(f1) and any(f2)

    return {
        "source_cells": [120, 720, 1200, 600],
        "target_cells": [64, 192, 240],
        "target_support": "all 15 coordinate 2-faces through the Q6 origin",
        "target_support_square_count": len(square_support),
        "construction": "sum over all 15 coordinate-pair square projections",
        "verified_over": "Z",
        "chain_map_equations": [
            "d_Q1 F_1 = F_0 B_1",
            "d_Q2 F_2 = F_1 B_2",
            "F_2 B_3 = 0 (F_3=0)",
        ],
        "coordinate_pair_symmetrized": True,
        "source_A5_equivariant": False,
        "canonical": False,
        "psu_anti_twin_identification": False,
        "status": "EXACT_CERTIFICATE for the sum of 15 explicit chain maps",
    }


def audit():
    return {
        "single_square": build_square_projection(),
        "multi_square": build_multi_square_projection(),
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))

#!/usr/bin/env python3
"""Exact combinatorial audit of the 600-cell boundary and the Q6 2-skeleton.

The 600-cell coordinates live in Q(sqrt(5)); incidence is decided exactly.
Ranks are computed over F_101 by sparse column elimination.  Chain
identities and local incidence/orientation checks are performed over Z.
"""
from __future__ import annotations

from collections import Counter
from itertools import combinations, permutations, product
import json

import sympy as sp

PRIME = 101


def _permutation_sign(p: tuple[int, ...]) -> int:
    inversions = sum(p[i] > p[j] for i in range(4) for j in range(i + 1, 4))
    return -1 if inversions % 2 else 1


def six_hundred_cell_vertices():
    phi = (1 + sp.sqrt(5)) / 2
    roots = set()
    for i in range(4):
        for sign in (-1, 1):
            v = [sp.Integer(0)] * 4
            v[i] = sp.Integer(sign)
            roots.add(tuple(v))
    for signs in product((-1, 1), repeat=4):
        roots.add(tuple(sp.Rational(s, 2) for s in signs))
    base = (sp.Integer(0), sp.Rational(1, 2), phi / 2, 1 / (2 * phi))
    even_permutations = [
        p for p in permutations(range(4)) if _permutation_sign(p) == 1
    ]
    for p in even_permutations:
        permuted = tuple(base[i] for i in p)
        nonzero_positions = [i for i, x in enumerate(permuted) if x != 0]
        for signs in product((-1, 1), repeat=3):
            v = list(permuted)
            for i, sign in zip(nonzero_positions, signs):
                v[i] = sign * v[i]
            roots.add(tuple(v))
    ordered = sorted(roots, key=lambda v: tuple(str(x) for x in v))
    assert len(ordered) == 120, f"expected 120 roots, got {len(ordered)}"
    return ordered


def six_hundred_cell_facets():
    vertices = six_hundred_cell_vertices()
    phi = (1 + sp.sqrt(5)) / 2
    threshold = phi / 2
    adjacency = [set() for _ in vertices]
    for i, j in combinations(range(len(vertices)), 2):
        dot = sp.simplify(sum(vertices[i][k] * vertices[j][k] for k in range(4)))
        if sp.simplify(dot - threshold) == 0:
            adjacency[i].add(j)
            adjacency[j].add(i)
    assert {len(neighbors) for neighbors in adjacency} == {12}, (
        "every 600-cell vertex must have degree 12"
    )
    edges = [(i, j) for i in range(120) for j in sorted(adjacency[i]) if i < j]
    assert len(edges) == 720, f"expected 720 edges, got {len(edges)}"

    triangles = []
    for i, j in edges:
        for k in sorted(adjacency[i].intersection(adjacency[j])):
            if k > j:
                triangles.append((i, j, k))
    assert len(triangles) == 1200, f"expected 1200 triangles, got {len(triangles)}"

    tetrahedra = []
    for i, j, k in triangles:
        for ell in sorted(adjacency[i].intersection(adjacency[j], adjacency[k])):
            if ell > k:
                tetrahedra.append((i, j, k, ell))
    assert len(tetrahedra) == 600, f"expected 600 tetrahedra, got {len(tetrahedra)}"
    return vertices, edges, triangles, tetrahedra, adjacency


def graph_is_connected(vertex_count, edges):
    adjacency = [set() for _ in range(vertex_count)]
    for left, right in edges:
        adjacency[left].add(right)
        adjacency[right].add(left)
    reached = {0}
    frontier = [0]
    while frontier:
        vertex = frontier.pop()
        for neighbor in adjacency[vertex] - reached:
            reached.add(neighbor)
            frontier.append(neighbor)
    return len(reached) == vertex_count


def verify_local_incidence(vertices, edges, triangles, tetrahedra, adjacency):
    """Check the standard local incidence data of the regular 600-cell."""
    edge_triangle = Counter()
    edge_tetrahedron = Counter()
    triangle_tetrahedron = Counter()
    vertex_triangle = Counter()
    vertex_tetrahedron = Counter()

    for triangle in triangles:
        for edge in combinations(triangle, 2):
            edge_triangle[tuple(edge)] += 1
        for vertex in triangle:
            vertex_triangle[vertex] += 1

    for tetrahedron in tetrahedra:
        for edge in combinations(tetrahedron, 2):
            edge_tetrahedron[tuple(edge)] += 1
        for triangle in combinations(tetrahedron, 3):
            triangle_tetrahedron[tuple(triangle)] += 1
        for vertex in tetrahedron:
            vertex_tetrahedron[vertex] += 1

    edge_set = set(edges)
    triangle_set = set(triangles)
    assert set(edge_triangle) == edge_set
    assert set(edge_tetrahedron) == edge_set
    assert set(triangle_tetrahedron) == triangle_set
    assert len(vertex_triangle) == len(vertices)
    assert len(vertex_tetrahedron) == len(vertices)
    assert graph_is_connected(len(vertices), edges), "600-cell 1-skeleton must be connected"
    assert set(triangle_tetrahedron.values()) == {2}, (
        "each triangular face must belong to exactly two tetrahedral facets"
    )
    assert set(edge_triangle.values()) == {5}, (
        "each edge must belong to exactly five triangular faces"
    )
    assert set(edge_tetrahedron.values()) == {5}, (
        "each edge must belong to exactly five tetrahedral facets"
    )
    assert set(vertex_triangle.values()) == {30}
    assert set(vertex_tetrahedron.values()) == {20}
    assert all(len(tetrahedron) == 4 for tetrahedron in tetrahedra)
    assert all(len(tuple(combinations(tetrahedron, 3))) == 4 for tetrahedron in tetrahedra)

    return {
        "one_skeleton_connected": True,
        "vertex_degree": sorted({len(neighbors) for neighbors in adjacency}),
        "triangles_per_edge": sorted(set(edge_triangle.values())),
        "tetrahedra_per_edge": sorted(set(edge_tetrahedron.values())),
        "tetrahedra_per_triangle": sorted(set(triangle_tetrahedron.values())),
        "triangles_per_vertex": sorted(set(vertex_triangle.values())),
        "tetrahedra_per_vertex": sorted(set(vertex_tetrahedron.values())),
        "triangular_faces_per_tetrahedron": [4],
    }


def tetrahedron_orientation_sign(vertices, tetrahedron):
    """Orientation induced from the outward-oriented unit 3-sphere in R^4."""
    matrix = sp.Matrix.hstack(*(sp.Matrix(vertices[i]) for i in tetrahedron))
    determinant = sp.simplify(matrix.det())
    assert determinant != 0, f"degenerate tetrahedron: {tetrahedron}"
    return 1 if determinant > 0 else -1


def simplicial_boundary_columns(k_simplices, lower_simplices, orientations=None):
    lower_index = {simplex: i for i, simplex in enumerate(lower_simplices)}
    columns = []
    for simplex in k_simplices:
        orientation = 1 if orientations is None else orientations[simplex]
        col = {}
        for i in range(len(simplex)):
            face = simplex[:i] + simplex[i + 1 :]
            col[lower_index[face]] = orientation * (1 if i % 2 == 0 else -1)
        columns.append(col)
    return columns


def boundary_squared_is_zero(k_simplices, lower_simplices, lower_boundary_columns):
    lower_index = {simplex: i for i, simplex in enumerate(lower_simplices)}
    for simplex in k_simplices:
        total = {}
        for i in range(len(simplex)):
            face = simplex[:i] + simplex[i + 1 :]
            sign = 1 if i % 2 == 0 else -1
            face_col = lower_boundary_columns[lower_index[face]]
            for row, value in face_col.items():
                total[row] = total.get(row, 0) + sign * value
        if any(total.values()):
            return False
    return True


def verify_coherent_boundary_orientation(triangles, tetrahedra, b3_columns):
    """Every boundary triangle receives opposite signs from its two 3-facets."""
    triangle_index = {triangle: i for i, triangle in enumerate(triangles)}
    coefficients = [[] for _ in triangles]
    for column in b3_columns:
        for row, value in column.items():
            coefficients[row].append(value)
    assert all(sorted(values) == [-1, 1] for values in coefficients), (
        "each triangle must occur twice with opposite induced orientations"
    )
    return {
        "every_triangle_has_two_incident_facets": True,
        "induced_facet_boundary_signs": "opposite",
    }


def rank_mod_p(columns, p=PRIME):
    """Sparse exact Gaussian elimination on matrix columns over F_p."""
    basis = {}
    for original in columns:
        vector = {i: value % p for i, value in original.items() if value % p}
        while vector:
            pivot = min(vector)
            if pivot not in basis:
                inverse = pow(vector[pivot], p - 2, p)
                vector = {i: (value * inverse) % p for i, value in vector.items()}
                basis[pivot] = vector
                break
            factor = vector[pivot]
            pivot_vector = basis[pivot]
            for i, value in pivot_vector.items():
                updated = (vector.get(i, 0) - factor * value) % p
                if updated:
                    vector[i] = updated
                else:
                    vector.pop(i, None)
    return len(basis), sorted(basis)


def cube_cells(n, dimension):
    cells = []
    for free in combinations(range(n), dimension):
        fixed = [i for i in range(n) if i not in free]
        for bits in product((0, 1), repeat=len(fixed)):
            base = [0] * n
            for i, bit in zip(fixed, bits):
                base[i] = bit
            cells.append((tuple(free), tuple(base)))
    return sorted(cells)


def cube_boundary_columns(n, dimension):
    lower = cube_cells(n, dimension - 1)
    lower_index = {cell: i for i, cell in enumerate(lower)}
    columns = []
    for free, base in cube_cells(n, dimension):
        col = {}
        for position, coordinate in enumerate(free):
            reduced = tuple(i for i in free if i != coordinate)
            base_zero = list(base)
            base_zero[coordinate] = 0
            base_one = list(base)
            base_one[coordinate] = 1
            face_zero = (reduced, tuple(base_zero))
            face_one = (reduced, tuple(base_one))
            sign = 1 if position % 2 == 0 else -1
            col[lower_index[face_one]] = sign
            col[lower_index[face_zero]] = -sign
        columns.append(col)
    return columns


def columns_compose_to_zero(upper_columns, lower_columns):
    for upper in upper_columns:
        total = {}
        for face, sign in upper.items():
            for row, value in lower_columns[face].items():
                total[row] = total.get(row, 0) + sign * value
        if any(total.values()):
            return False
    return True


def audit():
    vertices, edges, triangles, tetrahedra, adjacency = six_hundred_cell_facets()
    local_incidence = verify_local_incidence(
        vertices, edges, triangles, tetrahedra, adjacency
    )
    b1 = simplicial_boundary_columns(edges, [(i,) for i in range(120)])
    b2 = simplicial_boundary_columns(triangles, edges)
    tetrahedron_orientations = {
        tetrahedron: tetrahedron_orientation_sign(vertices, tetrahedron)
        for tetrahedron in tetrahedra
    }
    b3 = simplicial_boundary_columns(
        tetrahedra, triangles, orientations=tetrahedron_orientations
    )
    orientation_check = verify_coherent_boundary_orientation(
        triangles, tetrahedra, b3
    )
    assert boundary_squared_is_zero(triangles, edges, b1)
    assert boundary_squared_is_zero(tetrahedra, triangles, b2)

    ranks_600 = [rank_mod_p(matrix) for matrix in (b1, b2, b3)]

    q_edges = cube_boundary_columns(6, 1)
    q_squares = cube_boundary_columns(6, 2)
    q_edge_pairs = [tuple(sorted(column)) for column in q_edges]
    assert graph_is_connected(64, q_edge_pairs), "Q6 1-skeleton must be connected"
    assert columns_compose_to_zero(q_squares, q_edges)
    q_ranks = [rank_mod_p(q_edges)[0], rank_mod_p(q_squares)[0]]

    result = {
        "field_for_ranks": f"F_{PRIME}",
        "600_cell": {
            "cells_by_dimension": [len(vertices), len(edges), len(triangles), len(tetrahedra)],
            "boundary_matrix_shapes": [[120, 720], [720, 1200], [1200, 600]],
            "chain_identities_over_Z": ["B1*B2=0", "B2*B3=0"],
            "local_incidence": local_incidence,
            "coherent_outward_orientation": orientation_check,
            "modular_ranks": [rank for rank, _ in ranks_600],
            "pivot_rows": [pivots for _, pivots in ranks_600],
            "betti_numbers_if_ranks_lift_to_Q": [1, 0, 0, 1],
        },
        "Q6_2_skeleton": {
            "cells_by_dimension": [64, 192, 240],
            "one_skeleton_connected": True,
            "boundary_matrix_shapes": [[64, 192], [192, 240]],
            "chain_identity_over_Z": "d1*d2=0",
            "modular_ranks": q_ranks,
            "betti_numbers_over_Q_if_ranks_lift": [1, 0, 111],
        },
    }
    assert result["600_cell"]["cells_by_dimension"] == [120, 720, 1200, 600]
    assert result["600_cell"]["modular_ranks"] == [119, 601, 599]
    assert result["Q6_2_skeleton"]["modular_ranks"] == [63, 129]
    return result


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))

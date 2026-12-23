#!/usr/bin/env python3
"""Exact S4 x S4-equivariant octahedral product model for the Q6 36D carrier.

The six points are the 2-subsets of {0,1,2,3}; complementary pairs are
opposite vertices of an octahedron. Its boundary is a triangulated S^2.
The product of two such boundaries is a regular CW model of S^2 x S^2.
All incidence, chain, group-action and homology calculations are exact.
"""
from __future__ import annotations

from fractions import Fraction
from itertools import combinations, permutations

FOUR = tuple(range(4))
S4 = tuple(permutations(FOUR))
POINTS = tuple(combinations(FOUR, 2))
POINT_INDEX = {point: i for i, point in enumerate(POINTS)}
OPPOSITE = {
    i: POINT_INDEX[tuple(x for x in FOUR if x not in point)]
    for i, point in enumerate(POINTS)
}
FACTOR_CELLS = (
    tuple((i,) for i in range(6)),
    tuple(edge for edge in combinations(range(6), 2)
          if OPPOSITE[edge[0]] != edge[1]),
    tuple(face for face in combinations(range(6), 3)
          if all(OPPOSITE[a] != b for a, b in combinations(face, 2))),
)
FACTOR_INDEX = tuple({cell: i for i, cell in enumerate(cells)}
                     for cells in FACTOR_CELLS)


def permutation_sign(p):
    inversions = sum(p[i] > p[j] for i in range(4)
                     for j in range(i + 1, 4))
    return -1 if inversions % 2 else 1


def det3(a):
    return (
        a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1])
        - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0])
        + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0])
    )


def mapped_point(point, p):
    return tuple(sorted(p[x] for x in point))


def factor_action(p, dimension):
    """Source cell index -> (target cell index, orientation sign)."""
    cells = FACTOR_CELLS[dimension]
    index = FACTOR_INDEX[dimension]
    action = []
    for cell in cells:
        if dimension == 0:
            mapped_vertex = POINT_INDEX[mapped_point(POINTS[cell[0]], p)]
            mapped, sign = (mapped_vertex,), 1
        else:
            image = [
                POINT_INDEX[mapped_point(POINTS[v], p)] for v in cell
            ]
            mapped = tuple(sorted(image))
            inversions = sum(image[i] > image[j]
                             for i in range(len(image))
                             for j in range(i + 1, len(image)))
            sign = -1 if inversions % 2 else 1
        action.append((index[mapped], sign))
    return tuple(action)


def factor_boundary(dimension):
    """Boundary columns: one list of (row, coefficient) per upper cell."""
    if dimension == 0:
        return tuple(() for _ in FACTOR_CELLS[0])
    lower_index = FACTOR_INDEX[dimension - 1]
    columns = []
    for cell in FACTOR_CELLS[dimension]:
        if dimension == 1:
            terms = (((cell[1],), 1), ((cell[0],), -1))
        else:
            a, b, c = cell
            terms = (((b, c), 1), ((a, c), -1), ((a, b), 1))
        columns.append(tuple((lower_index[face], coefficient)
                             for face, coefficient in terms))
    return tuple(columns)


FACTOR_BOUNDARY = ((), factor_boundary(1), factor_boundary(2))


def product_cells(dimension):
    cells = []
    for left_dimension in range(3):
        right_dimension = dimension - left_dimension
        if 0 <= right_dimension < 3:
            for left_index in range(len(FACTOR_CELLS[left_dimension])):
                for right_index in range(len(FACTOR_CELLS[right_dimension])):
                    cells.append((left_dimension, left_index,
                                  right_dimension, right_index))
    return tuple(cells)


PRODUCT_CELLS = tuple(product_cells(k) for k in range(5))
PRODUCT_INDEX = tuple({cell: i for i, cell in enumerate(cells)}
                      for cells in PRODUCT_CELLS)


def product_boundary(dimension):
    """Boundary columns for the tensor-product cellular chain complex."""
    if dimension == 0:
        return tuple(() for _ in PRODUCT_CELLS[0])
    lower_index = PRODUCT_INDEX[dimension - 1]
    columns = []
    for left_dim, left_cell, right_dim, right_cell in PRODUCT_CELLS[dimension]:
        terms = {}
        if left_dim:
            for row, coefficient in FACTOR_BOUNDARY[left_dim][left_cell]:
                target = (left_dim - 1, row, right_dim, right_cell)
                target_row = lower_index[target]
                terms[target_row] = terms.get(target_row, 0) + coefficient
        if right_dim:
            for row, coefficient in FACTOR_BOUNDARY[right_dim][right_cell]:
                target = (left_dim, left_cell, right_dim - 1, row)
                target_row = lower_index[target]
                signed = ((-1) ** left_dim) * coefficient
                terms[target_row] = terms.get(target_row, 0) + signed
        columns.append(tuple((row, value) for row, value in sorted(terms.items())
                             if value))
    return tuple(columns)


PRODUCT_BOUNDARY = tuple(product_boundary(k) for k in range(5))


def boundary_squared_is_zero(dimension):
    if dimension < 2:
        return True
    lower_columns = PRODUCT_BOUNDARY[dimension - 1]
    for column in PRODUCT_BOUNDARY[dimension]:
        accumulated = {}
        for middle_row, coefficient in column:
            for row, lower_coefficient in lower_columns[middle_row]:
                accumulated[row] = (accumulated.get(row, 0)
                                    + coefficient * lower_coefficient)
        if any(accumulated.values()):
            return False
    return True


def dense_matrix(nrows, columns):
    matrix = [[0 for _ in range(len(columns))] for _ in range(nrows)]
    for col, entries in enumerate(columns):
        for row, coefficient in entries:
            matrix[row][col] = coefficient
    return matrix


def rank_over_q(matrix):
    """Exact Gaussian elimination over Q."""
    if not matrix:
        return 0
    a = [[Fraction(value) for value in row] for row in matrix]
    nrows, ncols = len(a), len(a[0])
    pivot_row = 0
    for col in range(ncols):
        pivot = next((r for r in range(pivot_row, nrows) if a[r][col]), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        scale = a[pivot_row][col]
        for j in range(col, ncols):
            a[pivot_row][j] /= scale
        for row in range(pivot_row + 1, nrows):
            factor = a[row][col]
            if factor:
                for j in range(col, ncols):
                    a[row][j] -= factor * a[pivot_row][j]
        pivot_row += 1
        if pivot_row == nrows:
            break
    return pivot_row


def signed_octahedral_matrix(p):
    """S4 action on the three pairs of opposite octahedron vertices."""
    matrix = [[0, 0, 0] for _ in range(3)]
    for source_axis in range(3):
        image = POINT_INDEX[mapped_point(POINTS[source_axis], p)]
        if image < 3:
            target_axis, sign = image, 1
        else:
            target_axis, sign = OPPOSITE[image], -1
        matrix[target_axis][source_axis] = sign
    return tuple(tuple(row) for row in matrix)


def face_orientation_cycle():
    """Oriented fundamental 2-cycle from the signed-coordinate realization."""
    coordinates = []
    for i in range(6):
        vector = [0, 0, 0]
        if i < 3:
            vector[i] = 1
        else:
            vector[OPPOSITE[i]] = -1
        coordinates.append(tuple(vector))
    cycle = {}
    for face_index, face in enumerate(FACTOR_CELLS[2]):
        a, b, c = (coordinates[v] for v in face)
        determinant = (
            a[0] * (b[1] * c[2] - b[2] * c[1])
            - a[1] * (b[0] * c[2] - b[2] * c[0])
            + a[2] * (b[0] * c[1] - b[1] * c[0])
        )
        assert determinant in (-1, 1)
        cycle[face_index] = determinant
    signed_boundary = [0] * len(FACTOR_CELLS[1])
    for column, entries in enumerate(FACTOR_BOUNDARY[2]):
        for row, coefficient in entries:
            signed_boundary[row] += cycle[column] * coefficient
    assert signed_boundary == [0] * len(signed_boundary)
    return cycle


def action_on_product_cell(p_action, q_action, cell):
    left_dim, left_index, right_dim, right_index = cell
    left_target, left_sign = p_action[left_dim][left_index]
    right_target, right_sign = q_action[right_dim][right_index]
    target = (left_dim, left_target, right_dim, right_target)
    return target, left_sign * right_sign


def check_equivariance():
    factor_actions = {
        p: tuple(factor_action(p, k) for k in range(3)) for p in S4
    }
    for p in S4:
        for q in S4:
            p_action, q_action = factor_actions[p], factor_actions[q]
            actions = []
            for dimension, cells in enumerate(PRODUCT_CELLS):
                level = []
                for cell in cells:
                    target, sign = action_on_product_cell(
                        p_action, q_action, cell
                    )
                    level.append((PRODUCT_INDEX[dimension][target], sign))
                actions.append(tuple(level))

            for dimension in range(1, 5):
                source_boundary = PRODUCT_BOUNDARY[dimension]
                target_boundary = PRODUCT_BOUNDARY[dimension]
                lower_action = actions[dimension - 1]
                upper_action = actions[dimension]
                for source_column, source_terms in enumerate(source_boundary):
                    target_column, upper_sign = upper_action[source_column]
                    lhs = {
                        row: upper_sign * coefficient
                        for row, coefficient in target_boundary[target_column]
                    }
                    rhs = {}
                    for source_row, coefficient in source_terms:
                        target_row, lower_sign = lower_action[source_row]
                        rhs[target_row] = rhs.get(target_row, 0) + (
                            coefficient * lower_sign
                        )
                    if {k: v for k, v in lhs.items() if v} != {
                        k: v for k, v in rhs.items() if v
                    }:
                        return False

    cycle = face_orientation_cycle()
    for p in S4:
        action = factor_actions[p][2]
        image_cycle = {}
        for source_face, coefficient in cycle.items():
            target_face, orientation_sign = action[source_face]
            image_cycle[target_face] = coefficient * orientation_sign
        expected = permutation_sign(p)
        if image_cycle != {face: expected * coefficient
                           for face, coefficient in cycle.items()}:
            return False
        if det3(signed_octahedral_matrix(p)) != expected:
            return False
    return True


def run_audit():
    assert tuple(len(cells) for cells in FACTOR_CELLS) == (6, 12, 8)
    assert tuple(len(cells) for cells in PRODUCT_CELLS) == (36, 144, 240, 192, 64)
    assert all(boundary_squared_is_zero(k) for k in range(2, 5))

    ranks = {
        k: rank_over_q(dense_matrix(len(PRODUCT_CELLS[k - 1]),
                                    PRODUCT_BOUNDARY[k]))
        for k in range(1, 5)
    }
    betti = [
        len(PRODUCT_CELLS[0]) - ranks[1],
        len(PRODUCT_CELLS[1]) - ranks[1] - ranks[2],
        len(PRODUCT_CELLS[2]) - ranks[2] - ranks[3],
        len(PRODUCT_CELLS[3]) - ranks[3] - ranks[4],
        len(PRODUCT_CELLS[4]) - ranks[4],
    ]
    euler = sum((1 if k % 2 == 0 else -1) * len(PRODUCT_CELLS[k])
                for k in range(5))

    vertex_orbit = set()
    for p in S4:
        for q in S4:
            left = POINT_INDEX[mapped_point(POINTS[0], p)]
            right = POINT_INDEX[mapped_point(POINTS[0], q)]
            vertex_orbit.add((left, right))

    assert len(vertex_orbit) == 36
    assert len(S4) ** 2 // len(vertex_orbit) == 16
    assert ranks == {1: 35, 2: 109, 3: 129, 4: 63}
    assert betti == [1, 0, 2, 0, 1]
    assert euler == 4
    assert check_equivariance()

    return {
        "factor": "octahedron boundary S^2",
        "factor_f_vector": [6, 12, 8],
        "factor_orientation_character": "sign of S4",
        "product": "S^2 x S^2",
        "product_f_vector_C0_to_C4": [36, 144, 240, 192, 64],
        "product_boundary_ranks_d1_to_d4": {
            str(k): ranks[k] for k in range(1, 5)
        },
        "betti_numbers_H0_to_H4_over_Q": betti,
        "euler_characteristic": euler,
        "group": "S4 x S4",
        "group_order": 576,
        "vertex_orbit_size": len(vertex_orbit),
        "vertex_stabilizer_order": 16,
        "cellular_boundary_equivariance_all_group_elements": True,
        "homology_orientation_characters": {
            "H0": "trivial",
            "H2": "sign-left + sign-right",
            "H4": "sign-left tensor sign-right",
        },
        "Q6_36D_carrier": (
            "the 36-point vertex permutation module is the tensor product "
            "of the two six-point S4 permutation modules"
        ),
        "evidence": "EXACT_CERTIFICATE",
        "scope_boundary": (
            "This realizes the 36D tensor carrier as the vertex module of an "
            "S4 x S4-equivariant 4-manifold. It is not the raw Q6 cubical "
            "2-skeleton, not the Q6 cubical 4-skeleton, and not the genus-3 "
            "Klein quartic."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(run_audit(), indent=2))

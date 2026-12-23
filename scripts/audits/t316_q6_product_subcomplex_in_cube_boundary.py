#!/usr/bin/env python3
"""Exact inclusion of boundary-cube x boundary-cube in boundary of the 6-cube.

Only Python's standard library is used. Cells are oriented by increasing
coordinate order. The product orientation is left factor followed by right.
"""
import itertools
import json


def factor_cells():
    """All proper faces of I^3, represented by (free_coords, fixed_signs)."""
    cells = []
    for free_count in range(3):
        for free in itertools.combinations(range(3), free_count):
            fixed_coords = [i for i in range(3) if i not in free]
            for signs in itertools.product((-1, 1), repeat=len(fixed_coords)):
                fixed = [None] * 3
                for i, sign in zip(fixed_coords, signs):
                    fixed[i] = sign
                cells.append((tuple(free), tuple(fixed)))
    return cells


def product_cell(left, right):
    lf, ls = left
    rf, rs = right
    free = tuple(lf) + tuple(i + 3 for i in rf)
    fixed = tuple(ls) + tuple(rs)
    return (free, fixed)


def all_cube_boundary_cells():
    """All proper faces of I^6, grouped by dimension."""
    by_degree = [[] for _ in range(6)]
    for free_count in range(6):
        for free in itertools.combinations(range(6), free_count):
            fixed_coords = [i for i in range(6) if i not in free]
            for signs in itertools.product((-1, 1), repeat=len(fixed_coords)):
                fixed = [None] * 6
                for i, sign in zip(fixed_coords, signs):
                    fixed[i] = sign
                by_degree[free_count].append((tuple(free), tuple(fixed)))
    return by_degree


def product_cells():
    factors = factor_cells()
    by_degree = [[] for _ in range(5)]
    for left in factors:
        for right in factors:
            cell = product_cell(left, right)
            by_degree[len(cell[0])].append(cell)
    return by_degree


def factor_boundary(cell):
    free, fixed = cell
    terms = []
    for position, coordinate in enumerate(free):
        for sign, coefficient in ((1, (-1) ** position),
                                  (-1, -((-1) ** position))):
            new_free = tuple(i for i in free if i != coordinate)
            new_fixed = list(fixed)
            new_fixed[coordinate] = sign
            terms.append(((new_free, tuple(new_fixed)), coefficient))
    return terms


def ambient_boundary(cell):
    free, fixed = cell
    terms = []
    for position, coordinate in enumerate(free):
        for sign, coefficient in ((1, (-1) ** position),
                                  (-1, -((-1) ** position))):
            new_free = tuple(i for i in free if i != coordinate)
            new_fixed = list(fixed)
            new_fixed[coordinate] = sign
            terms.append(((new_free, tuple(new_fixed)), coefficient))
    return terms


def product_boundary(cell):
    free, fixed = cell
    left_free = tuple(i for i in free if i < 3)
    right_free = tuple(i - 3 for i in free if i >= 3)
    left_fixed = tuple(fixed[:3])
    right_fixed = tuple(fixed[3:])
    left, right = (left_free, left_fixed), (right_free, right_fixed)
    terms = []
    for face, coefficient in factor_boundary(left):
        terms.append((product_cell(face, right), coefficient))
    for face, coefficient in factor_boundary(right):
        terms.append((product_cell(left, face),
                      ((-1) ** len(left_free)) * coefficient))
    return terms


def matrix_for(cells_by_degree, degree, boundary_fn):
    source = cells_by_degree[degree]
    target = cells_by_degree[degree - 1]
    index = {cell: i for i, cell in enumerate(target)}
    matrix = [[0] * len(source) for _ in range(len(target))]
    for column, cell in enumerate(source):
        for face, coefficient in boundary_fn(cell):
            if face not in index:
                raise AssertionError("boundary face escaped the proposed subcomplex")
            matrix[index[face]][column] += coefficient
    return matrix


def run_audit():
    ambient = all_cube_boundary_cells()
    product = product_cells()
    ambient_counts = [len(cells) for cells in ambient]
    product_counts = [len(cells) for cells in product]
    assert ambient_counts == [64, 192, 240, 160, 60, 12]
    assert product_counts == [64, 192, 240, 144, 36]

    product_sets = [set(cells) for cells in product]
    # The product cells are exactly the ambient faces with at least one
    # fixed coordinate in each of the two coordinate triples.
    for degree in range(5):
        expected = {
            cell for cell in ambient[degree]
            if any(cell[1][i] is not None for i in range(3))
            and any(cell[1][i] is not None for i in range(3, 6))
        }
        assert product_sets[degree] == expected

    matrix_nnz = []
    for degree in range(1, 5):
        ambient_restricted = matrix_for(product, degree, ambient_boundary)
        factorized_product = matrix_for(product, degree, product_boundary)
        assert ambient_restricted == factorized_product
        matrix_nnz.append(sum(x != 0 for row in factorized_product for x in row))

    # Every 6-cube vertex occurs exactly once: all 6 coordinates are fixed.
    vertices = product[0]
    assert len(vertices) == 64 and len(set(vertices)) == 64
    return {
        "status": "EXACT_CERTIFICATE",
        "ambient_6_cube_boundary_cell_counts_C0_to_C5": ambient_counts,
        "product_subcomplex_cell_counts_C0_to_C4": product_counts,
        "omitted_ambient_cells_C3_C4_C5": [
            ambient_counts[3] - product_counts[3],
            ambient_counts[4] - product_counts[4],
            ambient_counts[5]
        ],
        "all_64_6_cube_vertices_included_once": True,
        "subcomplex_rule": "at least one fixed coordinate in each coordinate triple",
        "boundary_comparison": "factorized tensor boundary equals restriction of ambient 6-cube boundary",
        "product_boundary_nonzero_entries_C1_to_C4": matrix_nnz,
        "ambient_boundary_comparison_degrees": [1, 2, 3, 4],
        "topology": "product of two cube boundaries, S^2 x S^2, embedded as a 4D subcomplex of S^5"
    }


if __name__ == "__main__":
    print(json.dumps(run_audit(), sort_keys=True, indent=2))

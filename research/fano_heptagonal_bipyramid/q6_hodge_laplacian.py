"""Exact standard-cellular Hodge audit for Q6 -> Q3.

All cell bases are orthonormal. Integer sparse matrices make every
identity and discrepancy exact, with no floating-point tolerance.
"""
from __future__ import annotations

from q6_cubical_chain_map import cubical_boundary, cubical_cells, quotient_cell

Sparse = dict[tuple[int, int], int]
Matrix = tuple[int, int, Sparse]


def transpose(a: Matrix) -> Matrix:
    return a[1], a[0], {(j, i): v for (i, j), v in a[2].items() if v}


def add(a: Matrix, b: Matrix) -> Matrix:
    if a[:2] != b[:2]:
        raise ValueError("matrix dimensions do not agree")
    out = dict(a[2])
    for key, value in b[2].items():
        out[key] = out.get(key, 0) + value
    return a[0], a[1], {key: value for key, value in out.items() if value}


def multiply(a: Matrix, b: Matrix) -> Matrix:
    if a[1] != b[0]:
        raise ValueError("matrix dimensions do not agree")
    by_row: dict[int, list[tuple[int, int]]] = {}
    for (i, j), value in b[2].items():
        by_row.setdefault(i, []).append((j, value))
    out: Sparse = {}
    for (i, k), left in a[2].items():
        for j, right in by_row.get(k, ()):
            out[(i, j)] = out.get((i, j), 0) + left * right
    return a[0], b[1], {key: value for key, value in out.items() if value}


def boundary_matrix(dimension: int, degree: int) -> Matrix:
    source = cubical_cells(dimension, degree)
    target = cubical_cells(dimension, degree - 1)
    target_index = {cell: i for i, cell in enumerate(target)}
    data: Sparse = {}
    for j, cell in enumerate(source):
        for face, coefficient in cubical_boundary(cell).items():
            data[(target_index[face], j)] = coefficient
    return len(target), len(source), data


def pullback_matrix(source_dimension: int, target_dimension: int,
                    degree: int) -> Matrix:
    source = cubical_cells(source_dimension, degree)
    target = cubical_cells(target_dimension, degree)
    target_index = {cell: i for i, cell in enumerate(target)}
    data: Sparse = {}
    for i, cell in enumerate(source):
        image, sign = quotient_cell(cell)
        if image is not None:
            data[(i, target_index[image])] = sign
    return len(source), len(target), data


def hodge_laplacian(dimension: int, degree: int) -> Matrix:
    """Delta_k = d_(k-1)d_(k-1)^* + d_k^*d_k, orthonormal cells."""
    count = len(cubical_cells(dimension, degree))
    result: Matrix = (count, count, {})
    if degree > 0:
        lower = boundary_matrix(dimension, degree)
        result = add(result, multiply(transpose(lower), lower))
    if degree < 2:
        upper = boundary_matrix(dimension, degree + 1)
        result = add(result, multiply(upper, transpose(upper)))
    return result


def discrepancy(a: Matrix, b: Matrix) -> dict[str, object]:
    if a[:2] != b[:2]:
        raise ValueError("matrix dimensions do not agree")
    keys = set(a[2]) | set(b[2])
    nonzero = [(key, a[2].get(key, 0) - b[2].get(key, 0))
               for key in keys
               if a[2].get(key, 0) != b[2].get(key, 0)]
    return {
        "equal": not nonzero,
        "nonzero_entries": len(nonzero),
        "max_absolute_entry": max((abs(v) for _, v in nonzero), default=0),
        "first_witness": min(nonzero) if nonzero else None,
    }


def audit_hodge_compatibility() -> dict[str, object]:
    pullbacks = [pullback_matrix(6, 3, k) for k in range(3)]
    source_boundaries = [boundary_matrix(6, k) for k in (1, 2)]
    target_boundaries = [boundary_matrix(3, k) for k in (1, 2)]

    cochain_checks = {}
    for degree in (0, 1):
        left = multiply(transpose(source_boundaries[degree]),
                        pullbacks[degree])
        right = multiply(pullbacks[degree + 1],
                         transpose(target_boundaries[degree]))
        cochain_checks[degree] = discrepancy(left, right)

    hodge_checks = {}
    for degree in range(3):
        left = multiply(hodge_laplacian(6, degree), pullbacks[degree])
        right = multiply(pullbacks[degree], hodge_laplacian(3, degree))
        hodge_checks[degree] = discrepancy(left, right)

    return {
        "inner_product": "standard orthonormal cubical cell bases",
        "cochain_pullback_commutes_with_d": all(
            item["equal"] for item in cochain_checks.values()),
        "cochain_checks_degrees_0_1": cochain_checks,
        "hodge_laplacian_intertwines_exactly_all_degrees": all(
            item["equal"] for item in hodge_checks.values()),
        "hodge_checks_degrees_0_1_2": hodge_checks,
    }


if __name__ == "__main__":
    from pprint import pprint
    pprint(audit_hodge_compatibility())

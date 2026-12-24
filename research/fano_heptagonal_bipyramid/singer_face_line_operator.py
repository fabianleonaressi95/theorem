"""Exact linear-operator audit for the bipyramid-face -> Fano-line map.

The 14 oriented face labels are ordered (N,0..6),(S,0..6); the seven
Fano-line labels are indexed by the Singer cycle.  The map sends both
faces over equatorial edge i to Fano line i.  This is a linear map of
labelled free modules, not a simplicial or cellular map.
"""
from __future__ import annotations

import json
from fractions import Fraction


def identity(n: int) -> list[list[int]]:
    return [[int(i == j) for j in range(n)] for i in range(n)]


def transpose(matrix: list[list[int]]) -> list[list[int]]:
    return [list(row) for row in zip(*matrix)]


def multiply(a: list[list[int]], b: list[list[int]]) -> list[list[int]]:
    if not a or not b or len(a[0]) != len(b):
        raise ValueError("incompatible matrix dimensions")
    return [
        [sum(a[i][k] * b[k][j] for k in range(len(b)))
         for j in range(len(b[0]))]
        for i in range(len(a))
    ]


def face_to_line_matrix() -> list[list[int]]:
    """P: Z^14 -> Z^7; P(e_Ni)=P(e_Si)=e_i."""
    p = [[0] * 14 for _ in range(7)]
    for i in range(7):
        p[i][i] = 1
        p[i][7 + i] = 1
    return p


def cyclic_permutation_matrix(n: int) -> list[list[int]]:
    """Column-action matrix e_j |-> e_(j+1 mod n)."""
    matrix = [[0] * n for _ in range(n)]
    for j in range(n):
        matrix[(j + 1) % n][j] = 1
    return matrix


def face_singer_matrix() -> list[list[int]]:
    """Singer rotation on the north and south 7-face orbits."""
    matrix = [[0] * 14 for _ in range(14)]
    for offset in (0, 7):
        for j in range(7):
            matrix[offset + (j + 1) % 7][offset + j] = 1
    return matrix


def pole_swap_matrix() -> list[list[int]]:
    """Exchange north and south faces without changing the base edge."""
    matrix = [[0] * 14 for _ in range(14)]
    for i in range(7):
        matrix[i][7 + i] = 1
        matrix[7 + i][i] = 1
    return matrix


def north_section_matrix() -> list[list[int]]:
    """Integral section J_N: Z^7 -> Z^14 selecting north faces."""
    matrix = [[0] * 7 for _ in range(14)]
    for i in range(7):
        matrix[i][i] = 1
    return matrix


def south_section_matrix() -> list[list[int]]:
    """Integral section J_S: Z^7 -> Z^14 selecting south faces."""
    matrix = [[0] * 7 for _ in range(14)]
    for i in range(7):
        matrix[7 + i][i] = 1
    return matrix


def kernel_basis_matrix() -> list[list[int]]:
    """Columns e_Ni - e_Si, an integral basis of ker(P)."""
    matrix = [[0] * 7 for _ in range(14)]
    for i in range(7):
        matrix[i][i] = 1
        matrix[7 + i][i] = -1
    return matrix


def exact_rank(matrix: list[list[int]]) -> int:
    """Gaussian elimination over Q; used only for this small exact matrix."""
    a = [[Fraction(value) for value in row] for row in matrix]
    rows, cols = len(a), len(a[0]) if a else 0
    pivot_row = 0
    for col in range(cols):
        pivot = next((r for r in range(pivot_row, rows) if a[r][col]), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        pivot_value = a[pivot_row][col]
        a[pivot_row] = [value / pivot_value for value in a[pivot_row]]
        for r in range(rows):
            if r != pivot_row and a[r][col]:
                factor = a[r][col]
                a[r] = [a[r][c] - factor * a[pivot_row][c]
                        for c in range(cols)]
        pivot_row += 1
        if pivot_row == rows:
            break
    return pivot_row


def matrix_equal(a: list[list[int]], b: list[list[int]]) -> bool:
    return a == b


def certificate() -> dict:
    p = face_to_line_matrix()
    p_t = transpose(p)
    r_faces = face_singer_matrix()
    r_lines = cyclic_permutation_matrix(7)
    swap = pole_swap_matrix()
    j_n = north_section_matrix()
    j_s = south_section_matrix()
    kernel = kernel_basis_matrix()
    gram = multiply(p, p_t)
    face_gram = multiply(p_t, p)
    twice_identity = [[2 * value for value in row] for row in identity(7)]
    twice_face_gram = [[2 * value for value in row] for row in face_gram]
    return {
        "operator_shape": [7, 14],
        "operator_rank_over_Q": exact_rank(p),
        "kernel_dimension_over_Q": 14 - exact_rank(p),
        "integral_kernel_basis_rank": exact_rank(kernel),
        "kernel_basis_annihilated": all(
            value == 0 for row in multiply(p, kernel) for value in row
        ),
        "surjective_over_Z_via_north_section": matrix_equal(
            multiply(p, j_n), identity(7)
        ),
        "surjective_over_Z_via_south_section": matrix_equal(
            multiply(p, j_s), identity(7)
        ),
        "singer_equivariance": matrix_equal(
            multiply(p, r_faces), multiply(r_lines, p)
        ),
        "pole_swap_invariance": matrix_equal(multiply(p, swap), p),
        "line_gram_is_twice_identity": matrix_equal(gram, twice_identity),
        "face_gram_scaled_projector": matrix_equal(
            multiply(face_gram, face_gram), twice_face_gram
        ),
        "face_module_decomposition": (
            "Z[C7] north-face copy + Z[C7] south-face copy; "
            "kernel is the anti-diagonal regular copy"
        ),
        "kernel_generators": "e_Ni - e_Si for i=0,...,6",
        "scope": (
            "exact equivariant homomorphism of free label modules; "
            "not a simplicial/cellular chain map because no boundary "
            "operator on the Fano-line target module is specified"
        ),
    }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2, sort_keys=True))

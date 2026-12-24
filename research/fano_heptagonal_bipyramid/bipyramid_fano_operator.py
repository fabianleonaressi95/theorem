"""Exact operator audit: bipyramid edge cochains -> Fano-line coordinates.

The Fano-line coordinates are indexed by the Singer cycle from T364.
This constructs T = P * delta_1 = P * boundary_2^T, where P sums the
north/south face cochains over the two faces above each equatorial edge.
All matrix entries and ranks are computed over the integers/rationals.
"""
from __future__ import annotations

import json
from fractions import Fraction

N, S = "N", "S"
VERTICES = (N, S) + tuple(f"v{i}" for i in range(7))
EDGES = tuple(
    [("eq", i) for i in range(7)]
    + [(N, i) for i in range(7)]
    + [(S, i) for i in range(7)]
)
FACES = tuple(
    [(N, i) for i in range(7)]
    + [(S, i) for i in range(7)]
)


def zero_matrix(rows: int, cols: int) -> list[list[int]]:
    return [[0 for _ in range(cols)] for _ in range(rows)]


def matmul(a: list[list[int]], b: list[list[int]]) -> list[list[int]]:
    if not a or not b or len(a[0]) != len(b):
        raise ValueError("incompatible matrix dimensions")
    return [
        [sum(a[i][k] * b[k][j] for k in range(len(b)))
         for j in range(len(b[0]))]
        for i in range(len(a))
    ]


def transpose(a: list[list[int]]) -> list[list[int]]:
    return [list(col) for col in zip(*a)]


def rank_q(a: list[list[int]]) -> int:
    """Exact Gaussian elimination over Q."""
    if not a:
        return 0
    m = [[Fraction(x) for x in row] for row in a]
    rows, cols = len(m), len(m[0])
    pivot_row = 0
    for col in range(cols):
        pivot = next((r for r in range(pivot_row, rows) if m[r][col]), None)
        if pivot is None:
            continue
        m[pivot_row], m[pivot] = m[pivot], m[pivot_row]
        scale = m[pivot_row][col]
        m[pivot_row] = [x / scale for x in m[pivot_row]]
        for r in range(rows):
            if r != pivot_row and m[r][col]:
                factor = m[r][col]
                m[r] = [x - factor * y
                        for x, y in zip(m[r], m[pivot_row])]
        pivot_row += 1
        if pivot_row == rows:
            break
    return pivot_row


def boundary_matrices() -> tuple[list[list[int]], list[list[int]]]:
    """Return d1:C1->C0 (9x21) and d2:C2->C1 (21x14)."""
    d1 = zero_matrix(len(VERTICES), len(EDGES))
    vertex_index = {v: i for i, v in enumerate(VERTICES)}
    edge_index = {e: i for i, e in enumerate(EDGES)}

    def add_oriented_edge(col: int, tail: str, head: str, coefficient: int):
        d1[vertex_index[tail]][col] -= coefficient
        d1[vertex_index[head]][col] += coefficient

    for i in range(7):
        add_oriented_edge(edge_index[("eq", i)], f"v{i}", f"v{(i + 1) % 7}", 1)
        add_oriented_edge(edge_index[(N, i)], N, f"v{i}", 1)
        add_oriented_edge(edge_index[(S, i)], S, f"v{i}", 1)

    d2 = zero_matrix(len(EDGES), len(FACES))
    face_index = {f: i for i, f in enumerate(FACES)}
    for i in range(7):
        j = (i + 1) % 7
        # North face orientation (N, v_i, v_{i+1}):
        # [N,v_i] + [v_i,v_{i+1}] - [N,v_{i+1}].
        col = face_index[(N, i)]
        d2[edge_index[(N, i)]][col] += 1
        d2[edge_index[("eq", i)]][col] += 1
        d2[edge_index[(N, j)]][col] -= 1

        # South face orientation (S, v_{i+1}, v_i):
        # [S,v_{i+1}] - [v_i,v_{i+1}] - [S,v_i].
        col = face_index[(S, i)]
        d2[edge_index[(S, j)]][col] += 1
        d2[edge_index[("eq", i)]][col] -= 1
        d2[edge_index[(S, i)]][col] -= 1
    return d1, d2


def face_pairing() -> list[list[int]]:
    """P:C2->Fano-line coordinates; sum the N/S faces over each i."""
    p = zero_matrix(7, 14)
    for i in range(7):
        p[i][i] = 1
        p[i][7 + i] = 1
    return p


def difference_operator() -> list[list[int]]:
    """Cycle difference D with (Dc)_i = c_i - c_{i+1}."""
    d = zero_matrix(7, 7)
    for i in range(7):
        d[i][i] = 1
        d[i][(i + 1) % 7] = -1
    return d


def edge_contrast_map() -> list[list[int]]:
    """C z = (z(N,v_i)-z(S,v_i))_i; equatorial edges map to zero."""
    c = zero_matrix(7, 21)
    edge_index = {e: i for i, e in enumerate(EDGES)}
    for i in range(7):
        c[i][edge_index[(N, i)]] = 1
        c[i][edge_index[(S, i)]] = -1
    return c


def certificate() -> dict:
    d1, d2 = boundary_matrices()
    p = face_pairing()
    delta1 = transpose(d2)
    t = matmul(p, delta1)
    d = difference_operator()
    c = edge_contrast_map()
    dc = matmul(d, c)

    row_sum = [sum(row) for row in t]
    column_sums = [sum(t[i][j] for i in range(7)) for j in range(21)]
    rank_t = rank_q(t)
    rank_d = rank_q(d)
    rank_c = rank_q(c)
    factorization = t == dc
    formula_rows = []
    for i in range(7):
        formula_rows.append({
            "line_index": i,
            "nonzero_edge_coefficients": {
                str(EDGES[j]): t[i][j] for j in range(21) if t[i][j]
            },
        })

    return {
        "dimensions": {
            "C0_vertices": 9, "C1_edges": 21, "C2_faces": 14,
            "P": [7, 14], "delta1": [14, 21], "T": [7, 21],
        },
        "boundary_squared_zero": matmul(d1, d2) == zero_matrix(9, 14),
        "face_pairing_has_two_preimages_per_line": all(
            sum(p[i][j] for j in range(14)) == 2 for i in range(7)
        ),
        "operator_equals_P_delta1": t == matmul(p, delta1),
        "factorization_T_equals_D_times_C": factorization,
        "rank_D": rank_d,
        "rank_C": rank_c,
        "rank_T_over_Q": rank_t,
        "kernel_dimension": 21 - rank_t,
        "image_dimension": rank_t,
        "every_output_has_coordinate_sum_zero": all(x == 0 for x in row_sum),
        "all_column_sums_zero": all(x == 0 for x in column_sums),
        "T_annihilates_equatorial_edges": all(
            t[i][j] == 0 for i in range(7) for j in range(7)
        ),
        "kernel_condition": (
            "z(N,v_i)-z(S,v_i) is constant in i; the 7 equatorial-edge "
            "coordinates are unrestricted"
        ),
        "image_condition": "the 7 line-indexed coordinates sum to zero",
        "row_formula": (
            "(Tz)_i = z(N,v_i)-z(N,v_{i+1})"
            "+z(S,v_{i+1})-z(S,v_i), indices modulo 7"
        ),
        "rows": formula_rows,
        "scope": (
            "exact rational linear operator from bipyramid edge cochains "
            "to Singer-indexed Fano-line coordinates; not the 7x7 Fano "
            "incidence matrix, not a cellular map from Q6, and not a "
            "Hodge-Laplacian intertwiner"
        ),
    }


if __name__ == "__main__":
    result = certificate()
    print(json.dumps(result, indent=2, sort_keys=True))
    checks = [
        result["boundary_squared_zero"],
        result["face_pairing_has_two_preimages_per_line"],
        result["operator_equals_P_delta1"],
        result["factorization_T_equals_D_times_C"],
        result["rank_D"] == 6,
        result["rank_C"] == 7,
        result["rank_T_over_Q"] == 6,
        result["kernel_dimension"] == 15,
        result["image_dimension"] == 6,
        result["every_output_has_coordinate_sum_zero"],
        result["all_column_sums_zero"],
        result["T_annihilates_equatorial_edges"],
    ]
    if not all(checks):
        raise SystemExit("T365 exact certificate FAILED")

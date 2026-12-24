"""Exact comparison of the Q6 cubical, Fano-incidence, and bipyramid-sheaf Laplacians.

All calculations use integer matrices and exact sparse arithmetic.  The
script deliberately distinguishes:
  * graph Laplacians on Q6 and Q3;
  * the Fano point-line incidence Gram matrix;
  * the degree-zero Laplacian of the weighted scalar sheaf on the
    heptagonal bipyramid.

The Q6 -> Q3 quotient is a chain map, but its pushforward does NOT
intertwine the ordinary cubical Hodge Laplacians.  The nonzero exact
commutators below are obstruction certificates, not numerical errors.
No map from the Q6 cubical cells to the bipyramid cells is asserted.
"""
from __future__ import annotations

from fractions import Fraction
from itertools import combinations

from fano_bipyramid_sheaf import (
    bipyramid, fano_lines, restriction_vertex_edge, sheaf_weights,
)
from q6_cubical_chain_map import quotient_cell, quotient_vertex
from q6_fano_quotient import audit_q6_fano_quotient


Sparse = list[dict[int, int]]


def cells(n: int, degree: int) -> tuple[tuple[int, tuple[int, ...]], ...]:
    out = []
    for axes in combinations(range(n), degree):
        for base in range(1 << n):
            if not any((base >> a) & 1 for a in axes):
                out.append((base, axes))
    return tuple(out)


def boundary(cell: tuple[int, tuple[int, ...]]) -> dict[tuple[int, tuple[int, ...]], int]:
    base, axes = cell
    out: dict[tuple[int, tuple[int, ...]], int] = {}
    for j, axis in enumerate(axes):
        remaining = tuple(a for a in axes if a != axis)
        lo, hi = (base, remaining), (base | (1 << axis), remaining)
        sign = (-1) ** j
        out[hi] = out.get(hi, 0) + sign
        out[lo] = out.get(lo, 0) - sign
    return {c: v for c, v in out.items() if v}


def transpose(a: Sparse, ncols: int) -> Sparse:
    out: Sparse = [{} for _ in range(ncols)]
    for i, row in enumerate(a):
        for j, value in row.items():
            out[j][i] = value
    return out


def multiply(a: Sparse, b: Sparse) -> Sparse:
    out: Sparse = [{} for _ in a]
    for i, row in enumerate(a):
        acc: dict[int, int] = {}
        for k, left in row.items():
            for j, right in b[k].items():
                acc[j] = acc.get(j, 0) + left * right
        out[i] = {j: v for j, v in acc.items() if v}
    return out


def add(a: Sparse, b: Sparse, sign: int = 1) -> Sparse:
    out: Sparse = []
    for ra, rb in zip(a, b):
        row = dict(ra)
        for j, value in rb.items():
            row[j] = row.get(j, 0) + sign * value
        out.append({j: v for j, v in row.items() if v})
    return out


def boundary_matrix(n: int, degree: int) -> Sparse:
    lower, upper = cells(n, degree - 1), cells(n, degree)
    index = {cell: i for i, cell in enumerate(lower)}
    out: Sparse = [{} for _ in lower]
    for j, cell in enumerate(upper):
        for face, value in boundary(cell).items():
            i = index[face]
            out[i][j] = value
    return out


def quotient_matrix(degree: int) -> Sparse:
    source, target = cells(6, degree), cells(3, degree)
    target_index = {cell: i for i, cell in enumerate(target)}
    out: Sparse = [{} for _ in target]
    for j, cell in enumerate(source):
        image, sign = quotient_cell(cell)
        if image is not None:
            out[target_index[image]][j] = sign
    return out


def hodge_laplacian(n: int, degree: int) -> Sparse:
    size = len(cells(n, degree))
    result: Sparse = [{} for _ in range(size)]
    if degree >= 1:
        lower = boundary_matrix(n, degree)
        result = add(result, multiply(transpose(lower, size), lower))
    if degree < 2:
        upper = boundary_matrix(n, degree + 1)
        result = add(result, multiply(upper, transpose(upper, len(cells(n, degree + 1)))))
    return result


def residual_summary(a: Sparse) -> tuple[int, int, int]:
    values = [abs(v) for row in a for v in row.values()]
    return (len(values), max(values, default=0), sum(v * v for v in values))


def matrix_equal(a: Sparse, b: Sparse) -> bool:
    return all(ra == rb for ra, rb in zip(a, b))


def fano_incidence_gram() -> tuple[bool, tuple[int, int]]:
    points = tuple(range(1, 8))
    lines = tuple(sorted(fano_lines(), key=lambda line: tuple(sorted(line))))
    incidence: Sparse = []
    for point in points:
        incidence.append({j: 1 for j, line in enumerate(lines) if point in line})
    gram = multiply(incidence, transpose(incidence, len(lines)))
    expected: Sparse = []
    for i in range(7):
        expected.append({j: (3 if i == j else 1) for j in range(7)})
    # 2I+J has eigenvalue 9 on the all-ones vector and 2 on its
    # six-dimensional orthogonal complement.
    return matrix_equal(gram, expected), (9, 2)


def exact_rank(a: Sparse, ncols: int) -> int:
    dense = [[Fraction(row.get(j, 0)) for j in range(ncols)] for row in a]
    pivot_row = 0
    for col in range(ncols):
        pivot = next((r for r in range(pivot_row, len(dense))
                      if dense[r][col] != 0), None)
        if pivot is None:
            continue
        dense[pivot_row], dense[pivot] = dense[pivot], dense[pivot_row]
        scale = dense[pivot_row][col]
        dense[pivot_row] = [v / scale for v in dense[pivot_row]]
        for r in range(len(dense)):
            if r != pivot_row and dense[r][col] != 0:
                factor = dense[r][col]
                dense[r] = [x - factor * y
                            for x, y in zip(dense[r], dense[pivot_row])]
        pivot_row += 1
        if pivot_row == len(dense):
            break
    return pivot_row


def bipyramid_sheaf_degree_zero() -> dict[str, int | bool]:
    vertices, edges, _faces = bipyramid()
    vertex_list = tuple(sorted(vertices))
    edge_list = tuple(sorted(edges, key=lambda e: tuple(sorted(e))))
    weights = sheaf_weights()
    d0: Sparse = []
    for edge in edge_list:
        u, v = sorted(edge)
        row = {
            vertex_list.index(u): -restriction_vertex_edge(u, edge, weights),
            vertex_list.index(v): restriction_vertex_edge(v, edge, weights),
        }
        d0.append(row)
    lap = multiply(transpose(d0, len(vertex_list)), d0)
    trace = sum(lap[i].get(i, 0) for i in range(len(vertex_list)))
    kernel_vector = [weights[v] for v in vertex_list]
    kernel_check = all(
        sum(value * kernel_vector[j] for j, value in row.items()) == 0
        for row in d0
    )
    return {
        "bipyramid_sheaf_vertices": len(vertex_list),
        "bipyramid_sheaf_edges": len(edge_list),
        "sheaf_d0_rank": exact_rank(d0, len(vertex_list)),
        "sheaf_laplacian_trace": trace,
        "sheaf_kernel_is_weight_vector": kernel_check,
        "sheaf_h0_dimension": len(vertex_list) - exact_rank(d0, len(vertex_list)),
    }


def audit() -> dict[str, object]:
    quotient = audit_q6_fano_quotient()
    p = {k: quotient_matrix(k) for k in range(3)}

    # Pullback on vertex functions is P_0^T, and this one DOES intertwine
    # the graph Laplacians with the exact factor 2.
    p0_t = transpose(p[0], 64)
    l6_0 = hodge_laplacian(6, 0)
    l3_0 = hodge_laplacian(3, 0)
    pullback_left = multiply(l6_0, p0_t)
    pullback_right = multiply(p0_t, l3_0)
    graph_intertwining = matrix_equal(
        pullback_left,
        [{j: 2 * v for j, v in row.items()} for row in pullback_right],
    )

    # Pushforward P_k is a chain map but does not intertwine the Hodge
    # Laplacians. Record exact commutator sizes in degrees 0,1,2.
    commutators = {}
    chain_map = {}
    for degree in (1, 2):
        p_lower = p[degree - 1]
        b6 = boundary_matrix(6, degree)
        b3 = boundary_matrix(3, degree)
        chain_map[degree] = matrix_equal(
            multiply(p_lower, b6), multiply(b3, p[degree])
        )
    for degree in range(3):
        left = multiply(hodge_laplacian(3, degree), p[degree])
        right = multiply(p[degree], hodge_laplacian(6, degree))
        comm = add(left, right, sign=-1)
        nnz, max_abs, frobenius_squared = residual_summary(comm)
        commutators[degree] = {
            "nonzero_entries": nnz,
            "max_absolute_entry": max_abs,
            "frobenius_norm_squared": frobenius_squared,
        }

    fano_ok, fano_eigenvalues = fano_incidence_gram()
    sheaf = bipyramid_sheaf_degree_zero()
    return {
        "q6_to_fano_linear_quotient_verified": quotient["diagonal_gl_equivariance"]
            and quotient["each_fiber_has_eight_states"],
        "q6_to_q3_chain_map_degrees_1_2": chain_map,
        "q6_to_q3_graph_laplacian_pullback_intertwines_with_factor_2":
            graph_intertwining,
        "pushforward_hodge_laplacian_commutators": commutators,
        "pushforward_hodge_intertwining_all_degrees":
            all(v["nonzero_entries"] == 0 for v in commutators.values()),
        "fano_incidence_gram_equals_2I_plus_J": fano_ok,
        "fano_incidence_gram_eigenvalues": {
            "9_multiplicity_1": fano_eigenvalues[0],
            "2_multiplicity_6": fano_eigenvalues[1],
        },
        "bipyramid_scalar_sheaf_degree_zero": sheaf,
        "warning_no_cellular_map_q6_to_bipyramid": True,
    }


if __name__ == "__main__":
    for key, value in audit().items():
        print(f"{key}: {value}")

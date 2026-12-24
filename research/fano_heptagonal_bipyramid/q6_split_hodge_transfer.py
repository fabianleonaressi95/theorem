"""Exact split-Hodge transfer for the cellular quotient Q6 -> Q3.

The quotient chain map p and its coordinate section s satisfy p s = I.
On cochains P=p^T and R=s^T, hence R P=I.  The metric

    G_lambda = R^T R + lambda (I - P R)^T (I - P R), lambda > 0,

makes im(P) orthogonal to ker(R), makes P an isometry, and gives
P^*=R.  Since P and R are cochain maps, the weighted Hodge Laplacian
on Q6 intertwines with the standard Hodge Laplacian on Q3.

All certificates below are exact sparse-integer identities at lambda=1.
The proof in the accompanying note establishes the whole lambda>0 family.
"""
from __future__ import annotations

from q6_cubical_chain_map import cubical_cells, quotient_cell, section_cell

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


def scale(a: Matrix, scalar: int) -> Matrix:
    return a[0], a[1], {
        key: scalar * value for key, value in a[2].items() if scalar * value
    }


def subtract(a: Matrix, b: Matrix) -> Matrix:
    return add(a, scale(b, -1))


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


def identity(n: int) -> Matrix:
    return n, n, {(i, i): 1 for i in range(n)}


def equal(a: Matrix, b: Matrix) -> bool:
    return a[:2] == b[:2] and a[2] == b[2]


def boundary_matrix(dimension: int, degree: int) -> Matrix:
    """Boundary C_degree -> C_(degree-1), in canonical cell bases."""
    source = cubical_cells(dimension, degree)
    target = cubical_cells(dimension, degree - 1)
    target_index = {cell: i for i, cell in enumerate(target)}
    data: Sparse = {}
    from q6_cubical_chain_map import cubical_boundary
    for j, cell in enumerate(source):
        for face, coefficient in cubical_boundary(cell).items():
            data[(target_index[face], j)] = coefficient
    return len(target), len(source), data


def coboundary_matrix(dimension: int, degree: int) -> Matrix:
    """d_k: C^k -> C^(k+1), the transpose of the cellular boundary."""
    return transpose(boundary_matrix(dimension, degree + 1))


def pullback_matrix(degree: int) -> Matrix:
    """P_k=p^*: C^k(Q3) -> C^k(Q6)."""
    source = cubical_cells(6, degree)
    target = cubical_cells(3, degree)
    target_index = {cell: i for i, cell in enumerate(target)}
    data: Sparse = {}
    for i, cell in enumerate(source):
        image, sign = quotient_cell(cell)
        if image is not None:
            data[(i, target_index[image])] = sign
    return len(source), len(target), data


def retraction_matrix(degree: int) -> Matrix:
    """R_k=s^*: C^k(Q6) -> C^k(Q3), restriction to y=0 section."""
    source = cubical_cells(6, degree)
    target = cubical_cells(3, degree)
    source_index = {cell: i for i, cell in enumerate(source)}
    data: Sparse = {}
    for i, cell in enumerate(target):
        lifted = section_cell(cell)
        data[(i, source_index[lifted])] = 1
    return len(target), len(source), data


def metric_matrix(degree: int, lam: int = 1) -> Matrix:
    """Integer Gram matrix G_lam; lam>0 is required."""
    if lam <= 0:
        raise ValueError("lambda must be positive")
    p = pullback_matrix(degree)
    r = retraction_matrix(degree)
    e = multiply(p, r)
    q = subtract(identity(p[0]), e)
    return add(multiply(transpose(r), r),
               scale(multiply(transpose(q), q), lam))


def audit_split_hodge_transfer() -> dict[str, object]:
    p = {k: pullback_matrix(k) for k in range(3)}
    r = {k: retraction_matrix(k) for k in range(3)}
    g = {k: metric_matrix(k, 1) for k in range(3)}
    e = {k: multiply(p[k], r[k]) for k in range(3)}

    section_checks = {
        k: equal(multiply(r[k], p[k]), identity(p[k][1]))
        for k in range(3)
    }
    projector_checks = {
        k: equal(multiply(e[k], e[k]), e[k])
        for k in range(3)
    }
    metric_symmetry = {
        k: equal(g[k], transpose(g[k])) for k in range(3)
    }
    metric_isometry = {
        k: equal(multiply(transpose(p[k]), multiply(g[k], p[k])),
                 identity(p[k][1]))
        for k in range(3)
    }
    adjoint_certificate = {
        k: equal(multiply(g[k], p[k]), transpose(r[k]))
        for k in range(3)
    }

    cochain_checks = {}
    retraction_cochain_checks = {}
    projector_cochain_checks = {}
    weighted_adjoint_checks = {}
    for k in (0, 1):
        d6 = coboundary_matrix(6, k)
        d3 = coboundary_matrix(3, k)
        cochain_checks[k] = equal(multiply(d6, p[k]),
                                  multiply(p[k + 1], d3))
        retraction_cochain_checks[k] = equal(multiply(d3, r[k]),
                                             multiply(r[k + 1], d6))
        projector_cochain_checks[k] = equal(
            multiply(d6, e[k]), multiply(e[k + 1], d6)
        )
        # Weak-form identity equivalent to d_6^* P = P d_3^*:
        # d_6^T G_(k+1) P_(k+1) = G_k P_k d_3^T.
        weighted_adjoint_checks[k] = equal(
            multiply(transpose(d6), multiply(g[k + 1], p[k + 1])),
            multiply(multiply(g[k], p[k]), transpose(d3)),
        )

    off_diagonal_entries = {
        k: sum(1 for (i, j) in g[k][2] if i != j) for k in range(3)
    }

    return {
        "lambda_tested_exactly": 1,
        "lambda_family": "all real lambda > 0 by the positive-definite decomposition proof",
        "section_retraction_RP_identity": section_checks,
        "idempotent_projector_PR": projector_checks,
        "cochain_pullback_commutes_with_d": cochain_checks,
        "cochain_retraction_commutes_with_d": retraction_cochain_checks,
        "projector_commutes_with_d": projector_cochain_checks,
        "metric_is_symmetric": metric_symmetry,
        "pullback_is_isometric": metric_isometry,
        "pullback_adjoint_is_retraction": adjoint_certificate,
        "weighted_adjoint_intertwining_weak_form": weighted_adjoint_checks,
        "metric_off_diagonal_entries": off_diagonal_entries,
        "metric_is_diagonal_in_standard_cell_basis": {
            k: off_diagonal_entries[k] == 0 for k in range(3)
        },
        "all_exact_certificates_pass": all(section_checks.values())
        and all(projector_checks.values())
        and all(cochain_checks.values())
        and all(retraction_cochain_checks.values())
        and all(projector_cochain_checks.values())
        and all(metric_symmetry.values())
        and all(metric_isometry.values())
        and all(adjoint_certificate.values())
        and all(weighted_adjoint_checks.values()),
    }


if __name__ == "__main__":
    from pprint import pprint
    pprint(audit_split_hodge_transfer())

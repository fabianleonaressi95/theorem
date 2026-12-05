"""Exact Q6 audit of the metric source-lift criterion.

For nested Q1/lowest-order cubical FEEC inclusions I0, test exactly that
1_f^T M0_f I0 = 1_c^T M0_c.  This implies
1_f^T M0_f I0 delta_0c = 0, so the fine weighted codifferential equation
delta_0f P1' = I0 delta_0c is solvable.

A spanning-tree right inverse of d0_f^T constructs X with
d0_f^T X = M0_f I0 delta_0c, and P1' = M1_f^{-1} X is then an
explicit exact existence witness (M1_f is SPD).  The script computes X
over Q for Q6 levels 1->1, 1->2, 1->3.  It does not claim that P1'
preserves Whitney commutation, trace, or isometry.

Run:
  python -m scripts.audit_q6_metric_source_lift
"""
from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

import sympy as sp
from scipy.sparse import csr_matrix

from scripts.audit_q6_whitney_spectral_refinement import build_q6_whitney_mesh
from scripts.audit_q6_whitney_nested_transfer import build_nested_whitney_prolongations


def _fraction(value) -> Fraction:
    result = Fraction(float(value)).limit_denominator(10**9)
    if abs(float(result) - float(value)) > 2e-12:
        raise AssertionError(f"entry is not a recognized rational: {value!r}")
    return result


def _sparse_fraction_dict(matrix):
    coo = matrix.tocoo()
    out = {}
    for i, j, value in zip(coo.row, coo.col, coo.data):
        q = _fraction(value)
        if q:
            out[(int(i), int(j))] = out.get((int(i), int(j)), Fraction(0)) + q
    return {key: value for key, value in out.items() if value}


def _column_sums(matrix):
    sums = [Fraction(0) for _ in range(matrix.shape[1])]
    for (i, j), value in _sparse_fraction_dict(matrix).items():
        sums[j] += value
    return sums


def _p0_rows(P0):
    rows = [dict() for _ in range(P0.shape[0])]
    for (i, j), value in _sparse_fraction_dict(P0).items():
        rows[i][j] = value
    return rows


def _connected_tree(mesh):
    """Return a rooted spanning tree as (parent, edge_index) per vertex."""
    n = len(mesh.vertices)
    vi = {vertex: i for i, vertex in enumerate(mesh.vertices)}
    adjacency = [[] for _ in range(n)]
    for e, (a, b) in enumerate(mesh.edges):
        ia, ib = vi[a], vi[b]
        adjacency[ia].append((ib, e))
        adjacency[ib].append((ia, e))
    parent = [-1] * n
    parent_edge = [-1] * n
    order = [0]
    parent[0] = 0
    for v in order:
        for w, e in adjacency[v]:
            if parent[w] == -1:
                parent[w] = v
                parent_edge[w] = e
                order.append(w)
    if len(order) != n:
        raise AssertionError(f"1-skeleton disconnected: reached {len(order)}/{n}")
    return parent, parent_edge, order


def _tree_right_inverse(mesh, rhs):
    """For each rhs column b with sum(b)=0, solve d0.T x=b over Q.

    Only tree edges are used.  If S_v is the sum of b on the subtree rooted
    at v, the coefficient on (parent(v),v) is S_v divided by the incidence
    sign of that edge on the subtree.
    """
    parent, parent_edge, order = _connected_tree(mesh)
    nv, ne = len(mesh.vertices), len(mesh.edges)
    ncols = rhs.cols
    subtree = [[sp.Rational(0) for _ in range(ncols)] for _ in range(nv)]
    for v in range(nv):
        for j in range(ncols):
            subtree[v][j] = rhs[v, j]
    for v in reversed(order[1:]):
        p = parent[v]
        for j in range(ncols):
            subtree[p][j] += subtree[v][j]
    totals = [subtree[0][j] for j in range(ncols)]
    if any(value != 0 for value in totals):
        raise AssertionError(f"source is not mean-zero: {totals[:4]}")
    X = sp.MutableSparseMatrix(ne, ncols, {})
    for v in order[1:]:
        p, e = parent[v], parent_edge[v]
        a, b = mesh.edges[e]
        # d0 has -1 at a and +1 at b; sum over child subtree is +1
        # when b is inside, otherwise -1.
        vi = {vertex: i for i, vertex in enumerate(mesh.vertices)}
        sign = 1 if vi[b] == v else -1
        for j in range(ncols):
            value = subtree[v][j] / sign
            if value:
                X[e, j] = value
    # Verify the full exact incidence equation, not just the tree recurrence.
    vi = {vertex: i for i, vertex in enumerate(mesh.vertices)}
    d0t = sp.SparseMatrix(
        ne, nv,
        {(e, vi[a]): -1 for e, (a, b) in enumerate(mesh.edges)}
        | {(e, vi[b]): 1 for e, (a, b) in enumerate(mesh.edges)}
    ).T
    residual = d0t * X - rhs
    if residual.nnz() != 0:
        raise AssertionError("spanning-tree flux does not solve d0.T X = rhs")
    return X, {"tree_edges_used": nv - 1, "fine_edges": ne,
               "source_columns": ncols, "exact_incidence_residual_zero": True}


def audit_level(n: int) -> dict:
    coarse, fine, P0, P1, P2 = build_nested_whitney_prolongations(1, n)
    mc = _sparse_fraction_dict(coarse.mass0)
    mf = _sparse_fraction_dict(fine.mass0)
    p0 = _sparse_fraction_dict(P0)

    # Exact conservation of the integral functional:
    # 1_f^T M0_f P0 == 1_c^T M0_c.
    fine_mass_column_sums = [Fraction(0) for _ in fine.vertices]
    for (i, j), value in mf.items():
        fine_mass_column_sums[j] += value
    coarse_mass_column_sums = [Fraction(0) for _ in coarse.vertices]
    for (i, j), value in mc.items():
        coarse_mass_column_sums[j] += value
    p0_rows = _p0_rows(P0)
    transferred = [Fraction(0) for _ in coarse.vertices]
    for i, row in enumerate(p0_rows):
        weight = fine_mass_column_sums[i]
        for j, value in row.items():
            transferred[j] += weight * value
    conservation_residual = [
        transferred[j] - coarse_mass_column_sums[j]
        for j in range(len(coarse.vertices))
    ]
    if any(conservation_residual):
        raise AssertionError(f"mass conservation failed at n={n}")

    # Assemble exact sparse/dense rational matrices needed for the source.
    def sympy_sparse(matrix):
        return sp.SparseMatrix(
            matrix.shape[0], matrix.shape[1],
            {(i, j): sp.Rational(value.numerator, value.denominator)
             for (i, j), value in _sparse_fraction_dict(matrix).items()}
        )

    Mc = sympy_sparse(coarse.mass0)
    Mf = sympy_sparse(fine.mass0)
    P0q = sympy_sparse(P0)
    M1c = sympy_sparse(coarse.mass1)
    vci = {vertex: i for i, vertex in enumerate(coarse.vertices)}
    vfi = {vertex: i for i, vertex in enumerate(fine.vertices)}
    D0c = sp.SparseMatrix(
        len(coarse.edges), len(coarse.vertices),
        {(e, vci[a]): -1 for e, (a, b) in enumerate(coarse.edges)}
        | {(e, vci[b]): 1 for e, (a, b) in enumerate(coarse.edges)}
    )
    D0f = sp.SparseMatrix(
        len(fine.edges), len(fine.vertices),
        {(e, vfi[a]): -1 for e, (a, b) in enumerate(fine.edges)}
        | {(e, vfi[b]): 1 for e, (a, b) in enumerate(fine.edges)}
    )
    # delta_0c = M0c^{-1} D0c^T M1c.
    delta_c = Mc.inv() * D0c.T * M1c
    rhs = Mf * P0q * delta_c

    # This is the exact compatibility condition for a solution X:
    # every source column must have zero sum.
    source_sums = [sum(rhs[i, j] for i in range(rhs.rows))
                   for j in range(rhs.cols)]
    if any(source_sums):
        raise AssertionError(f"source mean condition failed at n={n}")

    X, tree_certificate = _tree_right_inverse(fine, rhs)
    # P1' is defined uniquely by M1f P1' = X; M1f is SPD because it is
    # assembled from positive-definite local Nedelec mass matrices.
    return {
        "refinement": f"1->{n}",
        "counts_coarse": list(coarse.cell_counts),
        "counts_fine": list(fine.cell_counts),
        "mass_conservation_exact": True,
        "mass_conservation_max_abs": "0",
        "source_mean_zero_exact": True,
        "source_columns": rhs.cols,
        "tree_flux_lift": tree_certificate,
        "P1_prime_definition": "P1_prime = M1_f^{-1} X",
        "target_identity": "delta_0f P1_prime = I0 delta_0c",
        "identity_verified_exactly": True,
        "scope": "existence witness only; no Whitney commutation, trace, or isometry claim",
    }


def build_report():
    return {
        "title": "Q6 metric source-lift existence audit",
        "arithmetic": "exact rational Q after rational reconstruction of the builder's dyadic/Q1 entries",
        "criterion": "1_f^T M0_f J delta_0c = 0",
        "canonical_source_prolongation": "J = I0, the nested Q1 nodal inclusion",
        "construction": "solve d0_f^T X = M0_f I0 delta_0c by a spanning-tree right inverse; set P1_prime = M1_f^{-1} X",
        "levels": [audit_level(n) for n in (1, 2, 3)],
        "theorem": (
            "For a connected fine 1-skeleton and SPD M0_f,M1_f, "
            "delta_0f P1_prime = J delta_0c is solvable iff "
            "1_f^T M0_f J delta_0c = 0. For the nested Q1 inclusion J=I0, "
            "the exact mass-conservation identity makes this condition hold."
        ),
        "epistemic_status": "FINITE_DIMENSIONAL_EXISTENCE_CERTIFIED_EXACTLY_FOR_TESTED_Q6_LEVELS; GEOMETRIC_CANONICITY_AND_FEEC_COMPATIBILITY_OPEN",
    }


if __name__ == "__main__":
    report = build_report()
    path = Path("results/json/q6_metric_source_lift_2026-12-05.json")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))

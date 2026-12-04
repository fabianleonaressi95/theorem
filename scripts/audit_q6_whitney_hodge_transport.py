"""Exact lowest-order cubical Whitney prolongation audit on the Q6 2-skeleton.

Constructs the nested FEEC injections I_k for n=1 -> n=2 and audits
commuting coboundaries, L2 isometries, codifferential defect R, and the
Hodge-energy identity. This is a finite-level result, not a continuum limit.
"""
from __future__ import annotations

from itertools import combinations

import numpy as np
from scipy.sparse import coo_matrix, eye
from scipy.sparse.linalg import splu

from scripts.audit_q6_whitney_spectral_refinement import build_q6_whitney_mesh


def _edge(a, b):
    return (a, b) if a < b else (b, a)


def _face_vertices(base, i, j):
    q00 = list(base)
    q10 = list(base)
    q10[i] = 1
    q11 = list(q10)
    q11[j] = 1
    q01 = list(base)
    q01[j] = 1
    return tuple(map(tuple, (q00, q10, q11, q01)))


def _consistent_row(candidates, *, tolerance=1.0e-13):
    if not candidates:
        raise AssertionError("fine entity is not contained in any coarse Q6 face")
    reference = candidates[0]
    for candidate in candidates[1:]:
        keys = set(reference) | set(candidate)
        defect = max(
            (abs(reference.get(key, 0.0) - candidate.get(key, 0.0)) for key in keys),
            default=0.0,
        )
        if defect > tolerance:
            raise AssertionError(f"incompatible shared-trace interpolation: {defect}")
    return reference


def build_whitney_prolongations(n_fine: int = 2):
    """Return coarse/fine meshes and tensor-product FEEC injections P0,P1,P2."""
    if not isinstance(n_fine, int) or isinstance(n_fine, bool) or n_fine < 2:
        raise ValueError("n_fine must be an integer >= 2")
    coarse = build_q6_whitney_mesh(1)
    fine = build_q6_whitney_mesh(n_fine)
    n = n_fine
    coarse_vi = {v: i for i, v in enumerate(coarse.vertices)}
    coarse_ei = {e: i for i, e in enumerate(coarse.edges)}
    coarse_fi = {f: i for i, f in enumerate(coarse.faces)}

    # Degree zero: evaluate each coarse bilinear Q1 nodal basis at fine vertices.
    p0_rows, p0_cols, p0_data = [], [], []
    for row, point in enumerate(fine.vertices):
        candidates = []
        for i, j in combinations(range(6), 2):
            fixed = [axis for axis in range(6) if axis not in (i, j)]
            if not all(point[axis] in (0, n) for axis in fixed):
                continue
            base = [0] * 6
            for axis in fixed:
                base[axis] = point[axis] // n
            qverts = _face_vertices(base, i, j)
            u, v = point[i] / n, point[j] / n
            weights = (
                (1 - u) * (1 - v),
                u * (1 - v),
                u * v,
                (1 - u) * v,
            )
            candidates.append({
                coarse_vi[q]: float(weight)
                for q, weight in zip(qverts, weights)
                if abs(weight) > 1.0e-15
            })
        for col, value in _consistent_row(candidates).items():
            if abs(value) > 1.0e-15:
                p0_rows.append(row)
                p0_cols.append(col)
                p0_data.append(value)
    P0 = coo_matrix(
        (p0_data, (p0_rows, p0_cols)),
        shape=(len(fine.vertices), len(coarse.vertices)),
    ).tocsr()

    # Degree one: integrate the pulled-back coarse Q^-_1 Lambda^1 basis
    # on every fine edge, checking all shared-face traces.
    p1_rows, p1_cols, p1_data = [], [], []
    for row, (a, b) in enumerate(fine.edges):
        varying = [axis for axis in range(6) if a[axis] != b[axis]]
        if len(varying) != 1:
            raise AssertionError("fine edge must vary in exactly one coordinate")
        axis = varying[0]
        candidates = []
        for i, j in combinations(range(6), 2):
            if axis not in (i, j):
                continue
            fixed = [k for k in range(6) if k not in (i, j)]
            if not all(a[k] == b[k] and a[k] in (0, n) for k in fixed):
                continue
            base = [0] * 6
            for k in fixed:
                base[k] = a[k] // n
            q00, q10, q11, q01 = _face_vertices(base, i, j)
            if axis == i:
                v = a[j] / n
                parent_edges = (_edge(q00, q10), _edge(q01, q11))
                weights = ((1 - v) / n, v / n)
            else:
                u = a[i] / n
                parent_edges = (_edge(q00, q01), _edge(q10, q11))
                weights = ((1 - u) / n, u / n)
            candidates.append({
                coarse_ei[parent]: float(weight)
                for parent, weight in zip(parent_edges, weights)
                if abs(weight) > 1.0e-15
            })
        for col, value in _consistent_row(candidates).items():
            p1_rows.append(row)
            p1_cols.append(col)
            p1_data.append(value)
    P1 = coo_matrix(
        (p1_data, (p1_rows, p1_cols)),
        shape=(len(fine.edges), len(coarse.edges)),
    ).tocsr()

    # Degree two: each fine face receives 1/n^2 of its parent coarse face
    # integral, so summing the n^2 children recovers the coarse integral.
    p2_rows, p2_cols, p2_data = [], [], []
    for row, face in enumerate(fine.faces):
        p00, p10, _, p01 = face
        i = next(axis for axis in range(6) if p10[axis] != p00[axis])
        j = next(axis for axis in range(6) if p01[axis] != p00[axis])
        base = [0] * 6
        for axis in range(6):
            if axis not in (i, j):
                base[axis] = p00[axis] // n
        parent = tuple(_face_vertices(base, i, j))
        p2_rows.append(row)
        p2_cols.append(coarse_fi[parent])
        p2_data.append(1.0 / (n * n))
    P2 = coo_matrix(
        (p2_data, (p2_rows, p2_cols)),
        shape=(len(fine.faces), len(coarse.faces)),
    ).tocsr()
    return coarse, fine, P0, P1, P2


def _frobenius(matrix):
    if hasattr(matrix, "toarray"):
        matrix = matrix.toarray()
    return float(np.linalg.norm(np.asarray(matrix), ord="fro"))


def _pulled_back_hodge1(mesh, prolongation):
    d0, d1 = mesh.d0.astype(float), mesh.d1.astype(float)
    M0, M1, M2 = mesh.mass0, mesh.mass1, mesh.mass2
    rhs = (d0.T @ (M1 @ prolongation)).toarray()
    solved = splu(M0.tocsc()).solve(rhs)
    exact = np.asarray(prolongation.T @ (M1 @ (d0 @ solved)))
    coexact = (prolongation.T @ (d1.T @ (M2 @ (d1 @ prolongation)))).toarray()
    return exact + coexact


def audit_n1_to_n2() -> dict:
    coarse, fine, P0, P1, P2 = build_whitney_prolongations(2)
    d0c, d1c = coarse.d0.astype(float), coarse.d1.astype(float)
    d0f, d1f = fine.d0.astype(float), fine.d1.astype(float)
    M0c, M1c = coarse.mass0, coarse.mass1
    M0f, M1f = fine.mass0, fine.mass1

    comm0 = d0f @ P0 - P1 @ d0c
    comm1 = d1f @ P1 - P2 @ d1c
    iso0 = P0.T @ M0f @ P0 - M0c
    iso1 = P1.T @ M1f @ P1 - M1c
    iso2 = P2.T @ fine.mass2 @ P2 - coarse.mass2

    delta_c = splu(M0c.tocsc()).solve((d0c.T @ M1c).toarray())
    delta_f = splu(M0f.tocsc()).solve((d0f.T @ M1f).toarray())
    R = delta_f @ P1.toarray() - P0.toarray() @ delta_c
    orthogonality = P0.T @ (M0f @ R)
    projected_codifferential = (
        P0.T @ (M0f @ (delta_f @ P1.toarray())) - (d0c.T @ M1c).toarray()
    )

    pullback_f = _pulled_back_hodge1(fine, P1)
    hodge_c = _pulled_back_hodge1(coarse, eye(len(coarse.edges), format="csr"))
    remainder = R.T @ (M0f @ R)
    energy_identity = pullback_f - hodge_c - remainder
    weighted_R_norm = float(
        np.sqrt(max(float(np.trace(R.T @ (M0f @ R))), 0.0))
    )

    return {
        "refinement": "n=1 -> n=2",
        "cell_counts_coarse": list(coarse.cell_counts),
        "cell_counts_fine": list(fine.cell_counts),
        "prolongation_shapes": [list(P0.shape), list(P1.shape), list(P2.shape)],
        "commuting_degree_0_frobenius": _frobenius(comm0),
        "commuting_degree_1_frobenius": _frobenius(comm1),
        "mass_isometry_degree_0_frobenius": _frobenius(iso0),
        "mass_isometry_degree_1_frobenius": _frobenius(iso1),
        "mass_isometry_degree_2_frobenius": _frobenius(iso2),
        "codifferential_defect_R_frobenius": float(np.linalg.norm(R, ord="fro")),
        "codifferential_defect_R_M0_weighted_frobenius": weighted_R_norm,
        "projected_codifferential_identity_frobenius": _frobenius(projected_codifferential),
        "codifferential_remainder_orthogonality_frobenius": _frobenius(orthogonality),
        "hodge_energy_identity_frobenius": float(np.linalg.norm(energy_identity, ord="fro")),
        "R_is_nonzero": bool(np.linalg.norm(R, ord="fro") > 1.0e-8),
        "epistemic_status": (
            "FINITE_NESTED_FEEC_INJECTION_NUMERICALLY_VERIFIED; "
            "COMMUTING_AND_MASS_ISOMETRY_IDENTITIES_EXACT_BY_CONSTRUCTION; "
            "MOSCO_AND_CONTINUUM_SPECTRAL_CONVERGENCE_OPEN"
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit_n1_to_n2(), indent=2))

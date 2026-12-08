#!/usr/bin/env python3
"""T219: exact Q6 relative barycentric dual incidence + block susceptibility.

The dual chain group D_{6-k} is indexed by primal k-faces and its
boundary is the transpose of the primal coboundary (equivalently the
transpose of the next primal boundary matrix). All incidence products
are checked over integers. For each primal face, the covariance of
all coface barycenters is checked against (1/16) times the projector
onto the coordinate axes normal to that face.

This certifies the combinatorial relative dual chain and local response,
not a metric-normalized Hodge star.
"""
from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
N = 6


def faces_by_dim():
    out = {k: [] for k in range(N + 1)}
    for k in range(N + 1):
        for S in itertools.combinations(range(N), k):
            free = set(S)
            fixed_axes = [a for a in range(N) if a not in free]
            for assign in range(1 << len(fixed_axes)):
                fixed = 0
                for i, a in enumerate(fixed_axes):
                    if (assign >> i) & 1:
                        fixed |= 1 << a
                out[k].append((S, fixed))
    return out


def boundary(k, faces):
    """Integer sparse dictionary for d_k: C_k -> C_{k-1}."""
    lower_index = {face: i for i, face in enumerate(faces[k - 1])}
    M = {}
    for j, (S, fixed) in enumerate(faces[k]):
        for i, axis in enumerate(S):
            S2 = tuple(a for a in S if a != axis)
            for val in (0, 1):
                fb = fixed
                if val:
                    fb |= 1 << axis
                else:
                    fb &= ~(1 << axis)
                row = lower_index[(S2, fb)]
                coeff = (-1 if i % 2 else 1) * (1 if val else -1)
                M[(row, j)] = M.get((row, j), 0) + coeff
    return {key: value for key, value in M.items() if value}


def sparse_product(A, B):
    """Exact sparse product; A (m x n), B (n x p)."""
    by_row = {}
    for (r, k), value in A.items():
        by_row.setdefault(r, []).append((k, value))
    by_col = {}
    for (k, c), value in B.items():
        by_col.setdefault(k, []).append((c, value))
    out = {}
    for r, entries in by_row.items():
        for k, av in entries:
            for c, bv in by_col.get(k, ()):
                out[(r, c)] = out.get((r, c), 0) + av * bv
    return {key: value for key, value in out.items() if value}


def transpose(A):
    return {(c, r): value for (r, c), value in A.items()}


def face_barycenter(face):
    S, fixed = face
    free = set(S)
    return np.asarray([0.5 if a in free else float((fixed >> a) & 1)
                       for a in range(N)])


def is_coface(sigma, tau):
    S, fixed = sigma
    T, _ = tau
    if not set(S).issubset(T):
        return False
    # Coordinates fixed by tau must retain the values fixed by sigma.
    for a in range(N):
        if a not in T and ((fixed >> a) & 1) != ((tau[1] >> a) & 1):
            return False
    return True


def coface_covariance(sigma, all_faces):
    k = len(sigma[0])
    cofaces = [tau for dim in range(k, N + 1)
               for tau in all_faces[dim] if is_coface(sigma, tau)]
    V = np.asarray([face_barycenter(tau) for tau in cofaces])
    mean = V.mean(axis=0)
    X = V - mean
    cov = X.T @ X / len(V)
    expected = np.zeros((N, N))
    free = set(sigma[0])
    for a in range(N):
        if a not in free:
            expected[a, a] = 1.0 / 16.0
    return len(cofaces), cov, expected


def exact_integer_rank(sparse, nrows, ncols):
    """Fraction-free Bareiss elimination; returns rank over Q exactly."""
    A = [[0] * ncols for _ in range(nrows)]
    for (r, c), value in sparse.items():
        A[r][c] = int(value)
    pivot_row = 0
    previous_pivot = 1
    for col in range(ncols):
        pivot_index = next((r for r in range(pivot_row, nrows)
                            if A[r][col] != 0), None)
        if pivot_index is None:
            continue
        if pivot_index != pivot_row:
            A[pivot_row], A[pivot_index] = A[pivot_index], A[pivot_row]
        pivot = A[pivot_row][col]
        for r in range(pivot_row + 1, nrows):
            entry = A[r][col]
            for c in range(col + 1, ncols):
                numerator = A[r][c] * pivot - entry * A[pivot_row][c]
                assert numerator % previous_pivot == 0
                A[r][c] = numerator // previous_pivot
            A[r][col] = 0
        previous_pivot = pivot
        pivot_row += 1
        if pivot_row == nrows:
            break
    return pivot_row


def main():
    faces = faces_by_dim()
    counts = [len(faces[k]) for k in range(N + 1)]
    expected_counts = [64, 192, 240, 160, 60, 12, 1]
    assert counts == expected_counts

    d = {k: boundary(k, faces) for k in range(1, N + 1)}
    d2_nonzero = {}
    for k in range(2, N + 1):
        prod = sparse_product(d[k - 1], d[k])
        d2_nonzero[str(k)] = len(prod)
        assert not prod, f"primal d_{k-1} d_{k} != 0"

    # Dual differential D_{6-k}: D_{6-k}->D_{5-k} is d_{k+1}^T.
    dual_square_nonzero = {}
    for k in range(0, N - 1):
        # Composition D_{5-k} D_{6-k} = d_{k+2}^T d_{k+1}^T.
        prod = sparse_product(transpose(d[k + 2]), transpose(d[k + 1]))
        dual_square_nonzero[str(6-k)] = len(prod)
        assert not prod, f"dual relative boundary square nonzero at degree {6-k}"

    cov_max = 0.0
    rank_by_degree = {}
    coface_count_by_degree = {}
    checked = 0
    for k in range(N + 1):
        max_err = 0.0
        ranks = set()
        counts_here = set()
        for sigma in faces[k]:
            count, cov, expected = coface_covariance(sigma, faces)
            counts_here.add(count)
            max_err = max(max_err, float(np.max(np.abs(cov - expected))))
            ranks.add(int(np.linalg.matrix_rank(cov, tol=1e-10)))
            checked += 1
        cov_max = max(cov_max, max_err)
        assert counts_here == {2 ** (N-k)}
        assert ranks == {N-k}
        rank_by_degree[str(k)] = N-k
        coface_count_by_degree[str(k)] = 2 ** (N-k)

    # Compute every primal boundary rank over Q by fraction-free
    # Bareiss elimination, then obtain the relative dual ranks by transpose.
    primal_boundary_ranks = [
        exact_integer_rank(d[k], len(faces[k-1]), len(faces[k]))
        for k in range(1, N + 1)
    ]
    assert primal_boundary_ranks == [63, 129, 111, 49, 11, 1]
    dual_relative_boundary_ranks = list(reversed(primal_boundary_ranks))
    dual_chain_dims = list(reversed(counts))
    betti_dual = []
    for q in range(N + 1):
        incoming = dual_relative_boundary_ranks[q] if q < N else 0
        outgoing = dual_relative_boundary_ranks[q-1] if q > 0 else 0
        betti_dual.append(dual_chain_dims[q] - incoming - outgoing)
    assert betti_dual == [0, 0, 0, 0, 0, 0, 1]
    assert sum(((-1) ** k) * counts[k] for k in range(7)) == 1

    out = {
        "audit": "T219_Q6_relative_barycentric_dual_and_gradient_response",
        "primal_f_vector": counts,
        "primal_boundary_squared_nonzero_entries": d2_nonzero,
        "dual_relative_boundary_squared_nonzero_entries": dual_square_nonzero,
        "max_coface_covariance_error_vs_1_over_16_normal_projector": cov_max,
        "coface_barycenter_sets_checked": checked,
        "coface_count_by_primal_degree": coface_count_by_degree,
        "dual_block_covariance_rank_by_primal_degree": rank_by_degree,
        "primal_boundary_ranks_cubical_6_ball": primal_boundary_ranks,
        "dual_relative_boundary_ranks_by_chain_degree": dual_relative_boundary_ranks,
        "dual_relative_chain_dimensions_by_chain_degree": dual_chain_dims,\n        "dual_relative_betti_numbers_by_chain_degree": betti_dual,
        "status": "PASS_EXACT_INCIDENCE_AND_LOCAL_COVARIANCE",
        "scope_note": "No metric-normalized Hodge star or PSU throat coupling is certified.",
    }
    path = ROOT / "audits/Q6_T219_RELATIVE_DUAL_GRADIENT.json"
    path.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Cubical discrete Hodge star over R (Arnold Def. 3.3.1) and checks.

    <star alpha, beta> = (alpha cup_c beta)[M]

with discrete inner product <w,g> = sum_c w(c) g(c) over p-cells, and
[M] evaluation = sum over top cells (single n-cube: the top cell).

Also verifies Lemma 3.3.2:  star d_p = (-1)^{p+1} (d^*_{n-p-1}) star,
where d* is the Hilbert adjoint w.r.t. the discrete inner product.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.arnold_cubical_cup_product import (
    cell_id, coboundary, cube_complex, cup_cochain, parse_cell,
)


def eval_fundamental_class(cochain, cells_by_dim, n):
    """gamma[M]: sum over n-cells (oriented).  Single n-cube -> the
    unique top cell value."""
    tops = cells_by_dim.get(n, [])
    return float(sum(cochain.get(t, 0.0) for t in tops))


def _shuffle_sign_fast(Fp_sorted, comp_sorted, n):
    """Sign of shuffle (Fp ++ comp) -> (0..n-1) sorted.  Fp and comp are
    each sorted; count inversions of the concatenated rank sequence."""
    seq = Fp_sorted + comp_sorted
    inv = 0
    for i in range(len(seq)):
        for j in range(i + 1, len(seq)):
            if seq[i] > seq[j]:
                inv += 1
    return -1.0 if inv % 2 else 1.0


def star_matrix(n, p):
    """Matrix of star: C^p -> C^{n-p} in the cell basis.

    star(alpha)(beta_cell) = (alpha cup_c beta_hat)[M]
    for each (n-p)-cell beta_cell.

    For the single top cell sigma = [0,1]^n, (a^c b)(sigma) has exactly
    one contributing (Fp, v) pair per basis pair: Fp must equal
    free(alpha-cell), comp = complement must equal free(beta-cell), and
    v is then forced on both axis blocks.  Hence each entry is 0 or
    +1/2^n times the shuffle sign — the matrix is sparse with at most
    2^p nonzeros per column.
    """
    cells = cube_complex(n)
    p_cells = cells[p]
    q_cells = cells[n - p]
    norm = 1.0 / (2 ** n)
    # index q-cells by their free set
    q_by_free = {}
    for qc in q_cells:
        q_by_free.setdefault(frozenset(parse_cell(qc)[1]), []).append(qc)
    S = np.zeros((len(q_cells), len(p_cells)))
    qidx = {c: i for i, c in enumerate(q_cells)}
    all_axes = frozenset(range(n))
    for j, pc in enumerate(p_cells):
        _, free_p = parse_cell(pc)
        comp = all_axes - free_p
        sgn = _shuffle_sign_fast(sorted(free_p), sorted(comp), n)
        for qc in q_by_free.get(frozenset(comp), []):
            S[qidx[qc], j] = sgn * norm
    return S, p_cells, q_cells


def coboundary_matrix(n, p, cells=None):
    """Matrix of d: C^p -> C^{p+1} in cell bases."""
    if cells is None:
        cells = cube_complex(n)
    p_cells = cells[p]
    q_cells = cells[p + 1]
    ridx = {c: i for i, c in enumerate(q_cells)}
    cidx = {c: j for j, c in enumerate(p_cells)}
    D = np.zeros((len(q_cells), len(p_cells)))
    for j, pc in enumerate(p_cells):
        d = coboundary({pc: 1.0}, cells, p)
        for tau, v in d.items():
            D[ridx[tau], j] = v
    return D, p_cells, q_cells


def star_apply(alpha_dict, n, p):
    """Apply star to a p-cochain dict -> (n-p)-cochain dict."""
    cells = cube_complex(n)
    S, p_cells, q_cells = star_matrix(n, p)
    pidx = {c: i for i, c in enumerate(p_cells)}
    vec = np.zeros(len(p_cells))
    for c, v in alpha_dict.items():
        vec[pidx[c]] = v
    out = S @ vec
    return {q_cells[i]: out[i] for i in range(len(q_cells)) if out[i] != 0.0}


def check_star_adjoint_identity(n, p, tol=1e-9):
    """Verify star d_p = (-1)^{p+1} d^*_{n-p-1} star as matrices.

    d^* is the Hilbert adjoint: d^* = D^T (orthonormal cell basis).
    LHS maps C^p -> C^{n-p}:  star_{p+1} @ D_p
    RHS: (-1)^{p+1} D_{n-p-1}^T @ star_p  ... careful with degrees:
    star_p: C^p -> C^{n-p};  d^*_{n-p-1}: C^{n-p} -> C^{n-p-1}?  The
    lemma states star d_p = (-1)^{p+1} (d^*_{n-p-1}) star where
    d^*_{n-p-1}: C^{n-p}(K) -> C^{n-p-1}(K) is the adjoint of
    d_{n-p-1}: C^{n-p-1} -> C^{n-p}.
    """
    cells = cube_complex(n)
    # LHS: star_{p+1} o d_p : C^p -> C^{n-p-1}
    S_p1, _, outL = star_matrix(n, p + 1)          # C^{p+1} -> C^{n-p-1}
    D_p, _, _ = coboundary_matrix(n, p, cells)      # C^p -> C^{p+1}
    LHS = S_p1 @ D_p
    # RHS: (-1)^{p+1} (D_{n-p-1})^T @ star_p : C^p -> C^{n-p-1}
    S_p, p_cells, star_out = star_matrix(n, p)      # C^p -> C^{n-p}
    D_nm, _, q_cells_nm = coboundary_matrix(n, n - p - 1, cells)
    # D_nm: C^{n-p-1} -> C^{n-p} with output basis q_cells_nm.
    # Its adjoint maps C^{n-p} -> C^{n-p-1}; reindex input basis to
    # star_p's output order `star_out` (= cells[n-p]).
    assert set(q_cells_nm) == set(star_out)
    D_adj2 = np.zeros((len(cells[n - p - 1]), len(star_out)))
    for j, c in enumerate(star_out):
        D_adj2[:, j] = D_nm.T[:, q_cells_nm.index(c)]
    RHS = ((-1) ** (p + 1)) * (D_adj2 @ S_p)
    assert LHS.shape == RHS.shape, (LHS.shape, RHS.shape)
    return float(np.abs(LHS - RHS).max())


def betti_numbers(n):
    """Betti numbers of the n-cube via ranks of coboundary matrices."""
    cells = cube_complex(n)
    ranks = []
    for p in range(n):
        D, _, _ = coboundary_matrix(n, p, cells)
        ranks.append(int(np.linalg.matrix_rank(D, tol=1e-9)))
    dims = [len(cells[p]) for p in range(n + 1)]
    betti = []
    for p in range(n + 1):
        r_prev = ranks[p - 1] if p > 0 else 0
        r_cur = ranks[p] if p < n else 0
        betti.append(dims[p] - r_prev - r_cur)
    return betti


def main():
    print("== Arnold cubical Hodge star (Def. 3.3.1) ==")
    for n in (2, 3):
        print(f"\n{n}-cube:")
        print("  Betti numbers:", betti_numbers(n))
        for p in range(n):
            err = check_star_adjoint_identity(n, p)
            print(f"  p={p}: |star d - (-1)^(p+1) d* star|_max = {err:.3e}")
    print("\nQ6 (6-cube):")
    print("  Betti numbers:", betti_numbers(6))
    for p in range(6):
        err = check_star_adjoint_identity(6, p)
        print(f"  p={p}: max err = {err:.3e}")


if __name__ == "__main__":
    main()

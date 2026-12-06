#!/usr/bin/env python3
"""Metric Hodge star on harmonic 3-forms of T^6: S = M^{-1} P.

Whitney p-form mass matrix on the cubical torus factorizes per
free-axis set F (|F|=p): within a block,
M_F = sgn(F) * (S2^{x(n-p)} kron I_{2^p}) where
S2 = [[2/3,1/3],[1/3,2/3]] acts on vertex-level pairs (the factor 2
comes from summing the two edge indices of each complementary axis,
which flip the hat index) and I on edge-index pairs, because only
same-free-set, same-edge-index pairs have overlapping support.

S solves <star a, b>_M = (a cup b)[M], i.e. M star = P^T.
Checks on harmonic representatives: star^2 = -I (p=3, n=6) and
star^T M star = M (M-isometry).
"""
from __future__ import annotations

import itertools
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from scripts.arnold_hodge_torus import (
    orientation_signs, parse_tcell, torus_cells,
)
from scripts.arnold_poincare_pairing_t6 import (
    harmonic_basis, pairing_matrix,
)


def mass_matrix_cochain(cells, n, p):
    """Block-diagonal L2 mass matrix of Whitney p-forms on T^n.

    Returns dense (dim C^p)^2 matrix.  Only implemented/valid for the
    product structure where each axis is independently edge/vertex.
    """
    dim = len(cells[p])
    M = np.zeros((dim, dim))
    idx = {c: i for i, c in enumerate(cells[p])}
    # Per comp axis the containing top cells come in pairs (two edge
    # indices e' on that axis); the hat index flips with e'
    # (lambda = level XOR e'), and summing the two contributions gives
    # 2*g(l_i,l_j): S2 = 2*G = [[2/3,1/3],[1/3,2/3]].
    G = np.array([[2.0 / 3.0, 1.0 / 3.0],
                  [1.0 / 3.0, 2.0 / 3.0]])
    # group cells by free (edge) axis set
    blocks = {}
    for c in cells[p]:
        _, efree = parse_tcell(c)
        axes = frozenset(efree)
        blocks.setdefault(axes, []).append(c)
    for F, members in blocks.items():
        comp = sorted(set(range(n)) - set(F))
        # local index: vertex levels on comp axes (2^|comp|) x
        # edge indices on F axes (2^|F|)
        # order members canonically
        members.sort()
        k = len(members)
        # vertex-level Gram: kron of G over comp axes
        Gv = np.array([[1.0]])
        for _ in comp:
            Gv = np.kron(Gv, G)
        nv = 2 ** len(comp)
        ne = 2 ** len(F)
        assert k == nv * ne, (k, nv, ne)
        # member ordering: cell_id sorts vfix by axis then efree by
        # axis; vfix tuple order = comp axes sorted, efree = F sorted.
        # We must map member -> (level_bits, edge_bits).  levels are
        # in vfix (comp axes), eidx in efree (F axes); both sorted by
        # axis, matching kron order (last axis fastest? np.kron
        # ordering: first factor slowest).  Build index map carefully.
        pos = {a: i for i, a in enumerate(sorted(F))}
        cpos = {a: i for i, a in enumerate(comp)}
        # kron Gv: index bits ordered by comp axis order, first axis
        # = most significant.  cell vfix sorted by axis -> same order.
        level_index = {}
        edge_index = {}
        for m in members:
            vf, ef = parse_tcell(m)
            lb = 0
            for a in comp:
                lb = lb * 2 + vf[a]
            eb = 0
            for a in sorted(F):
                eb = eb * 2 + ef[a]
            level_index[m] = lb
            edge_index[m] = eb
        block = np.kron(Gv, np.eye(ne))
        for i, mi in enumerate(members):
            for j, mj in enumerate(members):
                # block index: level bits major, edge bits minor
                bi = level_index[mi] * ne + edge_index[mi]
                bj = level_index[mj] * ne + edge_index[mj]
                M[idx[mi], idx[mj]] = block[bi, bj]
    return M, idx


def shuffle_sign_F(Fsorted, n):
    """Sign of dx_{F} wedge dx_{F^c} -> dx_{0..n-1}."""
    comp = [a for a in range(n) if a not in Fsorted]
    seq = list(Fsorted) + comp
    inv = sum(1 for i in range(n) for j in range(i + 1, n)
              if seq[i] > seq[j])
    return -1.0 if inv % 2 else 1.0


def apply_block_signs(M, cells, n, p):
    """Multiply each free-set block by sgn(F) so that
    int W_i ^ star W_j is consistent; returns signed M."""
    dim = len(cells[p])
    idx = {c: i for i, c in enumerate(cells[p])}
    seen = {}
    for c in cells[p]:
        _, efree = parse_tcell(c)
        F = frozenset(efree)
        if F not in seen:
            seen[F] = shuffle_sign_F(sorted(F), n)
    Ms = M.copy()
    for c in cells[p]:
        _, efree = parse_tcell(c)
        F = frozenset(efree)
        s = seen[F]
        i = idx[c]
        Ms[i, :] *= s
        Ms[:, i] *= s
    return Ms


def delta_matrix(cells, n, p, M_p, M_prev):
    """Discrete codifferential delta_p = M_{p-1}^{-1} D_{p-1}^T M_p
    as a dense matrix C^p -> C^{p-1}."""
    from scripts.arnold_poincare_pairing_t6 import coboundary_matrix_t
    D = coboundary_matrix_t(cells, p - 1)      # C^{p-1} -> C^p
    # <delta a, b>_{p-1} = <a, d b>_p
    # => delta_p = M_{p-1}^{-1} D_{p-1}^T M_p
    return np.linalg.solve(M_prev, D.T @ M_p)


def harmonic_basis_mass(cells, n, p, M_p, M_prev):
    """Orthonormal (counting) basis of ker d_p cap ker delta_p."""
    from scripts.arnold_poincare_pairing_t6 import coboundary_matrix_t
    Dp = coboundary_matrix_t(cells, p)
    Dl = delta_matrix(cells, n, p, M_p, M_prev)
    A = np.vstack([Dp, Dl])
    _, sv, Vt = np.linalg.svd(A)
    tol = sv.max() * max(A.shape) * np.finfo(float).eps * 10
    r = int((sv > tol).sum())
    return Vt[r:].T


def main():
    n, p = 6, 3
    t0 = time.time()
    cells = torus_cells(n)
    eps = orientation_signs(cells)
    print(f"cells built {time.time()-t0:.0f}s")
    t = time.time()
    M3, _ = mass_matrix_cochain(cells, n, 3)
    M2, _ = mass_matrix_cochain(cells, n, 2)
    print(f"mass matrices {time.time()-t:.0f}s", flush=True)
    t = time.time()
    B = harmonic_basis_mass(cells, n, p, M3, M2)
    print(f"M-harmonic basis {B.shape} {time.time()-t:.0f}s", flush=True)
    t = time.time()
    P = pairing_matrix(cells, eps, n, p, B, B)
    print(f"pairing {time.time()-t:.0f}s rank "
          f"{np.linalg.matrix_rank(P, tol=1e-8)}", flush=True)
    Mh = B.T @ M3 @ B
    print("Mh sym err:", np.abs(Mh - Mh.T).max(),
          " eig min:", np.linalg.eigvalsh(Mh)[0])
    S = np.linalg.solve(Mh, P.T)
    S2 = S @ S
    print("S^2 + I max:", np.abs(S2 + np.eye(20)).max())
    print("S^2 - I max:", np.abs(S2 - np.eye(20)).max())
    Iso = S.T @ Mh @ S
    print("isometry err:", np.abs(Iso - Mh).max())
    w = np.linalg.eigvals(S)
    print("eig S sample:", np.round(w[:6], 4))


if __name__ == "__main__":
    main()

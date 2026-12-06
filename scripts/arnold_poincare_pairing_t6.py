#!/usr/bin/env python3
"""A8 - Explicit Poincecare pairing on T^6.

P_p(alpha,beta) = (alpha cup_c beta)[T^6]  on harmonic representatives.

Harmonic p-forms = ker [D_p ; D_{p-1}^T]  (coclosed + closed),
orthonormal basis via SVD.  The pairing matrix on that basis must
have rank b_p = binom(6,p) for Poincare duality.

Speed: for each top cell tau and each (Fp,v) the pair (yp,ypc) of
cell indices is precomputed once per degree p; the pairing is then a
single vectorized weighted sum.
"""
from __future__ import annotations

import itertools
import math
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from scripts.arnold_hodge_torus import (
    coboundary_t, cup_on_top, orientation_signs, parse_tcell,
    torus_cells,
)


def coboundary_matrix_t(cells, p):
    tgt, src = cells[p + 1], cells[p]
    tidx = {c: i for i, c in enumerate(tgt)}
    D = np.zeros((len(tgt), len(src)))
    for j, c in enumerate(src):
        for t, v in coboundary_t({c: 1.0}, cells, p).items():
            D[tidx[t], j] = v
    return D


def harmonic_basis(cells, n, p):
    """Orthonormal basis of harmonic p-forms: ker[D_p; D_{p-1}^T]."""
    Dp = coboundary_matrix_t(cells, p) if p < n else None
    Dm = coboundary_matrix_t(cells, p - 1) if p > 0 else None
    blocks = []
    if Dp is not None:
        blocks.append(Dp)
    if Dm is not None:
        blocks.append(Dm.T)
    A = np.vstack(blocks)
    _, sv, Vt = np.linalg.svd(A)
    tol = sv.max() * max(A.shape) * np.finfo(float).eps * 10
    r = int((sv > tol).sum())
    B = Vt[r:].T                      # columns = harmonic basis
    return B                           # shape (dim C^p, b_p)


def pairing_data(cells, eps, n, p):
    """Precompute (yp_idx, ypc_idx, weight) triples for cup on [M]."""
    q = n - p
    pidx = {c: i for i, c in enumerate(cells[p])}
    qidx = {c: i for i, c in enumerate(cells[q])}
    yp_l, ypc_l, w_l = [], [], []
    for tau in cells[n]:
        _, efree = parse_tcell(tau)
        G = sorted(efree)
        pos = {g: i for i, g in enumerate(G)}
        et = eps[tau] / (2.0 ** n)
        for Fp in itertools.combinations(G, p):
            Fp = frozenset(Fp)
            comp = [g for g in G if g not in Fp]
            # rebuild shuffle sign via positions in G
            seq = sorted(Fp) + comp
            inv = sum(1 for i in range(len(seq)) for j in range(i + 1, len(seq))
                      if seq[i] > seq[j])
            sgn = -1.0 if inv % 2 else 1.0
            for v in itertools.product((0, 1), repeat=n):
                vf_p = {a: (v[pos[a]] if efree[a] == 0 else 1 - v[pos[a]])
                        for a in comp}
                ef_p = {a: efree[a] for a in Fp}
                cid_p = (tuple(sorted(vf_p.items())),
                         tuple(sorted(ef_p.items())))
                vf_c = {a: (v[pos[a]] if efree[a] == 0 else 1 - v[pos[a]])
                        for a in Fp}
                ef_c = {a: efree[a] for a in comp}
                cid_c = (tuple(sorted(vf_c.items())),
                         tuple(sorted(ef_c.items())))
                yp_l.append(pidx[cid_p])
                ypc_l.append(qidx[cid_c])
                w_l.append(et * sgn)
    return (np.array(yp_l), np.array(ypc_l), np.array(w_l))


def pairing_matrix(cells, eps, n, p, Bp, Bq):
    """P[i,j] = (h_i cup h_j)[M] for harmonic bases Bp (C^p), Bq (C^q)."""
    yp, ypc, w = pairing_data(cells, eps, n, p)
    # alpha coefficients on p-cells: Bp columns; beta on q-cells: Bq
    Av = Bp[yp, :]          # (Nterms, b_p)
    Bv = Bq[ypc, :]         # (Nterms, b_q)
    # P[i,j] = sum_terms w * Av[t,i] * Bv[t,j]
    WAv = Av * w[:, None]
    P = WAv.T @ Bv
    return P


def main():
    n = 6
    t0 = time.time()
    cells = torus_cells(n)
    eps = orientation_signs(cells)
    print(f"T^{n} built ({time.time()-t0:.1f}s)")
    for p in range(n + 1):
        q = n - p
        Bp = harmonic_basis(cells, n, p)
        bp = Bp.shape[1]
        print(f"p={p}: dim H^{p} = {bp} (expect {math.comb(n,p)})")
        if p == 0 or p == n:
            continue
        if p > q:
            continue  # symmetric, computed at lower degree
        Bq = harmonic_basis(cells, n, q)
        t1 = time.time()
        P = pairing_matrix(cells, eps, n, p, Bp, Bq)
        r = np.linalg.matrix_rank(P, tol=1e-8)
        print(f"   pairing {p}x{q}: shape {P.shape}, rank {r} "
              f"({time.time()-t1:.1f}s)  NONDEGENERATE={r == bp}")
        # star^2 on H^p: star_p matrix = P.T (H^p->H^q),
        # star_q matrix = (-1)^{pq} P ; composition gives
        # star^2|H^p = (-1)^{pq} P P^T, expected (-1)^{p(n-p)} I
        S2 = ((-1) ** (p * q)) * (P @ P.T)
        expect = (-1) ** (p * (n - p))
        err = float(np.abs(S2 - expect * np.eye(P.shape[0])).max())
        print(f"   star^2|H^{p}: err vs ({expect:+d})I = {err:.2e}")


if __name__ == "__main__":
    main()

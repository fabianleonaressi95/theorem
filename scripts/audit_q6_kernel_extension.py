#!/usr/bin/env python3
"""Kernel diagnosis + free-part extension for the d1 intertwiner.

A = d1^U, B = d1^{sigma U} S1.  S2 exists iff ker A <= ker B.
S1 is only fixed on im(d0^U):  S1' = S1 + K,  K d0^U = 0.

K rows must lie in (im d0)^perp  =>  K = Z C with C an
orthonormal basis of (im d0)^perp  (Z: 192 x m unknowns).

Extension condition:
    d1p (S1 + Z C) N = 0
    <=>  (W^T (x) d1p) vec(Z) = -vec(d1p S1 N),  W = C N
Solved by lsqr on the LinearOperator (no dense kron).

Reports: dims, defect rank, intersection dim, solve residual,
and whether a consistent K exists.
"""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.sparse.linalg import LinearOperator, lsqr

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.audit_q6_hodge_dirac import Setup
from scripts.audit_q6_hodge_dirac import build_index as bi, J_matrices
from scripts.audit_q6_dirac_index import rand_config, covariant_d0, covariant_d1
from scripts.audit_q6_gauge_transport_j1 import sigma_pullback
from scripts.audit_q6_feec_intertwiner_d1 import solve_phi1


def null_basis(M, tol=1e-9):
    U, s, Vh = np.linalg.svd(M)
    r = int(np.sum(s > tol * s[0])) if s.size else 0
    return Vh[r:].conj().T, r


def main():
    S = Setup()
    fk, fi, ce, ci = bi(S)
    Js = J_matrices(S, fk, fi, ce, ci)
    rng = np.random.default_rng(5)
    ph = rand_config(rng, S) * S.edge_mask()
    ph_p = sigma_pullback(S, ph, -1.0)
    phi1 = solve_phi1(S, Js, ph, ph_p)
    S1 = np.diag(phi1) @ Js[1]
    d0 = covariant_d0(S, ph)
    d1 = covariant_d1(S, ph)
    d1p = covariant_d1(S, ph_p)

    out = {}
    # A: kernel of d1 (192-dim domain, 240-dim codomain)
    NU, r1 = null_basis(d1)
    out["dim_ker_d1"] = int(NU.shape[1])
    out["rank_d1"] = r1
    # kernel of d0 (64-dim) for reference
    _, r0 = null_basis(d0)
    out["rank_d0"] = r0
    out["dim_im_d0_perp"] = int(S.ne - r0)

    # B: defect
    M = d1p @ S1 @ NU          # 240 x k
    _, rd = null_basis(M.T)    # rank of M via svd of M
    sv = np.linalg.svd(M, compute_uv=False)
    rd = int(np.sum(sv > 1e-9 * sv[0])) if sv.size else 0
    out["defect_rank"] = rd
    out["defect_dim"] = int(M.shape[1] - rd)

    # intersection im(d0) cap ker(d1): solve d1 x =0 with x in im d0
    # param x = d0 y ; need d1 d0 y = 0 -> ker(d1 d0) modulo ker d0
    d1d0 = d1 @ d0
    KY, _ = null_basis(d1d0)
    K0, _ = null_basis(d0)
    # dim intersection = dim ker(d1d0) - dim ker(d0)
    out["dim_ker_d1d0"] = int(KY.shape[1])
    out["dim_ker_d0"] = int(K0.shape[1])
    out["dim_im_d0_cap_ker_d1"] = int(KY.shape[1] - K0.shape[1])

    # C/D: build C = basis of (im d0)^perp = ker(d0^T)
    C, _ = null_basis(d0.conj().T)   # 192 x m
    m = C.shape[1]
    W = C.conj().T @ NU              # m x k : K N = Z (C^H? )
    # K = Z @ C^H?  rows of K in (im d0)^perp: K = Z C^H with
    # C^H rows spanning perp.  Then K N = Z (C^H N) = Z Wm
    Wm = C.conj().T @ NU             # m x k
    R = -(d1p @ S1 @ NU)             # 240 x k

    nz = S.ne * m
    eq = S.nf * NU.shape[1]

    def mv(v):
        Z = v.reshape(S.ne, m)
        return (d1p @ Z @ Wm).ravel()

    def rmv(g):
        G = g.reshape(S.nf, NU.shape[1])
        return (d1p.conj().T @ G @ Wm.conj().T).ravel()

    out["K_unknowns"] = int(nz)
    out["K_equations"] = int(eq)
    if nz and eq:
        op = LinearOperator((eq, nz), matvec=mv, rmatvec=rmv)
        sol = lsqr(op, R.ravel(), atol=1e-10, btol=1e-10,
                   iter_lim=2000)
        out["lsqr_residual"] = float(np.linalg.norm(
            mv(sol[0]) - R.ravel()) / (np.linalg.norm(R.ravel()) + 1e-30))
        out["lsqr_iters"] = int(sol[2])
    Path("audits/Q6_KERNEL_EXTENSION.json").write_text(
        json.dumps(out, indent=2) + "\n")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()

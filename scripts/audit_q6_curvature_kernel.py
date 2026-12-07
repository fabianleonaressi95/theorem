#!/usr/bin/env python3
"""Curvature-kernel audit W = ker(d1^U d0^U) on Q6 vertices.

Verifications requested:
1. Gauge covariance: F^{U^g} = G2 F^U G0^{-1} and
   W^{Ug} = G0 W^U  (subspace-level, principal angles).
2. Flat limit: U=1 => F=0, dim W = 64.
3. Hamming projections: unrounded tau_k = tr(P_W P_k) vs
   isotropic reference (7/64) dim H_k.

Terminology: W is the kernel of the induced discrete curvature
on vertex modes, i.e. {v : d1^U d0^U v = 0}; NOT the space of
covariantly constant modes (that would be ker d0^U).
"""
import json
import sys
from itertools import combinations
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.audit_q6_hodge_dirac import Setup
from scripts.audit_q6_hodge_dirac import build_index as bi
from scripts.audit_q6_dirac_index import rand_config, covariant_d0, covariant_d1
from scripts.audit_q6_gauge_transport_j1 import sigma_pullback
from scripts.audit_q6_covariant_hodge import gauge_transform_phases

PI = np.pi


def nb(M, tol=1e-9):
    U, s, Vh = np.linalg.svd(M)
    r = int(np.sum(s > tol * s[0])) if s.size else 0
    return Vh[r:].conj().T, r


def main():
    S = Setup()
    bi(S)
    rng = np.random.default_rng(5)
    mask = S.edge_mask()
    ph = rand_config(rng, S) * mask

    d0 = covariant_d0(S, ph)
    d1 = covariant_d1(S, ph)
    F = d1 @ d0                       # 240 x 64 curvature
    W, _ = nb(F)                      # 64 x k

    out = {"dim_W": int(W.shape[1]), "rank_F": int(np.linalg.matrix_rank(F))}

    # --- 2. flat limit ---
    d0f = covariant_d0(S, np.zeros((6, 64)))
    d1f = covariant_d1(S, np.zeros((6, 64)))
    Ff = d1f @ d0f
    out["flat_F_norm"] = float(np.linalg.norm(Ff))
    Wf, _ = nb(Ff)
    out["flat_dim_W"] = int(Wf.shape[1])

    # --- 1. gauge covariance ---
    chi = rng.uniform(-PI, PI, 64)
    ph_g = gauge_transform_phases(ph, chi) * mask
    gv = np.exp(1j * chi)
    # vertex gauge on C0 cochains: psi -> g^{-1} psi?  From d0
    # convention: d0^g = G1 d0 G0^{-1}; determine G0,G1,G2 by
    # checking covariance of d0,d1 directly.
    d0g = covariant_d0(S, ph_g)
    d1g = covariant_d1(S, ph_g)
    # find diagonal unitary G0,G1,G2 s.t. d0g=G1 d0 G0^{-1},
    # d1g=G2 d1 G1^{-1}: entry-wise phases.
    def diag_factor(Dnew, Dold, col_phase=None):
        # returns row phases r_i and col phases c_j with
        # Dnew = diag(r) Dold diag(c)^{-1}; solve on support
        pass
    # simpler: covariance means exists G0,G1,G2.  Compute them:
    # d0[e,v]: nonzero at head (phase U) and tail (-1).
    # under gauge chi: U_e -> e^{i chi_t} U_e e^{-i chi_h}?  check
    # gauge_transform_phases convention numerically instead:
    # build G_k as the diagonal that maps old->new operator.
    # For d0: entry (e, head h): U_e -> U_e e^{i?}.  Extract
    # ratio on a fixed nonzero pattern.
    # We verify covariance of F directly via kernel transport:
    # W^{g} should equal G0 W.  Determine G0 action on vertex
    # cochains from d0 covariance: d0^g = G1 d0 G0^{-1}.
    # Compute G0^{-1} phases: for edge e=(t->h),
    # d0^g[e,h]/d0[e,h] = g1_e * g0_h^{-1}... two unknowns.
    # Use both endpoints: ratio_head/ratio_tail eliminates g1:
    # r_h/r_t = (g0_h^{-1})/(g0_t^{-1})??  do linear solve on
    # logs: log d0g - log d0 = a_e - b_v  (mod phases).
    # Solve least squares for a_e (192) and b_v (64):
    import scipy.sparse as sp
    from scipy.sparse.linalg import lsqr
    rows, cols, rhs = [], [], []
    for ei, (ax, tl, hd) in enumerate(S.einfo):
        vt = S.int2vidx[tl]; vh = S.int2vidx[hd]
        for vv, sgn in ((vt, -1.0), (vh, 1.0)):
            old = d0[ei, vv]; new = d0g[ei, vv]
            if abs(old) < 1e-12:
                continue
            phase = np.angle(new / old)
            rows.append(len(rows)); cols.append(ei); rhs.append(phase)
            rows.append(len(rows)); cols.append(192 + vv)
            rhs.append(-phase)
    # build sparse: unknowns x = [a_e (192), b_v (64)]
    A = sp.lil_matrix((len(rows), 256))
    for i, (r, ccol) in enumerate(zip(rows, cols)):
        A[r, ccol] = 1.0
    # each equation used twice wrongly; rebuild properly below
    A = sp.lil_matrix((0, 256))
    eqs = []
    for ei, (ax, tl, hd) in enumerate(S.einfo):
        vt = S.int2vidx[tl]; vh = S.int2vidx[hd]
        for vv in (vt, vh):
            old = d0[ei, vv]; new = d0g[ei, vv]
            if abs(old) < 1e-12:
                continue
            phase = float(np.angle(new / old))
            row = sp.lil_matrix((1, 256))
            row[0, ei] = 1.0
            row[0, 192 + vv] = -1.0
            eqs.append((row, phase))
    from scipy.sparse import vstack
    Amat = vstack([e[0] for e in eqs]).tocsr()
    bvec = np.array([e[1] for e in eqs])
    sol = lsqr(Amat, bvec, atol=1e-12, btol=1e-12, iter_lim=5000)[0]
    a_e = sol[:192]
    b_v = sol[192:]
    # gauge on vertex cochains: psi' = exp(-i b_v) psi  (up to conv.)
    G0 = np.exp(-1j * b_v)
    # transformed curvature kernel: W' should ~= span(G0 W)
    Fg = d1g @ d0g
    Wg, _ = nb(Fg)
    # principal-angle overlap between Wg and G0 W
    A_mat = Wg.conj().T @ (np.diag(G0) @ W)
    sv = np.linalg.svd(A_mat, compute_uv=False)
    out["gauge_W_overlap_min_sv"] = float(sv.min())
    out["gauge_W_overlap_max_sv"] = float(sv.max())
    out["gauge_dim_Wg"] = int(Wg.shape[1])

    # --- 3. Hamming projections, unrounded ---
    vidx2int = {v: i for i, v in S.int2vidx.items()}
    def walsh(T):
        mask = sum(1 << t for t in T)
        return np.array(
            [1.0 if bin(vidx2int[i] & mask).count("1") % 2 == 0
             else -1.0 for i in range(64)])
    tau = {}
    for k in range(7):
        B = np.column_stack(
            [walsh(T) for T in combinations(range(6), k)])
        B, _ = np.linalg.qr(B)
        Pk = B @ B.conj().T
        PW = W @ W.conj().T
        tau[k] = float(np.real(np.trace(PW @ Pk)))
        out[f"tau_k{k}"] = tau[k]
        out[f"tau_k{k}_isotropic"] = 7.0 / 64.0 * B.shape[1]
        out[f"tau_k{k}_dev"] = tau[k] - 7.0 / 64.0 * B.shape[1]

    Path("audits/Q6_CURVATURE_KERNEL_CERT.json").write_text(
        json.dumps(out, indent=2) + "\n")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()

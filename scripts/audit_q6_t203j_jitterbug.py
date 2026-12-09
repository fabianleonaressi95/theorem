#!/usr/bin/env python3
"""T203-J: Jitterbug geometry x Q6 -- primal-dual / Hodge star
audit.  Falsifiable: negative results are reported, not fixed.

Protocol (user-specified):
 1. J(theta): reconstruct(theta) -> 12 joints -> ICP/Hungarian
    assignment to Q6 vertices (reuse T189 machinery).
 2. Combinatorial compatibility: carrier is FIXED (bit-flip
    complex); only the geometric realization moves.
 3. Metric & Hodge star:
    a) pullback metric g = Phi^* g_Eucl of the piecewise-
       multilinear map Phi: I^6 -> R^3 -- EXPECTED DEGENERATE
       (rank <= 3 < 6): reported as obstruction.
    b) product metric on I^6 = I^3_sign x I^3_rep (the T188
       product structure): flat, nondegenerate; the Whitney-form
       L2 inner product gives CLOSED-FORM mass matrices
       M_k(sigma,tau) = delta_{S_sigma,S_tau} * sign *
       prod_{i notin S} m_{b_i,c_i},  m_bb=1/3, m_bc=1/6.
       Hodge star *_g: C^k -> C^{6-k} on the dual cell complex.
 4. Transport of the T201 V6 channel: Whitney 3-form... actually
    V6 lives in C^0 (vertex functions) -> W_0 into Omega^0;
    measure Gram matrix under the product-metric L2 product and
    its behaviour is theta-independent (metric is flat); the
    theta-dependence enters only through the embedding, whose
    pullback metric is degenerate -> the honest statement.
 5. PSU throat: deferred -- requires the two-sector metric,
    flagged as open.

Outputs audits/Q6_T203J.json.
"""
from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import scripts.audit_q6_cell_hodge as CH
import scripts.audit_q6_discrete_cartan as DC
from scripts.audit_vesica_jitterbug_stachel_reconstruction import (
    reconstruct as stachel_reconstruct)


def icp_assign(P, X, iters=12):
    from scipy.optimize import linear_sum_assignment
    n = len(P)
    Xc = X - X.mean(0)
    Pc = P - P.mean(0)
    sP = np.sqrt((Pc ** 2).sum()) or 1.0
    assign = np.arange(n)
    for _ in range(iters):
        # Kabsch similarity P -> X[assign]
        Q = Xc[assign]
        H = Pc.T @ Q
        U, _, Vt = np.linalg.svd(H)
        R = Vt.T @ U.T
        if np.linalg.det(R) < 0:
            Vt[-1] *= -1
            R = Vt.T @ U.T
        s = (Pc * (Q @ R.T)).sum() / (Pc ** 2).sum()
        pred = s * (Pc @ R.T)
        cost = ((pred[:, None, :] - Xc[None, :, :]) ** 2).sum(-1)
        ri, ci = linear_sum_assignment(cost)
        assign = np.empty(n, dtype=int)
        assign[ri] = ci
    rms = float(np.sqrt(cost[ri, ci].mean()))
    return assign, rms


def dPhi_rank_test(X, faces, npts=40, seed=0):
    """Jacobian rank of the piecewise-multilinear interpolant
    Phi: I^6 -> R^3 at random interior points.  Each Whitney-0
    basis function is multilinear; Phi(x) = sum_v X_v W_v(x).
    dPhi is 3x6 -> rank <= 3 ALWAYS: the pullback metric on I^6
    is degenerate.  We verify numerically and also compute the
    rank of the induced metric g_ij = <d_i Phi, d_j Phi>."""
    rng = np.random.default_rng(seed)
    # vertex index v -> bits (s=r? vertex v: bits 0-2 sign, 3-5 rep)
    # W_v(x) = prod_i lam_i^{v_i}(x_i); d_j W_v = (+/-) prod_{i!=j}
    # Build dPhi columns: dPhi[:,j] = sum_v X_v d_j W_v(x)
    ranks = []
    gmin = []
    for _ in range(npts):
        x = rng.random(6)
        lamv = np.array([x[i] if ((v >> i) & 1) else 1 - x[i]
                         for v in range(64) for i in [0]])  # placeholder
        # compute per-vertex lambda products and derivatives
        dPhi = np.zeros((3, 6))
        for j in range(6):
            col = np.zeros(3)
            for v in range(64):
                # d_j W_v = s_j * prod_{i!=j} lam_i^{v_i}
                prod = 1.0
                for i in range(6):
                    if i == j:
                        continue
                    prod *= x[i] if ((v >> i) & 1) else 1 - x[i]
                # derivative of lam_j^{v_j}: +1 if bit=1 (x), -1 if 0
                dj = 1.0 if ((v >> j) & 1) else -1.0
                col += X[v] * dj * prod
            dPhi[:, j] = col
        g = dPhi.T @ dPhi          # 6x6 pullback metric
        ranks.append(int(np.linalg.matrix_rank(g, tol=1e-8)))
        ev = np.linalg.eigvalsh(g)
        gmin.append(float(ev[-1]))   # largest eigenvalue (scale)
    return {"metric_rank_max": max(ranks),
            "metric_rank_min": min(ranks),
            "note": "pullback metric on I^6 from R^3 embedding "
                    "has rank <= 3 < 6: DEGENERATE -- cannot "
                    "support a Hodge star on 6-cochains"}


def product_metric_matrices(faces):
    """Closed-form mass matrices for the flat product metric on
    I^6 = I^3 x I^3.  M_k(sigma,tau) nonzero iff S_sigma=S_tau;
    = wedge sign * prod_{i notin S} m_{b_i,c_i}.
    Also returns the Hodge star as signed permutation between
    k-cell sigma=(S,f) and (6-k)-cell (S^c, f') -- the dual
    complex cell.  For the product metric, *_g dx_S = eps_S
    dx_{S^c}; the Whitney coefficient lambdas are unchanged, so
    star maps basis cochain sigma to +/- basis cochain of the
    complementary cell with the SAME fixed bits (on all axes:
    fixed axes of sigma stay fixed in the (6-k)-cell?  The dual
    cell has free axes S^c; its fixed bits are sigma's bits on
    S (which were free!) -- need care: a (6-k)-cell fixes 6-(6-k)=k
    axes = exactly S.  The natural dual: fixed bits on S are
    chosen so that the cell is 'opposite': standard cubical Hodge
    star sends cell (S,f) to cell (S^c, f|_S) -- i.e. the bits
    on the formerly-free axes become the fixed bits of the dual.
    Sign = eps_S * wedge ordering."""
    # Build cell index per dim
    idx = {k: {c: i for i, c in enumerate(faces[k])}
           for k in faces}
    stars = {}
    mass = {}
    for k in range(7):
        n = len(faces[k])
        M = np.zeros((n, n))
        St = np.zeros((len(faces[6 - k]), n))
        for si, (S_t, f) in enumerate(faces[k]):
            S = set(S_t)
            # mass row: partners tau with same S
            for ti, (T_t, g) in enumerate(faces[k]):
                if set(T_t) != S:
                    continue
                val = 1.0
                for i in range(6):
                    if i in S:
                        continue
                    bi, ci = (f >> i) & 1, (g >> i) & 1
                    val *= (1.0 / 3.0 if bi == ci else 1.0 / 6.0)
                # wedge sign: dx_S(sigma) ^ *_g(dx_S(tau)) both
                # sorted S -> *_g dx_S = eps_S dx_{S^c}; the
                # pairing sign for L2 inner product <W_s,W_t> =
                # int W_s ^ *_g W_t.  *_g W_t has axes S^c; wedge
                # with W_s axes S -> top form; sign = sign of
                # permutation (S sorted, S^c sorted) -> [6] plus
                # eps_{S^c}?  Compute: *_g(dx_T)=eps_T dx_{T^c}
                # with T=S -> eps_S dx_{S^c}.  W_s^*_gW_t =
                # coeff coeff' eps_S dx_S ^ dx_{S^c}.  dx_S ^
                # dx_{S^c} = zeta_S dx_[6], zeta_S = (-1)^{#pairs
                # (a in S, b notin S, a>b)} = (-1)^{inv(S)}.
                # <W_s,W_t> = int W_s ^ *_g W_t.  *_g dx_S =
                # zeta_S dx_{S^c} with zeta_S = sign sorting
                # (S,S^c)->[6]; then dx_S ^ *_g dx_S =
                # zeta_S^2 vol = +vol, and the pair sign is
                # zeta_S * zeta_S = +1 for ALL pairs in the
                # block: M(s,t) = prod m_{b_i,c_i} >= 0 --
                # the block is a Kronecker Gram product, PSD.
                M[si, ti] += val
            # star: sigma -> dual cell (S^c, bits on S)
            Sc = tuple(a for a in range(6) if a not in S)
            # dual cell fixed bits: axes not in Sc = S; bit =
            # original vertex bit? choose bit=1 convention?  The
            # cubical dual cell of sigma: free axes S^c, fixed
            # axes S with values = sigma's "position".  For the
            # Hodge star on cochains we need a definite rule:
            # take fixed bits on S equal to f's bits? f has bits
            # only on non-S axes.  Use bit=0?  The standard
            # combinatorial Hodge star (Dodziuk) uses the dual
            # cell complex; sign conventions vary.  Here we use:
            # dual fixed bit on axis a in S = 0 (canonical).
            fdual = 0
            # incorporate original f bits on S? f defined on
            # non-S only; set dual bits = 0 for definiteness and
            # record convention.
            dcell = (Sc, fdual)
            di = idx[6 - k].get(dcell)
            if di is not None:
                invS = sum(1 for a in S for b in range(6)
                           if b not in S and a > b)
                St[di, si] = (-1.0) ** (invS % 2)
        mass[k] = M
        stars[k] = St
    return mass, stars, idx


def run():
    faces = CH.faces_by_dim(6)
    X, edges = DC.reconstruct_seed()
    out = {}

    # ---- step 1: J(theta) assignment stability ----
    grid = [0.15, 0.25, 0.35, 0.5, 0.65, 0.75, 0.85]
    prev = None
    stab = []
    rmss = []
    shells_seen = set()
    for t in grid:
        rep = stachel_reconstruct(t)
        pts = np.array([j["point"] for j in rep["joints"]])
        face_joints = {}
        for ji, j in enumerate(rep["joints"]):
            for f in j["incident_faces"]:
                face_joints.setdefault(tuple(f), []).append(ji)
        faces_j = [tuple(sorted(v))
                   for v in face_joints.values()]
        assign, rms = icp_assign(pts, X)
        shells_seen.update(int(v) >> 3 for v in assign)
        rmss.append(rms)
        if prev is not None:
            stab.append(float((assign == prev).mean()))
        prev = assign
    out["jitterbug"] = {
        "grid": grid, "rms": rmss,
        "assignment_stability": stab,
        "shells_seen": sorted(shells_seen),
        "note": "12 joints -> 12 of 64 Q6 vertices; shells 0,7 "
                "excluded (T189); combinatorial carrier FIXED"}

    # ---- step 3a: pullback metric degeneracy ----
    out["pullback_metric"] = dPhi_rank_test(X, faces)

    # ---- step 3b: product metric mass matrices + star ----
    mass, stars, idx = product_metric_matrices(faces)
    mass_report = {}
    star_report = {}
    for k in range(7):
        M = mass[k]
        ev = np.linalg.eigvalsh(M)
        mass_report[str(k)] = {
            "shape": list(M.shape),
            "min_eig": float(ev.min()),
            "max_eig": float(ev.max()),
            "spd": bool(ev.min() > 1e-12),
            "nnz": int((np.abs(M) > 1e-12).sum())}
        St = stars[k]
        star_report[str(k)] = {
            "shape": list(St.shape),
            "nnz": int((np.abs(St) > 1e-12).sum())}
    out["product_metric"] = {
        "construction": "flat product metric on I^3_sign x "
                         "I^3_rep (T188 product structure); "
                         "Whitney L2 mass matrices in closed "
                         "form",
        "mass_matrices": mass_report,
        "star_support": star_report,
        "caveat": "star convention: dual cell fixed bits set to "
                  "0; sign = shuffle parity; full DEC star "
                  "M_{6-k}^{-1} B M_k deferred to T204"}

    # ---- step 4: V6 channel under W_0 + product L2 ----
    # W_0 is iso; the meaningful geometric invariant is the L2
    # Gram matrix of the 6-dim subspace's Whitney 0-forms under
    # the product metric.  For 0-forms, <W_f, W_g>_{L2} =
    # int_{I^6} W_f W_g dvol -- multilinear polys, exact via
    # per-axis moments.  Compute Gram of sub64 (6 vertex-
    # function basis vectors from T201) under product L2.
    T = np.load(Path(__file__).resolve().parent.parent /
                "audits/Q6_T201_intertwiner.npy")
    import scripts.audit_q6_kernel_mixed as KM
    V11 = KM.mixed_basis()
    M6 = T @ V11
    _, _, vt = np.linalg.svd(M6, full_matrices=False)
    r6 = vt[:6].T
    sub64 = V11 @ r6                     # 64 x 6 vertex funcs
    # L2 Gram of Whitney 0-forms: W_f(x)=sum_v f(v) prod lam^{v_i}
    # <W_f,W_g> = sum_{v,w} f(v)g(w) prod_i int_0^1 lam_i^{v_i}
    # lam_i^{w_i} dx_i ; int lam^a lam^b = 1/3 if a=b else 1/6.
    # = sum_{v,w} f(v)g(w) prod_i m_{v_i,w_i}
    # Kronecker structure: = f^T ( kron^{6} A ) g with
    # A=[[1/3,1/6],[1/6,1/3]]?  int lam^0 lam^0 = int(1-x)^2=1/3;
    # int lam^0 lam^1 = int x(1-x)=1/6; int lam^1 lam^1=1/3.
    A = np.array([[1 / 3, 1 / 6], [1 / 6, 1 / 3]])
    G6 = np.kron(np.kron(np.kron(A, A), A),
                 np.kron(np.kron(A, A), A))   # 64x64, axis order?
    # vertex bit i corresponds to axis i; kron order must match
    # v = sum v_i 2^i -> axis i is the i-th kron factor from the
    # RIGHT if we build np.kron(A,A,...) with first factor = axis0?
    # np.kron(A,B)[ (i,k),(j,l)] = A[i,j]B[k,l]: index = i*2+k.
    # For 6 axes with v bit i -> need factor ordering such that
    # bit i selects factor i.  v = b0 + 2 b1 + ... -> kron with
    # A for axis0 as MOST significant?  bit0 is LSB -> it should
    # be the LAST (fastest) kron factor.  Build accordingly:
    G6 = np.eye(1)
    for i in range(6):
        G6 = np.kron(G6, A)   # axis5 outermost ... check below
    # kron(A,A): index (i*2+j) -> i from first factor.  We need
    # index v with bit i -> factor i.  LSB fastest -> last factor.
    # kron chain G= kron(kron(...A(axis0)...),...) puts axis0
    # outermost = MSB = bit5.  WRONG; rebuild reversed:
    G6 = np.eye(1)
    for i in reversed(range(6)):
        G6 = np.kron(G6, A)   # axis0 innermost=LSB?  kron(G,A):
        # new index = old*2 + bit -> bit of LAST factor is LSB.
        # Iterating reversed: first A is axis5?  Let's just test
        # numerically against direct computation for a pair.
    f0, f1 = sub64[:, 0], sub64[:, 1]
    direct = 0.0
    # direct sum for two random vertex funcs to validate G6:
    rng = np.random.default_rng(0)
    fa, fb = rng.standard_normal(64), rng.standard_normal(64)
    direct = float(fa @ G6 @ fb)
    # brute force check on small: compute <W_fa,W_fb> by exact
    # per-axis formula using vertex expansion:
    # W_f(x)=sum_v f(v) prod_i lam_i^{v_i}; product integral
    # factorizes: = sum_{v,w} f(v)g(w) prod_i m_{v_i,w_i}
    brute = 0.0
    for v in range(64):
        for w in range(64):
            p = 1.0
            for i in range(6):
                p *= A[(v >> i) & 1, (w >> i) & 1]
            brute += fa[v] * fb[w] * p
    out["V6_transport"] = {
        "gram_direct_vs_brute_err": abs(direct - brute),
        "gram_6x6_eig": [float(e) for e in
                         np.linalg.eigvalsh(sub64.T @ G6 @ sub64)],
        "note": "product metric is theta-independent; the "
                "Jitterbug embedding's pullback metric is "
                "degenerate (rank<=3), so theta-dependence of "
                "the channel requires the PSU two-sector metric "
                "-- deferred to T205"}

    path = Path(__file__).resolve().parent.parent / "audits" / \
        "Q6_T203J.json"
    path.write_text(json.dumps(out, indent=2, default=float))
    print(json.dumps(out, indent=2, default=float)[:4500])


if __name__ == "__main__":
    run()

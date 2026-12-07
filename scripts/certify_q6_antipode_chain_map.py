"""Exact certificate: the central-inversion involution as a chain map
of the oriented Q6 2-skeleton cochain complex.

J_k induced by v -> 1-v on vertices:
  J0 : C0 -> C0   unsigned vertex permutation (64)
  J1 : C1 -> C1   -P_e  (edge permutation with uniform sign -1)
  J2 : C2 -> C2   signed face permutation (240), signs fixed by the
       intertwining requirement (canonical up to global sign)

Verified in EXACT integer/rational arithmetic (all entries 0,+-1 or
small rationals from the mass matrices):
  chain maps   J1 d0 = d0 J0,   J2 d1 = d1 J1
  involutions  J_k^2 = I
  mass isom.   J_k^T M_k J_k = M_k   (k=0,1,2)
  Hodge        [J1,A1]=0 and J1^T A1 J1 = A1  (A1 over Q)
Artifacts: audits/Q6_ANTIPODE_CHAIN_MAP_CERT.json
"""
from __future__ import annotations

import json
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.audit_q6_singular_feec_refinement import (
    build_q6_two_skeleton_refinement)
from scripts.audit_q6_feec_mass_isometry import assemble_l2_masses
from scripts.certify_q6_signed_rep_exact import exact_A1, _frac


def perm_matrix(perm, n):
    P = np.zeros((n, n), dtype=np.int64)
    P[np.asarray(perm), np.arange(n)] = 1
    return P


def signed_perm_mat(perm, signs):
    n = len(perm)
    P = np.zeros((n, n), dtype=np.int64)
    P[np.asarray(perm), np.arange(n)] = np.asarray(signs, dtype=np.int64)
    return P


def spdict(M):
    """Flat {(i,j): Fraction} sparse dict."""
    M = M.tocoo()
    out = {}
    for i, j, v in zip(M.row, M.col, M.data):
        out[(int(i), int(j))] = _frac(v)
    return out


def matvec_check():
    pass


def run():
    c = build_q6_two_skeleton_refinement(1)
    verts = [tuple(v) for v in c.vertices]
    vidx = {v: i for i, v in enumerate(verts)}
    edges = [tuple(e) for e in c.edges]
    eidx = {e: i for i, e in enumerate(edges)}
    faces = [tuple(f) for f in c.faces]
    fidx = {f: i for i, f in enumerate(faces)}
    d0 = c.d0.toarray().astype(np.int64)   # (192,64)
    d1 = c.d1.toarray().astype(np.int64)   # (240,192)

    # ---- J0: vertex antipode (unsigned permutation) ----
    p0 = [vidx[tuple(1 - x for x in v)] for v in verts]
    J0 = perm_matrix(p0, 64)

    # ---- J1 = -P_e : edge permutation, uniform -1 ----
    def eanti(edge):
        a, b = edge
        ta = tuple(1 - x for x in a)
        tb = tuple(1 - x for x in b)
        return eidx[(ta, tb) if ta < tb else (tb, ta)]
    pe = [eanti(e) for e in edges]
    J1 = -perm_matrix(pe, 192)

    # ---- J2: signed face permutation ----
    # geometric image of a face = set-complement of its corners
    face_sets = {frozenset(f): i for i, f in enumerate(faces)}
    p2 = []
    for f in faces:
        cs = frozenset(tuple(1 - x for x in v) for v in f)
        p2.append(face_sets[cs])
    # signs: need (J2 d1)[k] = (d1 J1)[k].  J1 = -P_e so
    # (d1 J1)[k, j] = -d1[k, pe[j]]  (column convention below).
    # Solve per-face sign s_k with J2 = P2 . diag(s): verified below.
    # Work directly with index arithmetic on sparse rows.
    d1_rows = [ {j: int(d1[k, j]) for j in range(192) if d1[k, j]}
                for k in range(240) ]
    # (d1 @ J1)[k, e'] : J1[e, e'] = -1 iff e' = pe[e]... define via
    # columns: J1[:, e'] has -1 at row pe^{-1}?  J1 = -P_e with
    # P_e[pe[j], j] = 1  =>  J1[pe[j], j] = -1.
    # (d1 J1)[k, j] = sum_e d1[k,e] J1[e,j] = -d1[k, e] where pe[e]=j
    # i.e. e = inv_pe[j].
    # (d1 J1)[k,j] = -d1[k, pe[j]]  since J1[pe[j],j] = -1
    target = [[-d1[k, pe[j]] for j in range(192)] for k in range(240)]
    # J2 candidate: J2[p2[k], k] = s_k  => (J2 d1)[p2[k], :] =
    # s_k * d1[k, :].  Equivalently row r=p2[k] of J2 d1 equals
    # s_k * row k of d1.  We need it to equal target row r.
    # So for each k: find s_k = +-1 with s_k*d1[k,:] == target[p2[k],:].
    s2 = [0] * 240
    fails = []
    for k in range(240):
        r = p2[k]
        # compare d1[k] (sparse) with target[r]
        s = None
        for j, v in d1_rows[k].items():
            tv = target[r][j]
            if tv == 0:
                fails.append((k, j, "target zero"))
                s = None
                break
            ratio = Fraction(tv, v)
            if ratio not in (Fraction(1), Fraction(-1)):
                fails.append((k, j, "bad ratio", ratio))
                s = None
                break
            cand = int(ratio)
            if s is None:
                s = cand
            elif s != cand:
                fails.append((k, j, "inconsistent"))
                s = None
                break
        if s is None:
            fails.append((k, "no sign"))
        s2[k] = s if s is not None else 1
    # also ensure no extra nonzeros: target[r] support == d1[k] support
    extra = []
    for k in range(240):
        r = p2[k]
        supp_t = {j for j in range(192) if target[r][j] != 0}
        supp_d = set(d1_rows[k])
        if supp_t != supp_d:
            extra.append(k)
    J2 = signed_perm_mat(p2, s2)

    # ---------- exact verifications (integer arithmetic) ----------
    def eq_int(X, Y):
        return bool(np.array_equal(X, Y))

    res = {}
    res["J1_d0_eq_d0_J0"] = eq_int(J1 @ d0, d0 @ J0)
    res["J2_d1_eq_d1_J1"] = eq_int(J2 @ d1, d1 @ J1)
    res["J0_sq"] = eq_int(J0 @ J0, np.eye(64, dtype=np.int64))
    res["J1_sq"] = eq_int(J1 @ J1, np.eye(192, dtype=np.int64))
    res["J2_sq"] = eq_int(J2 @ J2, np.eye(240, dtype=np.int64))

    # mass preservation over Q (sparse Fraction entrywise)
    M0m, M1m, M2m = assemble_l2_masses(c)
    M0d = spdict(M0m)
    M1d = spdict(M1m)
    M2d = spdict(M2m)

    def perm_mass_ok(Jperm_signs, Md, n):
        # J = signed perm: J[i,j] = s_j delta_{i,perm[j]}
        perm, signs = Jperm_signs
        ds = [Fraction(int(x)) for x in signs]
        # (J^T M J)[i,j] = s_i s_j M[perm[i], perm[j]]
        seen = set()
        for (i, j), v in Md.items():
            seen.add((i, j))
            if ds[i] * ds[j] * Md.get((perm[i], perm[j]),
                                      Fraction(0)) != v:
                return False
        # check image support equals domain support
        img = {(perm[i], perm[j]) for (i, j) in seen}
        if img != seen:
            return False
        return True

    res["M0_pres"] = perm_mass_ok((p0, [1] * 64), M0d, 64)
    res["M1_pres"] = perm_mass_ok((pe, [-1] * 192), M1d, 192)
    res["M2_pres"] = perm_mass_ok((p2, s2), M2d, 240)

    # Hodge: [J1,A1]=0 and J1^T A1 J1 = A1 over Q
    print("assembling exact A1 ...", flush=True)
    A = exact_A1(c)
    # J1 = -P_e : R[i,j] = -1 iff i = pe[j]
    def comm_cov_signedperm(A, perm, sign):
        ne = len(perm)
        inv = [0] * ne
        for j, i in enumerate(perm):
            inv[i] = j
        # (RA)[i,j] = sign[inv[i]] A[inv[i], j]
        # (AR)[i,j] = sign[j] A[i, perm[j]]
        comm_ok = True
        cov_ok = True
        for i in range(ne):
            ii = inv[i]
            si = sign[ii]
            Ai = A[ii]
            Arow = A[i]
            for j in range(ne):
                if si * Ai[j] != sign[j] * Arow[perm[j]]:
                    comm_ok = False
                    break
            if not comm_ok:
                break
        # covariance: (R^T A R)[i,j] = sign[i] sign[j] A[perm[i],perm[j]]
        for i in range(ne):
            Api = A[perm[i]]
            si = sign[i]
            for j in range(ne):
                if si * sign[j] * Api[perm[j]] != A[i][j]:
                    cov_ok = False
                    break
            if not cov_ok:
                break
        return comm_ok, cov_ok

    s1 = [-1] * 192
    comm_ok, cov_ok = comm_cov_signedperm(A, pe, s1)
    res["J1_comm_A1_exact"] = comm_ok
    res["J1_cov_A1_exact"] = cov_ok

    cert = {
        "status": "EXACT integer/rational verification",
        "J0_perm": p0, "J1_perm": pe, "J1_signs": s1,
        "J2_perm": p2, "J2_signs": s2,
        "sign_solve_failures": fails, "sign_solve_extra": extra,
        "results": res,
    }
    out = Path("audits/Q6_ANTIPODE_CHAIN_MAP_CERT.json")
    out.write_text(json.dumps(cert))
    print(json.dumps(res, indent=1))
    print("sign failures:", len(fails), "extra:", len(extra))
    print("wrote", out)


if __name__ == "__main__":
    run()

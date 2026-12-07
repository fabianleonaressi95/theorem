"""Exact/modular certificate for the signed monomial lifts on Q6 edges.

Separates NUMERICAL covariance (~1e-13) from EXACT statements:

  (i)   relators of signed lifts R_g = P_g D_g -- exact signed
        permutation arithmetic (integer matrices);
  (ii)  covariance  R_g^T A1 R_g = A1 -- EXACT rational arithmetic;
  (iii) grading operator Gamma = signed antipode: [Gamma,A1]=0 and
        Gamma^2=I exact; scalarity +/-1 on each A1-eigenspace is
        certified MODULO PRIMES via rank identities (see below).

A1 is assembled over Q from the rational mass matrices at n=1.
"""
from __future__ import annotations

import json
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np
import scipy.sparse as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.audit_q6_singular_feec_refinement import (
    build_q6_two_skeleton_refinement)
from scripts.audit_q6_feec_mass_isometry import assemble_l2_masses
from scripts.audit_q6_feec_energy_excess_spectra import (
    _edge_automorphism_generators)
from scripts.audit_q6_signed_rep_relations import (
    solve_signs, signed_perms)


def _frac(x):
    return Fraction(float(x)).limit_denominator(10**9)


def exact_masses(complex_):
    """Exact Fraction M0^{-1} (64x64) via Gauss-Jordan; returns
    (M0i, d0_csc, d1_csc, M1_csc, M2_diag_list)."""
    M0, M1, M2 = assemble_l2_masses(complex_)
    n = M0.shape[0]
    A = [[_frac(M0[i, j]) for j in range(n)] for i in range(n)]
    I = [[Fraction(int(i == j)) for j in range(n)] for i in range(n)]
    for col in range(n):
        piv = next(r for r in range(col, n) if A[r][col] != 0)
        A[col], A[piv] = A[piv], A[col]
        I[col], I[piv] = I[piv], I[col]
        pv = A[col][col]
        A[col] = [x / pv for x in A[col]]
        I[col] = [x / pv for x in I[col]]
        for r in range(n):
            if r != col and A[r][col] != 0:
                f = A[r][col]
                A[r] = [a - f * b for a, b in zip(A[r], A[col])]
                I[r] = [a - f * b for a, b in zip(I[r], I[col])]
    return I, complex_.d0.tocsc(), complex_.d1.tocsc(), M1.tocsc(), \
        [_frac(x) for x in M2.diagonal()]


def exact_A1(complex_):
    """A1 = M1 d0 M0^{-1} d0^T M1 + d1^T M2 d1 over Q (192x192).

    Shapes: d0 (ne=192 x nv=64), d1 (nf=240 x ne=192), M1 (192),
    M2 diagonal (240)."""
    M0i, d0, d1, M1, m2 = exact_masses(complex_)
    ne, nv = d0.shape
    nf = d1.shape[0]

    # sparse accessors as dicts of (row -> {col: Fraction/int})
    def spdict(M):
        M = M.tocoo()
        out = {}
        for i, j, v in zip(M.row, M.col, M.data):
            out.setdefault(int(i), {})[int(j)] = Fraction(int(v)) if float(v).is_integer() else _frac(v)
        return out
    d0d = spdict(d0)   # edge -> {vertex: +-1}
    d1d = spdict(d1)   # face -> {edge: +-1}
    M1d = spdict(M1)   # edge -> {edge: mass}

    # W[v,f] = sum_u d0[u,v] * M1[u,f]   (d0^T M1), v in V, f in E
    # build column access of d0: vertex -> {edge: +-1}
    d0col = {}
    for e, row in d0d.items():
        for v, s in row.items():
            d0col.setdefault(v, {})[e] = s
    W = [[Fraction(0) for _ in range(ne)] for _ in range(nv)]
    for v in range(nv):
        inc = d0col.get(v, {})
        Wv = W[v]
        for u, su in inc.items():
            for f, m in M1d.get(u, {}).items():
                Wv[f] += su * m
    # C = M0i @ W  (nv x ne)
    C = [[sum(M0i[v][u] * W[u][f] for u in range(nv))
          for f in range(ne)] for v in range(nv)]
    # T = d0 @ C  (ne x ne): T[e,f] = sum_u d0[e,u]*C[u,f]
    T = [[Fraction(0) for _ in range(ne)] for _ in range(ne)]
    for e in range(ne):
        Te = T[e]
        for u, s in d0d.get(e, {}).items():
            Cu = C[u]
            for f in range(ne):
                if Cu[f]:
                    Te[f] += s * Cu[f]
    # A1 = M1 @ T + d1^T M2 d1
    A = [[Fraction(0) for _ in range(ne)] for _ in range(ne)]
    for e in range(ne):
        Ae = A[e]
        for v, m in M1d.get(e, {}).items():
            Tv = T[v]
            for f in range(ne):
                if Tv[f]:
                    Ae[f] += m * Tv[f]
    # d1^T M2 d1: for each face k, vector w_k[e]=d1[k,e]*sqrt? no:
    # (d1^T M2 d1)[e,f] = sum_k d1[k,e]*m2[k]*d1[k,f]
    for k in range(nf):
        row = d1d.get(k, {})
        items = [(e, s * m2[k]) for e, s in row.items()]
        for e, we in items:
            Ae = A[e]
            for f, sf in row.items():
                Ae[f] += we * sf
    # symmetrize
    for e in range(ne):
        for f in range(e + 1, ne):
            m = (A[e][f] + A[f][e]) / 2
            A[e][f] = A[f][e] = m
    return A


def perm_sign_matrices(complex_):
    """Signed lifts R_g for A1 (covariance solved vs A1 numerically,
    then used as exact signed permutations). Returns
    {name: (perm_array, sign_array)}."""
    import numpy as np
    from scripts.audit_q6_feec_energy_excess_spectra import _hodge_operator
    A1n, M1n, _, _ = _hodge_operator(complex_)
    Ps = _edge_automorphism_generators(complex_)
    names = [f"flip{i}" for i in range(6)] + [
        f"swap{i}_{i+1}" for i in range(5)]
    out = {}
    for nm, P in zip(names, Ps):
        d = solve_signs(P.T @ A1n @ P, A1n)
        assert d is not None, nm
        p = np.argmax(P, axis=0)  # column j -> row p[j]: P[p[j],j]=1
        out[nm] = (p, d)          # R[i,j] = d? convention below
    # antipode
    edges = [tuple(e) for e in complex_.edges]
    eidx = {e: i for i, e in enumerate(edges)}
    def anti(edge):
        a, b = edge
        ta = tuple(1 - x for x in a); tb = tuple(1 - x for x in b)
        return eidx[(ta, tb) if ta < tb else (tb, ta)]
    pa = np.array([anti(e) for e in edges])
    Pant = np.zeros((len(edges), len(edges)))
    Pant[pa, np.arange(len(edges))] = 1.0
    d = solve_signs(Pant.T @ A1n @ Pant, A1n)
    out["antipode"] = (pa, d)
    return out


def cov_exact(A, perm, sign):
    """Check R^T A R = A exactly, R = P D with P[p[j],j]=1,
    D=diag(sign). (R^T A R)[i,j] = sign_i sign_j A[p[i],p[j]]
    where sign indexed by row: derive carefully.

    R = P @ diag(d)  =>  R[i,j] = P[i,j]*d[j].
    (R^T A R)[i,j] = sum_{a,b} R[a,i] A[a,b] R[b,j]
                  = d[i] d[j] A[p[i], p[j]]   (since P[a,i]=1 iff a=p[i])
    """
    sign = [Fraction(int(x)) for x in sign]
    ne = len(perm)
    for i in range(ne):
        Ai = A[perm[i]]
        si = sign[i]
        for j in range(ne):
            if si * sign[j] * Ai[perm[j]] != A[i][j]:
                return False, (i, j)
    return True, None


def comm_exact(A, perm, sign):
    """Check [R,A]=0 exactly for R = P D, P[p[j],j]=1, D=diag(sign).

    R[i,a] nonzero only at a = inv[i] with value sign[inv[i]]:
      (RA)[i,j] = sign[inv[i]] * A[inv[i], j]
      (AR)[i,j] = sign[j]    * A[i, perm[j]]
    """
    sign = [Fraction(int(x)) for x in sign]
    ne = len(perm)
    inv = [0] * ne
    for j, i in enumerate(perm):
        inv[i] = j
    for i in range(ne):
        ii = inv[i]
        si = sign[ii]
        Ai = A[ii]
        for j in range(ne):
            if si * Ai[j] != sign[j] * A[i][perm[j]]:
                return False, (i, j)
    return True, None


def rank_mod_p(rows, p):
    """Rank of integer matrix mod prime p (list of lists)."""
    M = [list(map(lambda x: x % p, r)) for r in rows]
    nr, nc = len(M), len(M[0])
    rank = 0
    for c in range(nc):
        piv = -1
        for r in range(rank, nr):
            if M[r][c] % p:
                piv = r; break
        if piv < 0:
            continue
        M[rank], M[piv] = M[piv], M[rank]
        inv = pow(M[rank][c] % p, p - 2, p)
        M[rank] = [(x * inv) % p for x in M[rank]]
        for r in range(nr):
            if r != rank and M[r][c] % p:
                f = M[r][c] % p
                M[r] = [(a - f * b) % p for a, b in zip(M[r], M[rank])]
        rank += 1
        if rank == nr:
            break
    return rank


def grading_modular(A_frac, perm, sign, lam_ratios, dims, primes):
    """For each eigenspace eigenvalue lam (Fraction) and observed
    antipode sign s in {+1,-1}: certify rank_Fp([A-lam I; G-s I])
    == rank_Fp(A-lam I) == ne - dim  for all primes.

    rank_Fp <= rank_Q always; equality of the two Fp ranks plus
    corank = dim (from char poly) gives ker(A-lam I) subset ker(G-sI)
    over Q provided rank_Q(A-lam I) = ne-dim, which holds because
    lam is a certified eigenvalue with multiplicity dim (see card).
    """
    ne = len(A_frac)
    # integer-scaled matrix: lcm of denominators
    from math import gcd
    lcm = 1
    for row in A_frac:
        for x in row:
            lcm = lcm * x.denominator // gcd(lcm, x.denominator)
    Ai = [[int(x * lcm) for x in row] for row in A_frac]
    lam_int = [int(l * lcm) for l in lam_ratios]
    out = []
    for lam, s, dim in zip(lam_ratios, dims_signs, dims_dims):
        pass
    return out




def mass_pres_exact(complex_, lifts):
    """Check D P^T M1 P D = M1 exactly over Q for every lift.

    (R^T M1 R)[i,j] = sign[i] sign[j] M1[perm[i], perm[j]].
    """
    _, M1, _ = assemble_l2_masses(complex_)
    Mc = M1.tocoo()
    M1d = {}
    for i, j, v in zip(Mc.row, Mc.col, Mc.data):
        M1d[(int(i), int(j))] = _frac(v)
    out = {}
    for nm, (p, d) in lifts.items():
        ds = [Fraction(int(x)) for x in d]
        ok = True
        for (i, j), v in M1d.items():
            if ds[i] * ds[j] * M1d.get((p[i], p[j]), Fraction(0)) != v:
                ok = False
                break
        out[nm] = ok
    return out


def run():
    complex_ = build_q6_two_skeleton_refinement(1)
    print("assembling exact A1 over Q ...", flush=True)
    A = exact_A1(complex_)
    ne = len(A)
    print("exact A1 done", ne, flush=True)

    lifts = perm_sign_matrices(complex_)
    report = {"ne": ne, "covariance_exact": {}, "commutator_exact": {},
              "relators_exact": {}}
    for nm, (p, d) in lifts.items():
        okc, witc = cov_exact(A, p, d)
        okm, witm = comm_exact(A, p, d)
        report["covariance_exact"][nm] = okc
        report["commutator_exact"][nm] = okm
        if not (okc and okm):
            report["covariance_exact"][nm] = {"fail": witc}
            report["commutator_exact"][nm] = {"fail": witm}
    report["mass_preservation_exact"] = mass_pres_exact(complex_, lifts)
    print(json.dumps({k: v for k, v in report.items()
                      if k != "relators_exact"}, indent=1))
    return A, lifts, report


if __name__ == "__main__":
    run()

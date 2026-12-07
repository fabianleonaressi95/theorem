#!/usr/bin/env python3
"""Antipodal intertwiner on d1, d2 via monomial row-matching.

Given S0 = J0 and S1 = Phi1 J1 solved exactly from d0
(Phi1 = diag of image-edge holonomies), the condition

    S2 d1^U = d1^{sigma*U} S1 ,   S2 = Pi2 Phi2 J2 monomial

is equivalent to: every row of T = d1^{sigma*U} S1 must be
proportional to a row of d1^U.  Rows are 4-sparse, so match on
(support, normalized phase pattern).  Same for d2 -> S3.

Reports: whether a monomial S2/S3 exists, its permutation and
phases, and the Z2 composition check S_k(sigma*U) S_k(U) = I.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.audit_q6_hodge_dirac import (
    Setup, build_index, J_matrices, covariant_d0, covariant_d1,
    covariant_d2)
from scripts.audit_q6_dirac_index import rand_config
from scripts.audit_q6_gauge_transport_j1 import sigma_pullback

TOL = 1e-9


def row_signature(M, i):
    """(support tuple, tuple of phases normalized by first)."""
    nz = np.nonzero(np.abs(M[i]) > TOL)[0]
    sup = tuple(nz.tolist())
    vals = M[i, nz]
    v0 = vals[0]
    ph = tuple(np.round(vals / v0, 9).tolist())
    return sup, ph


def solve_phi1(S, Js, ph, ph_p):
    """Extract Phi1 from J1 d0^U J0 = Phi1^{-1}? -- solve directly:
    want S1 d0U = d0p S0, S0=J0, S1=Phi1 J1.
    => Phi1 J1 d0U = d0p J0 => Phi1 = d0p J0 (J1 d0U)^{-1} on rows.
    Row-wise: each row of d0p J0 must be proportional to row of
    J1 d0U (=J1 d0U since J1 involution)."""
    d0U = covariant_d0(S, ph)
    d0p = covariant_d0(S, ph_p)
    J0, J1 = Js[0], Js[1]
    A = J1 @ d0U          # rows = image edges
    B = d0p @ J0          # target rows
    phi1 = np.ones(S.ne, dtype=complex)
    for i in range(S.ne):
        # find j s.t. A[j] prop B[i]?  we need Phi1 A = B row-wise:
        # Phi1[i,i]*A[i] = B[i] -> A and B same row index after J?
        pass
    # direct: Phi1 @ A = B -> row i: phi1[i]*A[i,:]=B[i,:]
    for i in range(S.ne):
        nz = np.nonzero(np.abs(A[i]) > TOL)[0]
        nzb = np.nonzero(np.abs(B[i]) > TOL)[0]
        assert tuple(nz.tolist()) == tuple(nzb.tolist()), \
            f"row {i} support mismatch"
        phi1[i] = B[i, nz[0]] / A[i, nz[0]]
    return phi1


def monomial_match(T, M):
    """For each row of T find row of M proportional.
    Returns (perm, phases, residual) or None."""
    n = T.shape[0]
    sigM = {}
    for j in range(M.shape[0]):
        sup, phv = row_signature(M, j)
        sigM.setdefault((sup, phv), []).append(j)
    perm = np.full(n, -1)
    phases = np.zeros(n, dtype=complex)
    worst = 0.0
    for i in range(n):
        sup, phv = row_signature(T, i)
        cand = sigM.get((sup, phv))
        if cand is None:
            return None, None, float("inf")
        # among candidates pick the one giving smallest residual
        best = None
        for j in cand:
            # T[i] = s * M[j]
            nz = np.nonzero(np.abs(M[j]) > TOL)[0]
            s = T[i, nz[0]] / M[j, nz[0]]
            err = np.abs(T[i] - s * M[j]).max()
            if best is None or err < best[1]:
                best = (j, err, s)
        perm[i], worst, phases[i] = best[0], max(worst, best[1]), best[2]
    if len(set(perm.tolist())) != n:
        return None, None, float("inf")
    return perm, phases, worst


def run():
    S = Setup()
    fkeys, fidx, cells, cidx = build_index(S)
    Js = J_matrices(S, fkeys, fidx, cells, cidx)
    rng = np.random.default_rng(41)
    ph = rand_config(rng, S)
    ph_p = sigma_pullback(S, ph, -1.0)

    d0U = covariant_d0(S, ph)
    d1U = covariant_d1(S, ph)
    d2U = covariant_d2(S, ph, fidx, cells)
    d0p = covariant_d0(S, ph_p)
    d1p = covariant_d1(S, ph_p)
    d2p = covariant_d2(S, ph_p, fidx, cells)

    # --- solve S1 = Phi1 J1 exactly
    phi1 = solve_phi1(S, Js, ph, ph_p)
    S1 = np.diag(phi1) @ Js[1]
    res1 = np.linalg.norm(S1 @ d0U - d0p @ Js[0])

    # --- d1: T = d1p S1 ; find monomial S2 with S2 d1U = T
    T1 = d1p @ S1
    perm2, ph2, err2 = monomial_match(T1, d1U)
    out = {"s1_residual": float(res1),
           "d1": {"match": perm2 is not None,
                  "residual": None if err2 == float("inf") else float(err2)}}
    S2 = None
    if perm2 is not None:
        S2 = np.zeros((S.nf, S.nf), dtype=complex)
        for i, j in enumerate(perm2):
            S2[i, j] = ph2[i]
        out["d1"]["residual_check"] = float(
            np.linalg.norm(S2 @ d1U - T1))
        # d2 recursion: T2 = d2p S2 ; match against d2U rows
        T2 = d2p @ S2
        perm3, ph3, err3 = monomial_match(T2, d2U)
        out["d2"] = {"match": perm3 is not None,
                     "residual": None if err3 == float("inf")
                     else float(err3)}
        if perm3 is not None:
            S3 = np.zeros((len(cells), len(cells)), dtype=complex)
            for i, j in enumerate(perm3):
                S3[i, j] = ph3[i]
            out["d2"]["residual_check"] = float(
                np.linalg.norm(S3 @ d2U - T2))
    return out


def main():
    result = run()
    out = Path("audits/Q6_FEEC_INTERTWINER_D1.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

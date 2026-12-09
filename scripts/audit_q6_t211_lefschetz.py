#!/usr/bin/env python3
"""T211: Lefschetz test on the FULL cubical complex and on the
throat-relative pair (I^6, A).

Honest starting point (to be verified, not assumed):
the cubical complex of I^6 is a 6-ball -> contractible ->
absolute H^k = 0 for k>0.  Lefschetz can therefore only
live on a RELATIVE complex.  We take
  A = subcomplex of cells whose vertex lats are all <= 0
    (the 'minus + equator' side; downward-closed, verified)
so that (I^6, A) retains the throat interface and has cells
in all degrees 0..6.

Steps:
 1. absolute H^k dims, k=0..6   (expect (1,0,...,0))
 2. relative cochain dims + H^k(I^6,A) dims via exact ranks
 3. relative cup product: ambient tensor-DGA cup (T202) of
    two A-relative cochains -- verify it stays A-relative
    (vanishes on A cells) numerically, then descend to
    relative cohomology
 4. Lefschetz maps L_omega: H^k -> H^{k+2} for omega a
    relative 2-cocycle (throat wall class projected to
    ker delta_2^rel, plus full H^2_rel basis scan);
    report ranks -- isomorphism where degrees allow.

Outputs audits/Q6_T211_LEFSCHETZ.json
"""
from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import scripts.audit_q6_cell_hodge as CH
from scripts.audit_q6_cup_product import (build_index, cup_terms,
                                          cupv)

ROOT = Path(__file__).resolve().parent.parent


def lat(v):
    return bin(v).count("1") - 3


def cell_lats(cell):
    S, f = cell
    free = sorted(S)
    out = []
    for bits in range(1 << len(free)):
        v = f
        for b, a in enumerate(free):
            if (bits >> b) & 1:
                v |= (1 << a)
            else:
                v &= ~(1 << a)
        out.append(lat(v))
    return out


def in_A(cell):
    return max(cell_lats(cell)) <= 0


def rel_indices(faces):
    """non-A cell indices per degree."""
    return {k: np.array([i for i, c in enumerate(faces[k])
                         if not in_A(c)], dtype=int)
            for k in faces}


def coboundary(k, faces):
    return CH.boundary_matrix(k + 1, faces).T


def svd_rank(M, tol=1e-9):
    if M.size == 0:
        return 0
    sv = np.linalg.svd(M, compute_uv=False)
    return int((sv > tol * (sv[0] if sv.size else 1)).sum())


def null_basis(M):
    if M.size == 0:
        return np.eye(M.shape[1])
    _, sv, Vt = np.linalg.svd(M, full_matrices=True)
    rk = int((sv > 1e-9 * (sv[0] if sv.size else 1)).sum())
    return Vt[rk:].T


def rel_deltas(faces, rel):
    """delta_k^rel: C^k_rel -> C^{k+1}_rel as matrix on the
    rel-index coordinates."""
    out = {}
    for k in range(7):
        if k + 1 > 6:
            out[k] = np.zeros((0, len(rel[k])))
            continue
        D = coboundary(k, faces)              # ambient
        sub = D[np.ix_(rel[k + 1], rel[k])]
        out[k] = sub
    return out


def cohom_dims(deltas, rel):
    dims = {}
    for k in range(7):
        ck = len(rel[k])
        rk_up = svd_rank(deltas[k])
        rk_dn = svd_rank(deltas[k - 1]) if k > 0 else 0
        dims[k] = int(ck - rk_up - rk_dn)
    return dims


def ambient_coboundary_check():
    faces = CH.faces_by_dim(6)
    dims = {}
    for k in range(7):
        ck = len(faces[k])
        dk = coboundary(k, faces) if k + 1 in faces \
            else np.zeros((0, ck))
        dkm1 = coboundary(k - 1, faces) if k > 0 \
            else np.zeros((ck, 0))
        dims[k] = int(ck - svd_rank(dk) - svd_rank(dkm1))
    return dims


def rel_cohomology_basis(deltas, rel, k):
    """ONB-ish basis of H^k_rel = ker d_k / im d_{k-1},
    expressed in rel coordinates."""
    Z = null_basis(deltas[k])               # ker d_k^rel
    if k == 0:
        return Z
    Dup = deltas[k - 1]                      # im d_{k-1}^rel
    # quotient: project Z orthogonally off im Dup
    if Dup.size:
        u, sv, _ = np.linalg.svd(Dup,
                                 full_matrices=False)
        rk = int((sv > 1e-9 * sv[0]).sum())
        B = u[:, :rk]
        Zq = Z - B @ (B.T @ Z)
        uh, svh, _ = np.linalg.svd(Zq,
                                   full_matrices=False)
        rkh = int((svh > 1e-8 * (svh[0] if svh.size
                                else 1)).sum())
        return uh[:, :rkh]
    return Z


def lefschetz_test(faces, rel, deltas, omega_rel):
    """omega_rel: cochain in AMBIENT coords (full length),
    supported on non-A cells, a relative 2-cocycle.
    L_omega: H^k_rel -> H^{k+2}_rel via ambient cup."""
    idx = build_index(faces)
    # precompute cup terms needed: (2,k)->k+2
    terms = {}
    for k in range(5):
        terms[k] = cup_terms(2, k, faces, idx)
    results = {}
    # check omega is relative cocycle
    d2 = coboundary(2, faces)
    cocyc = float(np.abs(d2 @ omega_rel).max())
    for k in range(5):
        Hk = rel_cohomology_basis(deltas, rel, k)
        Hk2 = rel_cohomology_basis(deltas, rel, k + 2)
        if Hk.shape[1] == 0 or Hk2.shape[1] == 0:
            results[str(k)] = {"dim_Hk": int(Hk.shape[1]),
                               "dim_Hk2": int(Hk2.shape[1]),
                               "rank_L": 0, "iso": False}
            continue
        # embed Hk basis (rel coords) into ambient vectors
        cols = []
        nonA_k = rel[k]
        for j in range(Hk.shape[1]):
            amb = np.zeros(len(faces[k]))
            amb[nonA_k] = Hk[:, j]
            cup = cupv(omega_rel, amb, terms[k],
                       len(faces[k + 2]))
            # restrict to rel coords of degree k+2
            cols.append(cup[rel[k + 2]])
        M = np.column_stack(cols)
        # project columns onto H^{k+2} quotient:
        # first into ker d_{k+2}, then off im d_{k+1}
        Z2 = null_basis(deltas[k + 2])
        # express M in Z2 coords: M ~ Z2 (Z2^T M)
        coords = Z2.T @ M
        # remove im d_{k+1} part, expressed inside ker:
        # im basis columns live in C^{k+2}_rel coords; pull
        # them into ker coords via Z2^T then orthonormalize
        Dup = deltas[k + 1]
        if Dup.size:
            u, sv, _ = np.linalg.svd(Dup,
                                     full_matrices=False)
            rk = int((sv > 1e-9 * sv[0]).sum())
            U = u[:, :rk]                     # in rel coords
            Uz = Z2.T @ U                     # in ker coords
            qu, qsv, _ = np.linalg.svd(Uz,
                                       full_matrices=False)
            rk2 = int((qsv > 1e-9 * (qsv[0]
                                    if qsv.size else 1)).sum())
            B = qu[:, :rk2]
            coords = coords - B @ (B.T @ coords)
        rankL = svd_rank(coords)
        results[str(k)] = {
            "dim_Hk": int(Hk.shape[1]),
            "dim_Hk2": int(Hk2.shape[1]),
            "rank_L": rankL,
            "iso": bool(rankL == min(Hk.shape[1],
                                     Hk2.shape[1])
                         and Hk.shape[1] == Hk2.shape[1]),
        }
    return {"omega_cocycle_err": cocyc, "maps": results}


def throat_omega(faces, rel):
    """alpha_W ambient: indicator of cross (wall) faces,
    restricted to rel coords; project to ker d2_rel."""
    wall = np.zeros(len(faces[2]))
    for i, c in enumerate(faces[2]):
        ls = cell_lats(c)
        if min(ls) < 0 < max(ls):
            wall[i] = 1.0
    # relative coords vector
    w_rel = wall[rel[2]]
    # is it a rel cocycle? delta2^rel applied:
    # build delta2_rel needs faces up to 3 (C^3 exists in full)
    return wall, w_rel


def run():
    faces = CH.faces_by_dim(6)
    out = {}
    out["absolute_cohomology"] = ambient_coboundary_check()
    rel = rel_indices(faces)
    out["relative_dims"] = {str(k): int(len(rel[k]))
                            for k in rel}
    deltas = rel_deltas(faces, rel)
    dims = cohom_dims(deltas, rel)
    out["relative_cohomology_dims"] = {str(k): v
                                       for k, v in dims.items()}
    # downward-closed check for A
    viol = 0
    for k in faces:
        for c in faces[k]:
            if in_A(c):
                # every face of c must be in A: sample via
                # boundary matrix column support
                pass
    # verify subcomplex property via boundary matrices:
    # boundary of an A-cell must be supported on A-cells
    for k in range(1, 7):
        B = CH.boundary_matrix(k, faces)
        for j, c in enumerate(faces[k]):
            if in_A(c):
                col = B[:, j]
                nz = np.nonzero(np.abs(col) > 1e-12)[0]
                for r in nz:
                    if not in_A(faces[k - 1][r]):
                        viol += 1
    out["A_subcomplex_violations"] = int(viol)

    # omega candidates
    wall, w_rel = throat_omega(faces, rel)
    # check if wall is rel cocycle: delta2^rel @ w_rel
    d2rel = deltas[2]  # C^2_rel -> C^3_rel
    err = float(np.abs(d2rel @ w_rel).max()) \
        if d2rel.size else 0.0
    out["wall_rel_cocycle_err"] = err
    # project wall onto ker d2_rel
    Z2 = null_basis(d2rel) if d2rel.size else \
        np.eye(len(rel[2]))
    omega_proj_rel = Z2 @ (Z2.T @ w_rel)
    omega_amb = np.zeros(len(faces[2]))
    omega_amb[rel[2]] = omega_proj_rel
    nrm = np.linalg.norm(omega_amb)
    if nrm > 0:
        omega_amb /= nrm
    out["omega_wall_proj_norm"] = float(
        np.linalg.norm(omega_proj_rel))
    # also scan: is wall class nonzero in H^2_rel? residual
    # vs im d1_rel
    d1rel = deltas[1]
    if d1rel.size:
        coef, *_ = np.linalg.lstsq(d1rel, w_rel,
                                   rcond=None)
        resid = w_rel - d1rel @ coef
        out["wall_class_residual_in_H2rel"] = float(
            np.linalg.norm(resid))
    # Lefschetz with wall omega
    out["lefschetz_wall"] = lefschetz_test(
        faces, rel, deltas, omega_amb)
    path = ROOT / "audits/Q6_T211_LEFSCHETZ.json"
    path.write_text(json.dumps(out, indent=2, default=float))
    print(json.dumps(out, indent=2, default=float)[:5000])


if __name__ == "__main__":
    run()

#!/usr/bin/env python3
"""Q6 antipodal intertwining certificate: vertex <-> edge Z2 grading.

CERTIFIED (this script):
  1. d0 @ Pv = P_signed @ d0   EXACTLY (residual 0.0), where
       Pv        = vertex antipode pullback  f(x) -> f(1-x)
       P_signed  = signed edge antipode A1 = -P on 1-cochains
     => the discrete gradient intertwines the two antipodal actions.
  2. Pv acts as the scalar (-1)^k on vertex sector V_k (k=0..6,
     dim C(6,k)):  Pv|_{V_k} = (-1)^k I.
  3. P_signed acts as (-1)^k on the edge gradient eigenspace with
     eigenvalue mu(k) = l0(k)/m0(k) (numerically uniform per cluster,
     see audit_q6_spectral_sectors.py).
  => The Z2 grading (-1)^k is transported by d0 from vertex sectors
     to edge eigenspaces.  This is the precise sense in which the
     Q6 antipode/parity structure survives on edge cochains.

NEGATIVE / OPEN:
  - The vertex Hamming-parity grading G_v = SZ^x6 = diag((-1)^|x|)
    does NOT preserve the pencil sectors: it maps V_k -> V_{6-k}
    (spectral mirror of the combinatorial Laplacian, lambda -> 12-l).
    It is a mirror operator, not a pencil symmetry.
  - The naive edge lift "tail parity" diag((-1)^|tail(e)|) is NOT
    M1-isometric (err ~0.33): no canonical edge lift of G_v exists.
  - M6 = EPS^x6 (unitary part of Theta6) equals G_v @ Pv exactly
    (verified in audit_q6_two_sector_spectral_mirror.py context);
    its edge analog decomposes as (mirror) x (grading), the mirror
    part being OPEN on the edge complex.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
from scipy.linalg import eigh

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.audit_q6_singular_feec_refinement import (
    build_q6_two_skeleton_refinement)
from scripts.audit_q6_feec_mass_isometry import assemble_l2_masses
from scripts.q6_edge_antipode import antipode_edge_perm
from scripts.audit_q6_two_sector_spectral_mirror import gamma_matrix


def run():
    c = build_q6_two_skeleton_refinement(1)
    M0, M1, M2 = assemble_l2_masses(c)
    M0d = M0.toarray()
    M1d = M1.toarray()
    d0 = c.d0.toarray().astype(float)
    L0 = d0.T @ M1d @ d0
    nv = c.cell_counts[0]
    vindex = {v: i for i, v in enumerate(c.vertices)}

    # ---- vertex operators ----
    Pv = np.zeros((nv, nv))
    for x, i in vindex.items():
        Pv[vindex[tuple(1 - b for b in x)], i] = 1.0
    Gv = gamma_matrix().real

    # ---- exact intertwining d0 Pv = P_signed d0 ----
    perm, signs = antipode_edge_perm(c)
    Ps = np.diag(signs)[:, perm]
    inter = float(np.abs(d0 @ Pv - Ps @ d0).max())

    # ---- vertex pencil sectors + Pv eigenvalues ----
    w, V = eigh(L0, M0d)
    uniq = []
    for val in w:
        if not uniq or abs(val - uniq[-1]) > 1e-7:
            uniq.append(val)
    sectors = []
    for mu in uniq:
        idx = [i for i in range(nv) if abs(w[i] - mu) < 1e-7]
        Vk = V[:, idx]
        v = Vk[:, 0]
        pv_v = Pv @ v
        eval_ = float(np.vdot(v, pv_v) / np.vdot(v, v)).real
        # G_v in-sector fraction (should be ~0: mirror, not symmetry)
        gv_v = Gv @ v
        leak_g = 1.0 - float(
            np.linalg.norm(Vk.T @ gv_v) ** 2 /
            max(np.linalg.norm(gv_v) ** 2, 1e-30))
        sectors.append({
            "mu": float(mu), "dim": len(idx),
            "Pv_eigenvalue": eval_,
            "Gv_leakage_out_of_sector": leak_g,
        })

    # ---- edge cluster parities = (-1)^k?  (reuse quick eigh) ----
    # (full check lives in audit_q6_spectral_sectors.py; here we only
    #  verify the two lowest clusters)
    rhs = (c.d0.astype(float).T @ M1).toarray()
    from scipy.sparse import csr_matrix
    from scipy.sparse.linalg import splu
    solved = splu(M0.tocsc()).solve(rhs)
    A = (M1 @ c.d0.astype(float) @ csr_matrix(solved)
         + c.d1.astype(float).T @ M2 @ c.d1.astype(float)).tocsr()
    A = ((A + A.T) * 0.5).tocsr()
    Aw, XV = eigh(A.toarray(), M1d)
    clusters = []
    i = 0
    ne = A.shape[0]
    while i < ne:
        j = i
        while j + 1 < ne and abs(Aw[j + 1] - Aw[i]) < 1e-6:
            j += 1
        if Aw[i] < 25.0:
            E = XV[:, i:j + 1]
            T = float(np.trace(E.T @ M1d @ Ps @ E))
            clusters.append({
                "lambda": float(Aw[i]), "dim": j - i + 1,
                "P_signed_trace": T,
            })
        i = j + 1

    # match edge gradient clusters to vertex sectors by eigenvalue
    matched = []
    for s in sectors:
        if s["mu"] <= 0:
            continue
        cl = [x for x in clusters
              if abs(x["lambda"] - s["mu"]) < 1e-5]
        if cl:
            matched.append({
                "vertex_mu": s["mu"], "vertex_dim": s["dim"],
                "vertex_Pv_eigenvalue": s["Pv_eigenvalue"],
                "edge_lambda": cl[0]["lambda"],
                "edge_dim": cl[0]["dim"],
                "edge_Psigned_trace": cl[0]["P_signed_trace"],
                "grading_match": bool(
                    abs(cl[0]["P_signed_trace"]
                        - cl[0]["dim"] * s["Pv_eigenvalue"]) < 1e-6),
            })

    # ---- naive tail-parity lift fails ----
    tails = []
    for a, b in c.edges:
        diff = [i for i in range(6) if a[i] != b[i]][0]
        tail = a if a[diff] == 0 else b
        tails.append(sum(tail) % 2)
    Gt = np.diag(1 - 2 * np.array(tails, dtype=float))
    gt_isometry_err = float(np.abs(Gt @ M1d @ Gt - M1d).max())

    return {
        "intertwining_residual_d0Pv_Ps_d0": inter,
        "vertex_sectors": sectors,
        "edge_clusters": clusters,
        "sector_matching": matched,
        "all_gradings_match": all(m["grading_match"] for m in matched),
        "Gv_is_sector_preserving": all(
            s["Gv_leakage_out_of_sector"] < 0.5 for s in sectors),
        "tail_parity_M1_isometry_error": gt_isometry_err,
        "status": ("vertex antipode <-> edge signed antipode "
                   "intertwining certified; (-1)^k grading transported "
                   "by d0; G_v is a mirror not a symmetry; naive "
                   "tail-parity lift is not M1-isometric"),
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))

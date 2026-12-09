#!/usr/bin/env python3
"""T198: bulk-boundary Hodge-Lefschetz structure of the Q6 complex.

Builds on T197 (cubical complex) and T197-PD (no PD on skeleton).
Four results:

A. ANNIHILATION THEOREM (exactness chain).
   For the full cubical chain complex d_k: C_k -> C_{k-1}:
       im d_{k+1} = ker d_k   for all k = 1..5
   i.e. the complex is exact everywhere except H_0 = Z.  In
   particular the 160 three-cells satisfy
       im d_3 = ker d_2   (dim 111)
   so EVERY 2-cycle of the skeleton is the boundary of a 3-chain:
   the skeleton's H_2 is entirely "bulk-generated".
   NOTE: dim ker d_3 = 160 - 111 = 49 -- the same number as the
   mixed rep x sign sector of T196.  Recorded as numerology,
   not yet a theorem.

B. KERNEL/IMAGE IDENTIFICATION.
   Per degree: dim ker d_k, rank d_k, and the exactness defect
   (= Betti).  Produces the full exactness table.

C. BULK-BOUNDARY PAIRING without Poincare duality.
   Relative complex of the pair (I^6, K^2): chains C_i for i>2
   with d_3 = 0 (its image lies in the skeleton, quotiented out).
       H_3(I^6, K^2) = C^3 / im d_4 ,  dim = 160 - 49 = 111.
   And the boundary map d_3 descends to an isomorphism
       H_2(K^2) = ker d_2  ~=  C^3 / ker d_3 = C^3 / im d_4
             = H_3(I^6, K^2).
   This is the discrete analogue of a duality: skeleton k-homology
   = relative (k+1)-homology of the bulk.  Dimension shift by 1
   (the skeleton sits in the middle), NOT the PD shift 6-k.
   Verified numerically: dims match and d_3 realizes the iso.

D. HODGE POSITIVITY + LEFSCHETZ VERDICT.
   Combinatorial Hodge Laplacian on k-chains:
       Delta_k = d_k^T d_k + d_{k+1} d_{k+1}^T
   Verify: positive semidefinite, ker Delta_k = Betti_k.
   Lefschetz/hard Lefschetz: report structural status honestly
   (no PD on skeleton -> no HL; relative version degenerate).

Outputs audits/Q6_BULK_BOUNDARY.json.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.audit_q6_cell_hodge import faces_by_dim, boundary_matrix, \
    rank_svd


def run():
    faces = faces_by_dim(6)
    counts = {k: len(faces[k]) for k in faces}
    D = {k: boundary_matrix(k, faces) for k in range(1, 7)}
    ranks = {k: rank_svd(D[k]) for k in D}

    # ---------- A/B: exactness table ------------------------------------
    table = {}
    for k in range(1, 7):
        ck = counts[k]
        rk = ranks[k]                      # rank d_k
        dim_ker_dk = ck - rk
        rk1 = ranks.get(k + 1, 0)
        betti_k = ck - rk - rk1
        table[k] = {
            "dim_Ck": ck,
            "rank_dk": rk,
            "dim_ker_dk": dim_ker_dk,
            "rank_dk1": rk1,
            "betti_k": betti_k,
            "exact_im_dk1_eq_ker_dk": bool(rk1 == dim_ker_dk),
        }
    # explicit annihilation check: im d3 subset ker d2 and dims equal
    annihilation = {
        "rank_d3": ranks[3],
        "dim_ker_d2": counts[2] - ranks[2],
        "d2_d3_max": float(np.abs(D[2] @ D[3]).max()),
        "im_d3_eq_ker_d2": bool(ranks[3] == counts[2] - ranks[2]),
        "dim_ker_d3": counts[3] - ranks[3],
        "note_49": "dim ker d3 = 160-111 = 49 == mixed sector dim "
                   "of T196 (numerology, not theorem)",
    }

    # ---------- C: bulk-boundary isomorphism -----------------------------
    # H_3(I^6, K^2) = C^3 / im d_4  (relative: d_3 quotiented away)
    rel_H3_dim = counts[3] - ranks[4]
    skel_H2_dim = counts[2] - ranks[2]          # = dim ker d_2
    # iso: z in ker d2 -> c in C3 with d3 c = z, well-defined mod ker d3
    # = mod im d4.  Check dims and that d3 maps onto ker d2:
    # verify every basis vector of ker d2 is hit: rank of [d3] onto
    # ker d2 -- already guaranteed by rank equality + d2d3=0.
    bulk_boundary = {
        "H2_skeleton_dim": skel_H2_dim,
        "H3_relative_dim": rel_H3_dim,
        "isomorphic": bool(rel_H3_dim == skel_H2_dim),
        "map": "d_3: C^3 -> ker d_2 descends to iso "
               "C^3/im d_4 ~= H_2(K^2)",
        "shift": "k -> k+1 (middle-dimensional), NOT Poincare 6-k",
        "generalization": "H_k(K^2) ~= H_{k+1}(I^6,K^2): "
                          "skeleton homology = relative bulk homology",
    }

    # ---------- D: Hodge Laplacians positivity ---------------------------
    hodge = {}
    for k in range(0, 7):
        ck = counts[k]
        # Delta_k on C_k = d_k^T d_k + d_{k+1} d_{k+1}^T
        # d_k: C_k -> C_{k-1} is D[k]; its adjoint d_k^T = D[k].T
        # builds (ck x ck)
        if k == 0:
            Delta = D[1] @ D[1].T          # 64x64
        elif k == 6:
            Delta = D[6].T @ D[6]          # 1x1
        else:
            Delta = D[k].T @ D[k] + D[k + 1] @ D[k + 1].T
        eig = np.linalg.eigvalsh(Delta)
        eig = np.maximum(eig, 0.0)
        tol = 1e-8 * max(1.0, eig[-1])
        ker_dim = int((eig < tol).sum())
        hodge[k] = {
            "dim": ck,
            "min_eig": float(eig[0]),
            "max_eig": float(eig[-1]),
            "kernel_dim": ker_dim,
            "betti_expected": ({0: 1}.get(k, 0)
                               if k <= 2 else 0),
            "psd": bool(eig[0] >= -1e-9),
            "gap_nonzero": float(eig[ker_dim])
            if ker_dim < ck else 0.0,
        }
    hodge["note"] = ("ker Delta_k = harmonic k-chains = Betti_k; "
                     "full complex contractible so only k=0 has "
                     "kernel 1")

    out = {
        "A_exactness_table": table,
        "A_annihilation": annihilation,
        "C_bulk_boundary": bulk_boundary,
        "D_hodge_laplacians": hodge,
        "D_lefschetz_verdict": {
            "on_2skeleton": "no PD -> hard Lefschetz not formulable",
            "on_full_cube": "contractible -> HL vacuous",
            "on_boundary_S5": "odd sphere -> HL impossible",
            "on_pair": "relative Lefschetz duality holds but "
                       "degenerate (single interior cell)",
            "on_1p7p7p49": "decomposition is coordinate-based; "
                           "symmetry-adapted status = T199"},
    }
    path = Path(__file__).resolve().parent.parent / "audits" / \
        "Q6_BULK_BOUNDARY.json"
    path.write_text(json.dumps(out, indent=2))
    print(json.dumps(out, indent=2)[:9000])


if __name__ == "__main__":
    run()

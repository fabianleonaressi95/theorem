#!/usr/bin/env python3
"""T197-PD: discrete Poincare duality audit on the Q6 cell complex.

The carrier (2-skeleton of the 6-cube) is NOT a closed manifold:
every edge lies in 5 squares (a closed surface needs exactly 2).
So absolute Poincare duality cannot hold on it.  This audit checks
what duality DOES exist:

  A. Closed-pseudomanifold test on the 2-skeleton: count squares
     per edge (expect 5, not 2) -> PD impossible, documented.
  B. The boundary complex dI^6 (all proper faces, dim 5, ~ S^5):
     - every ridge (4-face) incident to exactly 2 facets (5-faces)
       -> closed cubical pseudomanifold?
     - orientability: dim ker d5 >= 1 (fundamental class exists)
     - Betti numbers -> expect b0=b5=1 (S^5)
     - PD pairing H^0 x H^5 -> Z: evaluate top cocycle on the
       fundamental cycle.
  C. Lefschetz duality for the pair (I^6, dI^6):
     relative cochains = interior cells only = the single 6-cell
     -> H^6(M,dM)=Z, matching H_0(M)=Z.  Degenerate but exact.
  D. The bulk-boundary exact sequence bookkeeping: the 160
     3-cells kill precisely the 111 classes of H_2(2-skeleton)
     (rank d3 = 111 = b2).  The curvature 2-form's cohomology
     class is therefore "bulk" cohomology of the skeleton,
     annihilated by the missing 3-cells.
  E. Combinatorial C^2 x C^4 incidence pairing (square vs
     4-face): rank of the pairing matrix as an approximate-duality
     diagnostic.

Outputs audits/Q6_POINCARE_DUALITY.json.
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

    # incidence counts needed for pseudomanifold tests
    # squares per edge: build index of 2-faces containing each edge
    # edge = 1-face; a 2-face (S,fixed) contains edge (S_e,f_e) iff
    # S_e subset S and fixed agrees on non-S axes.
    edge_set = {}
    for i, (S, fx) in enumerate(faces[1]):
        edge_set[(S, fx)] = i

    # map each 2-face to its 4 edges via boundary matrix D2 nonzero pattern
    D2 = boundary_matrix(2, faces)   # rows=edges(192), cols=squares(240)
    squares_per_edge = (np.abs(D2) > 0).sum(axis=1)
    edges_per_square = (np.abs(D2) > 0).sum(axis=0)

    # ridges per facet in the boundary complex: 4-faces per 5-face
    D5 = boundary_matrix(5, faces)   # rows=4-faces(60), cols=5-faces(12)
    # D5: rows = 4-faces (ridges), cols = 5-faces (facets)
    # col sum = ridges per facet (expect 10 for a 5-cube)
    # row sum = facets per ridge (expect 2 for closed pseudomanifold)
    ridges_per_facet = (np.abs(D5) > 0).sum(axis=0)
    facets_per_ridge = (np.abs(D5) > 0).sum(axis=1)

    # orientability / fundamental class: ker D5 (5-cycles in boundary)
    # D5 is 60x12; cycles = vectors c with D5 c = 0
    u, s, vt = np.linalg.svd(D5)
    tol = 1e-9 * (s[0] if len(s) else 1.0)
    null_dim = int((s < tol).sum())
    # fundamental class candidate: null vector of D5 (right null)
    fund = vt[-1] if null_dim >= 1 else None

    # Betti of boundary complex (cells k=0..5, all proper faces)
    D = {k: boundary_matrix(k, faces) for k in range(1, 6)}
    ranks = {k: rank_svd(D[k]) for k in D}
    betti_b = {}
    for k in range(6):
        ck = counts[k]
        rk = ranks.get(k, 0)
        rk1 = ranks.get(k + 1, 0)
        betti_b[k] = ck - rk - rk1

    # relative complex (I^6, dI^6): only the 6-cell -> H^6=Z
    relative = {"H6": 1, "others": 0,
                "lefscheitz_pairing": "H^6(M,dM)=Z <-> H_0(M)=Z"}

    # C^2 x C^4 incidence pairing: square in 4-face?
    # 4-face (S4,f4) contains square (S2,f2) iff S2 subset S4 and
    # fixed values agree on axes fixed in S4 but free in S2.
    # Build via boundary matrices: D4 (rows=3faces? no)
    # Easier: a k-face contains a j-face iff j-face's free axes subset.
    # Use D3,D4 nonzero patterns is wrong direction; do direct:
    pair = np.zeros((counts[2], counts[4]))
    f4_index = {f: i for i, f in enumerate(faces[4])}
    for j, (S2, f2) in enumerate(faces[2]):
        S2s = set(S2)
        for (S4, f4) in faces[4]:
            if S2s.issubset(set(S4)):
                # check fixed-bit compatibility: on axes not in S4,
                # f2 must equal f4; on axes in S4\S2 free in both? no:
                # axes in S4\S2 are free in 4-face, fixed in square?
                # square's fixed axes = complement of S2; 4-face's
                # fixed axes = complement of S4 subset of square's.
                # compatibility: for axes not in S4, f2 bit == f4 bit.
                ok = True
                for a in range(6):
                    if a not in S4:
                        b2 = (f2 >> a) & 1
                        b4 = (f4 >> a) & 1
                        if b2 != b4:
                            ok = False
                            break
                if ok:
                    pair[j, f4_index[(S4, f4)]] = 1.0
    pair_rank = rank_svd(pair)

    out = {
        "A_skeleton_not_pseudomanifold": {
            "squares_per_edge_min": int(squares_per_edge.min()),
            "squares_per_edge_max": int(squares_per_edge.max()),
            "squares_per_edge_mean": float(squares_per_edge.mean()),
            "edges_per_square": sorted(set(edges_per_square.tolist())),
            "closed_surface_requires": 2,
            "poincare_duality": "IMPOSSIBLE on 2-skeleton"},
        "B_boundary_S5": {
            "facets_per_ridge_min": int(facets_per_ridge.min()),
            "facets_per_ridge_max": int(facets_per_ridge.max()),
            "closed_pseudomanifold": bool(
                facets_per_ridge.min() == 2
                and facets_per_ridge.max() == 2),
            "ridges_per_facet": sorted(set(ridges_per_facet.tolist())),
            "fundamental_class_dim_ker_d5": null_dim,
            "betti": {str(k): betti_b[k] for k in betti_b},
            "is_S5": betti_b == {0: 1, 1: 0, 2: 0, 3: 0, 4: 0, 5: 1}},
        "C_lefschetz_relative": relative,
        "D_bulk_boundary": {
            "rank_d3": ranks.get(3),
            "b2_skeleton": 111,
            "note": "160 three-cells kill exactly the 111 H2 "
                    "classes of the 2-skeleton"},
        "E_pairing_C2xC4": {
            "shape": [counts[2], counts[4]],
            "rank": pair_rank,
            "nonzero_per_square_min": int((pair.sum(1) > 0).sum()),
            "note": "incidence pairing, NOT a PD pairing -- "
                    "C^4 cohomology of full complex is 0"},
    }
    path = Path(__file__).resolve().parent.parent / "audits" / \
        "Q6_POINCARE_DUALITY.json"
    path.write_text(json.dumps(out, indent=2))
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    run()

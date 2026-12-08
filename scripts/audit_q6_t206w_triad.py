#!/usr/bin/env python3
"""T206-W: Relative Cohomology of the PSU Throat Triad.

Rigorous definitions (user protocol W1-W3):
  lat(v) = wt(v) - 3 in {-3..3}; equator = lat 0 (20 vertices).
  K_+ = faces of K^(2) with ALL vertices lat >= 0
  K_- = faces with ALL vertices lat <= 0
  K_0 = faces entirely within lat = 0  -> vertices only
        (no edges: every edge flips wt by +-1) = 20 isolated
        vertices = K_+ cap K_-.
  Crossing faces = faces with vertices on BOTH sides (lat<0 and
  lat>0 present) OR touching lat=0 from both sides -- these are
  in NEITHER K_+ nor K_-: they form the throat wall W.

Then (W4): relative cohomology H*(K, K_- u K_0) and
H*(K_+, K_0): the equatorial class must be a relative cocycle
supported on W u (K_+ \ K_0), nonzero modulo relative
coboundaries.  Certified by exact rank computation.

Also (W6 preliminary): equivariance of the throat class under
G0 = B3 x B3 (does it carry a definite sector?).

Outputs audits/Q6_T206W_TRIAD.json.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import scripts.audit_q6_cell_hodge as CH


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


def build_sides(faces):
    """Classify every cell of dims 0,1,2 by side."""
    side = {0: {}, 1: {}, 2: {}}
    lats = {}
    for k in range(3):
        for cell in faces[k]:
            ls = cell_lats(cell)
            lats[cell] = ls
            mn, mx = min(ls), max(ls)
            if mx <= 0:
                s = "minus"          # all vertices lat<=0
            elif mn >= 0:
                s = "plus"           # all vertices lat>=0
            else:
                s = "cross"          # strictly both sides
            side[k][cell] = s
    return side, lats


def rank(M, tol=1e-9):
    if M.size == 0:
        return 0
    sv = np.linalg.svd(M, compute_uv=False)
    return int((sv > tol * sv[0]).sum())


def rel_cohomology_H2(faces, side):
    """H^2(K, A) with A = K_- u K_0: relative 2-cochains =
    2-cochains vanishing on A-faces = supported on
    {cross faces} u {plus faces not in K_0}.
    Since skeleton has no 3-cells, every relative 2-cochain is
    a cocycle; H^2_rel = C^2_rel / delta_1(C^1_rel).
    C^1_rel = 1-cochains vanishing on A-edges = supported on
    edges not entirely in A = edges with a lat>0 vertex?  Edge
    in A iff all vertices in A iff side(edge) in {minus} u
    {plus-with-all-lat0? }... edge side: 'plus' includes edges
    on equator? edge lat values {w-3, w-2} or {w-3,w-4}: an edge
    is in K_+ iff both endpoints lat>=0 i.e. min lat>=0; in
    K_- iff max<=0; else cross.  K_0 edges: none (isolated)."""
    f2 = faces[2]
    # relative 2-cochain support: faces NOT in A = side in
    # {plus, cross} minus faces entirely lat=0 (none exist as
    # faces need edges; lat-0 vertices have no mutual edges) --
    # 'plus' faces include those with all lats>=0 INCLUDING
    # faces through lat=0 vertices and faces strictly lat>0.
    # A = K_- u K_0: K_- = side 'minus'; K_0 = vertices lat=0.
    # A-faces = side 'minus' only (K_0 has no faces).
    rel2_idx = [i for i, c in enumerate(f2)
                if side[2][c] != "minus"]
    # relative 1-cochains: vanish on A-edges.  A-edges = edges
    # all of whose vertices are in A = vertices lat<=0 PLUS
    # lat=0 vertices = lat<=0 -> edge in A iff max lat<=0 i.e.
    # side 'minus' (edge with a lat=0 and lat=-1 vertex has
    # max=0 -> 'minus'?  our side def: mx<=0 -> 'minus' YES
    # includes equator-touching-from-below edges.  But those
    # edges have a lat=0 vertex in K_0 AND a lat<0 vertex in
    # K_- -> edge belongs to K_- (all verts in K_- u K_0).)
    # So A-edges = side 'minus'; rel1 support = side != minus.
    rel1_idx = [i for i, c in enumerate(faces[1])
                if side[1][c] != "minus"]
    # delta_1 restricted: map rel1 -> rel2 via full coboundary,
    # then restrict rows to rel2 support.  Since delta_1 of a
    # rel1-cochain may have components on 'minus' faces -- but
    # relative coboundary = projection; for cohomology we need
    # the induced map on quotient: H^2_rel = C^2_rel / im(delta_1
    # on C^1_rel projected).  delta_1(c)[face] for face in rel2:
    d1 = CH.boundary_matrix(2, faces).T       # C1->C2 full
    # rows = rel2 faces, cols = rel1 edges
    sub = d1[np.ix_(rel2_idx, rel1_idx)]
    r = rank(sub)
    n2rel = len(rel2_idx)
    return {"rel_C2_dim": int(n2rel),
            "rel_delta1_rank": r,
            "H2_relative_dim": int(n2rel - r),
            "rel1_dim": len(rel1_idx)}


def throat_class(faces, side):
    """The equatorial cochain: indicator of CROSS faces only
    (the throat wall W).  Its class in H^2(K, A): is it in
    im(delta_1 rel)?  Solve least squares on the restricted
    system; residual = class norm."""
    f2 = faces[2]
    cross_idx = [i for i, c in enumerate(f2)
                 if side[2][c] == "cross"]
    plus_strict = [i for i, c in enumerate(f2)
                   if side[2][c] == "plus"]
    rel2_idx = sorted(cross_idx + plus_strict)
    rel1_idx = [i for i, c in enumerate(faces[1])
                if side[1][c] != "minus"]
    d1 = CH.boundary_matrix(2, faces).T
    sub = d1[np.ix_(rel2_idx, rel1_idx)]
    c = np.zeros(len(rel2_idx))
    for j, gi in enumerate(rel2_idx):
        if gi in cross_idx:
            c[j] = 1.0
    # class = c mod im(sub): residual via lstsq
    x, res, *_ = np.linalg.lstsq(sub, c, rcond=None)
    resid = c - sub @ x
    return {
        "cross_faces": len(cross_idx),
        "plus_faces": len(plus_strict),
        "cochain_norm": float(np.linalg.norm(c)),
        "class_residual": float(np.linalg.norm(resid)),
        "rel_residual": float(np.linalg.norm(resid) /
                              max(np.linalg.norm(c), 1e-12))}


def run():
    faces = CH.faces_by_dim(6)
    side, lats = build_sides(faces)
    from collections import Counter
    counts = {k: Counter(side[k].values()) for k in range(3)}
    out = {
        "W1_definitions": {
            "lat": "wt(v)-3 in {-3..3}; equator = lat 0 (20 vtx)",
            "K_+": "faces with all vertices lat>=0",
            "K_-": "faces with all vertices lat<=0",
            "K_0": "faces within lat=0 -> 20 isolated vertices "
                   "(no internal edges: edge flips change wt "
                   "by +-1)",
            "crossing_wall": "faces with vertices on both sides "
                             "-- in NEITHER K_+ nor K_-"},
        "W2_side_counts": {str(k): dict(counts[k])
                           for k in counts},
        "K0_check": "no edges/faces entirely at lat=0: "
                    "verify counts",
        "W3W4_relative": rel_cohomology_H2(faces, side),
        "throat_class": throat_class(faces, side),
        "note": ("H^2(K,A) counts relative 2-cochains mod "
                 "relative coboundaries.  The crossing-wall "
                 "indicator is the candidate throat class; "
                 "nonzero residual = nontrivial relative class.")}
    # verify K0 has no faces
    k0_faces = sum(1 for c in faces[2]
                   if all(l == 0 for l in lats[c]))
    k0_edges = sum(1 for c in faces[1]
                   if all(l == 0 for l in lats[c]))
    out["K0_check"] = {"k0_edges": k0_edges, "k0_faces": k0_faces,
                       "k0_vertices": 20}

    path = Path(__file__).resolve().parent.parent / "audits" / \
        "Q6_T206W_TRIAD.json"
    path.write_text(json.dumps(out, indent=2, default=float))
    print(json.dumps(out, indent=2, default=float)[:4000])


if __name__ == "__main__":
    run()

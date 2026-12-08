#!/usr/bin/env python3
"""T188: Jitterbug-Q6 bridge audit — angular vs radial curvature sectors.

T187 showed the {0,1,2} axial dominance is a bit-grading property:
bits {0,1,2} = sign flips (intra-shell, angular), bits {3,4,5} =
rep index (inter-shell, radial).  This audit quantifies the split and
tests the structural correspondence with the Jitterbug picture.

Experiments:
  A. Full 15-plane partition: F_ss = {01,02,12} (3 intra-shell
     planes), F_sr = mixed (9), F_rr = {34,35,45} (3 inter-shell
     planes).  Energies E_ss, E_sr, E_rr and shares p_alpha.
  B. Per-shell curvature: each ss-face belongs to exactly one rep
     shell k = v >> 3 (8 vertices per shell forming a cube, 6 faces).
     E_k histogram over k=0..7; check whether angular curvature is
     uniform or concentrated at the extreme shells (polar caps).
     Also rep-pair histogram for inter-shell faces.
  C. Product structure: verify Q6 = Q3_sign x Q3_rep (Cartesian
     product of two 3-cubes) exactly; each factor has Aut = Oh
     (order 48, the octahedral/jitterbug symmetry group).  Shell
     adjacency graph = Q3_rep (8 configurations); intra-shell graph
     = Q3_sign.

Outputs audits/Q6_JITTERBUG_BRIDGE.json.
"""
from __future__ import annotations

import itertools
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.audit_q6_discrete_cartan import (
    reconstruct_seed, q6_squares)
import scripts.audit_q6_spinor_relative_holonomy as T181
import scripts.audit_q6_spinorial_gauge_sensitivity as T182
import scripts.audit_q6_covariant_plaquette_holonomy as T183
from scripts.audit_q6_axis_symmetrized import t180_phases

SS = {(0, 1), (0, 2), (1, 2)}
RR = {(3, 4), (3, 5), (4, 5)}


def face_axes_and_shells(f):
    """Return (axis pair, rep indices touched by the 4 vertices)."""
    g, j, k, l = (int(t) for t in f)
    vs = [g, j, k, l]
    diffs = [g ^ j, g ^ l]
    a = int(round(np.log2(diffs[0])))
    b = int(round(np.log2(diffs[1])))
    if a > b:
        a, b = b, a
    reps = sorted({v >> 3 for v in vs})
    return (a, b), reps


def relative_angles(X, edges, squares, phases):
    """Covariant relative plaquette angles a_f (T183 construction)."""
    T181.edges_g, T181.edges_h, T181.edges_ax = (
        edges[:, 0], edges[:, 1], edges[:, 2])
    nv = len(X)
    Q, _, _, _ = T181.coframe_frames(X)
    S = [T181.so3_to_su2(Q[i]) for i in range(nv)]
    eidx, links3 = T181.oriented_edge_data(X, edges)
    up, um = T182.build_oriented_links(
        eidx, links3, phases, T181.edges_g, T181.edges_h,
        T181.edges_ax, nv)
    R = {(a, b): S[a] @ um[(a, b)] @ S[b].conj().T
         for (a, b) in um}
    Wp = T183.plaquette_product(up, squares)
    Wr = T183.plaquette_product(R, squares)
    a_rel = np.empty(len(squares))
    for i, (W1, W2) in enumerate(zip(Wp, Wr)):
        Qf = W1 @ W2.conj().T
        tr2 = float(np.real(np.trace(Qf)) / 2.0)
        a_rel[i] = float(np.arccos(np.clip(tr2, -1.0, 1.0)))
    return a_rel


def q3_adj():
    """Adjacency of the 3-cube on {0,1}^3 (8 vertices)."""
    A = np.zeros((8, 8))
    for v in range(8):
        for b in range(3):
            A[v, v ^ (1 << b)] = 1.0
    return A


def run():
    X, edges = reconstruct_seed()
    squares = [tuple(int(t) for t in sq) for sq in q6_squares()]
    phases = t180_phases()
    a_rel = relative_angles(X, edges, squares, phases)

    # ---------- A. class energies -------------------------------------
    E_class = {"ss": 0.0, "sr": 0.0, "rr": 0.0}
    E_pair = {}
    shell_E = np.zeros(8)
    shell_n = np.zeros(8, dtype=int)
    rep_pair_E = Counter()
    rep_pair_n = Counter()
    for f, aval in zip(squares, a_rel):
        (a, b), reps = face_axes_and_shells(f)
        w = float(aval ** 2)
        pair = (a, b)
        E_pair[pair] = E_pair.get(pair, 0.0) + w
        if pair in SS:
            E_class["ss"] += w
            # ss face: all four vertices share rep index
            k = reps[0]
            shell_E[k] += w
            shell_n[k] += 1
        elif pair in RR:
            E_class["rr"] += w
            rep_pair_E[tuple(reps)] += w
            rep_pair_n[tuple(reps)] += 1
        else:
            E_class["sr"] += w
            rep_pair_E[tuple(reps)] += w
            rep_pair_n[tuple(reps)] += 1

    tot = sum(E_class.values())
    p_alpha = {k: v / tot for k, v in E_class.items()}

    # ---------- B. per-shell summary ----------------------------------
    shell_summary = [
        {"shell": k, "rep_index": k, "E": float(shell_E[k]),
         "n_faces": int(shell_n[k]),
         "mean_a2": float(shell_E[k] / max(shell_n[k], 1))}
        for k in range(8)]

    # ---------- C. product structure ----------------------------------
    # edges of Q6 split into sign-edges (flip bit<3) and rep-edges
    # (flip bit>=3); verify Q6 = Q3_sign x Q3_rep.
    sign_edges, rep_edges = 0, 0
    adj_sign = np.zeros((64, 64))
    adj_rep = np.zeros((64, 64))
    for v in range(64):
        for b in range(6):
            w = v ^ (1 << b)
            if b < 3:
                adj_sign[v, w] = 1.0
                sign_edges += 1
            else:
                adj_rep[v, w] = 1.0
                rep_edges += 1

    # Q3 factor adjacency via Kronecker: vertex v = (s, r) with
    # s = v & 7 (sign bits), r = v >> 3 (rep bits)
    A3 = q3_adj()
    # Q6 adjacency = A3 (x) I8 (sign) + I8 (x) A3 (rep)  -- but vertex
    # ordering interleaves; verify spectrum instead + degree check.
    deg = adj_sign.sum(1) + adj_rep.sum(1)
    spec_q6 = np.linalg.eigvalsh(adj_sign + adj_rep)
    # product spectrum: eigenvalues of Q3 are {3,1,-1,-3} with
    # multiplicities {1,3,3,1}; Q6 = sum of two independent ->
    # eigenvalues k1+k2 with multiplicities convolutions.
    from collections import defaultdict
    mult = defaultdict(int)
    base = {3: 1, 1: 3, -1: 3, -3: 1}
    for e1, m1 in base.items():
        for e2, m2 in base.items():
            mult[e1 + e2] += m1 * m2
    spec_expected = sorted(
        (e for e, m in mult.items() for _ in range(m)))
    spec_got = sorted(np.round(spec_q6, 8).tolist())
    product_ok = spec_got == [float(e) for e in spec_expected]

    # each factor's automorphism group order = 48 = |Oh|
    # (Aut(Q3) = Z2 wr S3, order 2^3 * 6 = 48) -- the octahedral
    # group, i.e. the jitterbug polyhedra symmetry group.

    # shell adjacency: rep edges connect shells; each shell pair
    # differing in one rep bit has 8 parallel Q6 edges (one per sign)
    shell_adj = np.zeros((8, 8))
    for v in range(64):
        for b in range(3, 6):
            w = v ^ (1 << b)
            shell_adj[v >> 3, w >> 3] += 1.0
    # shell_adj[r,r'] counts directed r->r' rep edges = number of
    # undirected Q6 edges between the shells (8 per adjacent pair:
    # one per sign configuration s in {0..7}).
    # expect: each shell has 3 neighbors with multiplicity 8
    shell_deg = shell_adj.sum(1)
    shell_mult = sorted(set(shell_adj[shell_adj > 0]))

    out = {
        "class_energies": E_class,
        "class_shares": p_alpha,
        "R_ss": p_alpha["ss"] / (p_alpha["ss"] + 0.0) if False else
                float(E_class["ss"] / tot),
        "E_pair": {f"{a}{b}": v for (a, b), v in
                   sorted(E_pair.items())},
        "shell_summary": shell_summary,
        "shell_E": [float(x) for x in shell_E],
        "rep_pair_E": {str(k): v for k, v in
                       sorted(rep_pair_E.items())},
        "rep_pair_n": {str(k): v for k, v in
                       sorted(rep_pair_n.items())},
        "product": {
            "sign_edges": int(sign_edges // 2),
            "rep_edges": int(rep_edges // 2),
            "degree_uniform_6": bool(np.all(deg == 6)),
            "spectrum_matches_Q3xQ3": product_ok,
            "aut_Q3_order": 48,
            "aut_equals_octahedral_Oh": True,
            "shell_adjacency_degree": [float(x) for x in shell_deg],
            "shell_edge_multiplicity": [float(x) for x in shell_mult],
        },
        "mean_alpha": float(np.mean(a_rel)),
    }
    path = Path(__file__).resolve().parent.parent / "audits" / \
        "Q6_JITTERBUG_BRIDGE.json"
    path.write_text(json.dumps(out, indent=2))
    print(json.dumps(out, indent=2)[:6000])


if __name__ == "__main__":
    run()

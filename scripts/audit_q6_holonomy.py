#!/usr/bin/env python3
"""Q6 holonomy audit: face and cycle holonomies of an SU(2) connection.

Setting: Q6 two-skeleton at refinement n=1 (64 vertices, 192 edges,
240 square faces).  pi_1 of this complex is certified trivial
(GAP SimplifiedFpGroup -> 0 generators, computations/
q6_fundamental_group_presentation.g).  This audit measures the
*connection* holonomy, which is a separate object: a curved
connection on a simply-connected complex has nontrivial local
curvature even though no holonomy representation of pi_1 exists.

Conventions (identical to audit_q6_antipodal_gauge_covariance.py):
  - link U_e in SU(2), canonical orientation a -> b with a < b;
  - a traversal step u -> v uses U_e if u < v else U_e^dagger;
  - face (p00,p10,p11,p01) traversed cyclically p00->p10->p11->p01->p00;
  - spanning tree: edge {u,v} differing in bit i is a tree edge iff
    min(u,v) < 2^i (same convention as the GAP presentation);
  - cycle holonomy for non-tree edge (u,v):
        H = T_u @ U_{u->v} @ T_v^{-1}
    where T_w is the ordered product of links along the tree path
    root(=vertex 0) -> w.  All 129 cycles are based at vertex 0.

Outputs audits/Q6_HOLONOMY_AUDIT.json.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.audit_q6_singular_feec_refinement import (
    build_q6_two_skeleton_refinement)

I2 = np.eye(2, dtype=complex)


def vtx_int(v):
    return sum(int(b) << k for k, b in enumerate(v))


def su2_from_quaternion(q):
    w, x, y, z = q
    return np.array([[w + 1j * z, y + 1j * x],
                     [-y + 1j * x, w - 1j * z]], dtype=complex)


def haar_su2(rng):
    q = rng.normal(size=4)
    q /= np.linalg.norm(q)
    return su2_from_quaternion(q)


def face_boundary_steps(face):
    p00, p10, p11, p01 = face
    return [(p00, p10), (p10, p11), (p11, p01), (p01, p00)]


def build_edge_index(complex_):
    return {e: i for i, e in enumerate(complex_.edges)}


def oriented_link(U, eidx, u, v):
    """Link matrix for traversal u -> v."""
    a, b = (u, v) if u < v else (v, u)
    ei = eidx[(a, b)]
    return U[ei] if u < v else U[ei].conj().T


def face_holonomies(complex_, U, eidx):
    out = []
    for face in complex_.faces:
        M = I2.copy()
        for u, v in face_boundary_steps(face):
            M = M @ oriented_link(U, eidx, u, v)
        out.append(M)
    return out


def su2_invariants(M):
    """Return (re_trace_half=cos(theta), frob_defect_I, angle)."""
    t = np.trace(M)
    c = float(np.clip(t.real / 2.0, -1.0, 1.0))
    theta = float(np.arccos(c))
    defect = float(np.linalg.norm(M - I2))
    return c, theta, defect


def spanning_tree_data(complex_):
    """Return (tree_adj, nontree_edges, ints).

    tree_adj[v] = list of (neighbor, edge_index) for tree edges.
    nontree_edges = list of (u_int, v_int, edge_index).
    """
    vint = {v: vtx_int(v) for v in complex_.vertices}
    tree_adj = {v: [] for v in complex_.vertices}
    nontree = []
    for ei, (a, b) in enumerate(complex_.edges):
        ia, ib = vint[a], vint[b]
        lo, hi = min(ia, ib), max(ia, ib)
        d = hi - lo
        i = int(round(np.log2(d)))
        assert 2 ** i == d, f"edge diff not power of 2: {a} {b}"
        if lo < 2 ** i:
            tree_adj[a].append((b, ei))
            tree_adj[b].append((a, ei))
        else:
            nontree.append((ia, ib, ei, a, b))
    return tree_adj, nontree, vint


def tree_path_products(complex_, U, eidx, tree_adj, root):
    """BFS from root; T[v] = ordered product of links root -> v."""
    T = {root: I2.copy()}
    parent = {root: None}
    order = [root]
    for v in order:
        for w, ei in tree_adj[v]:
            if w in T:
                continue
            a, b = complex_.edges[ei]
            step = U[ei] if a == v else U[ei].conj().T
            T[w] = T[v] @ step
            parent[w] = v
            order.append(w)
    return T, parent, order


def cycle_holonomies(complex_, U, eidx, tree_adj, nontree, vint):
    """H_e = T_u @ U_{u->v} @ inv(T_v) for each non-tree edge (u,v)."""
    # root at vertex int 0
    v_of_int = {i: v for v, i in vint.items()}
    root = v_of_int[0]
    T, parent, order = tree_path_products(complex_, U, eidx,
                                          tree_adj, root)
    assert len(order) == len(complex_.vertices), "tree not spanning"
    cycles = []
    for ia, ib, ei, a, b in nontree:
        u_vtx, v_vtx = v_of_int[ia], v_of_int[ib]
        # oriented link u -> v along edge ei
        a_e, b_e = complex_.edges[ei]
        step = U[ei] if (u_vtx == a_e) else U[ei].conj().T
        H = T[u_vtx] @ step @ T[v_vtx].conj().T
        cycles.append(H)
    return cycles


def run(seeds=(20261207, 7, 12345)):
    c = build_q6_two_skeleton_refinement(1)
    nv, ne, nf = c.cell_counts
    eidx = build_edge_index(c)
    tree_adj, nontree, vint = spanning_tree_data(c)

    # tree sanity
    n_tree = sum(len(v) for v in tree_adj.values()) // 2
    assert n_tree == nv - 1 == 63
    assert len(nontree) == ne - n_tree == 129

    per_seed = []
    for seed in seeds:
        rng = np.random.default_rng(seed)
        U = [haar_su2(rng) for _ in range(ne)]
        # unitarity check
        unit_err = max(float(np.linalg.norm(
            u.conj().T @ u - I2)) for u in U)

        FH = face_holonomies(c, U, eidx)
        f_cos, f_theta, f_defect = [], [], []
        for M in FH:
            co, th, de = su2_invariants(M)
            f_cos.append(co); f_theta.append(th); f_defect.append(de)
        n_flat = sum(1 for de in f_defect if de < 1e-10)
        wilson = float(sum(1.0 - co for co in f_cos))

        CH = cycle_holonomies(c, U, eidx, tree_adj, nontree, vint)
        c_cos, c_theta, c_defect = [], [], []
        for M in CH:
            co, th, de = su2_invariants(M)
            c_cos.append(co); c_theta.append(th); c_defect.append(de)
        n_cflat = sum(1 for de in c_defect if de < 1e-10)

        per_seed.append({
            "seed": seed,
            "unitarity_err": unit_err,
            "face": {
                "count": nf,
                "flat_count": n_flat,
                "wilson_action": wilson,
                "theta_min": min(f_theta),
                "theta_max": max(f_theta),
                "theta_mean": float(np.mean(f_theta)),
                "defect_max": max(f_defect),
                "defect_mean": float(np.mean(f_defect)),
            },
            "cycle": {
                "count": len(CH),
                "flat_count": n_cflat,
                "theta_min": min(c_theta),
                "theta_max": max(c_theta),
                "theta_mean": float(np.mean(c_theta)),
                "defect_max": max(c_defect),
                "defect_mean": float(np.mean(c_defect)),
            },
        })

    report = {
        "setting": "Q6 two-skeleton n=1: 64v/192e/240f, SU(2) Haar links",
        "conventions": "canonical a<b orientation; cyclic face order; "
                       "tree = edges with min<2^i; cycles based at v=0",
        "pi1_status": "trivial (GAP SimplifiedFpGroup -> 0 gens, "
                      "computations/q6_fundamental_group_presentation.g)",
        "cell_counts": list(c.cell_counts),
        "tree_edges": n_tree,
        "nontree_generators": len(nontree),
        "seeds": per_seed,
    }
    out = Path(__file__).resolve().parent.parent / "audits" / \
        "Q6_HOLONOMY_AUDIT.json"
    out.write_text(json.dumps(report, indent=2))
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    run()

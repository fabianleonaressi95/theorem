#!/usr/bin/env python3
"""T189: Jitterbug configuration path on the Q6 carrier.

T188 established Q6 = Q3_sign x Q3_rep with Aut(Q3) = Oh and showed
the relative curvature lives in the angular sector.  This audit asks
the kinematic question: does the Stachel/HEUREKA jitterbug path
M_O(t) -- 8 triangular panels on octahedron edges, cuboctahedron at
t=1/2, icosahedral positions at the golden-ratio values -- embed into
the Q6 carrier, and does the connection measure curvature along it?

Method:
  1. For each t in a grid, reconstruct(t) gives 12 joint points
     P(t) in R^3 (the shared panel vertices = polyhedron vertices).
  2. The RGS carrier X embeds the 64 Q6 vertices in R^3.  Center+scale
     both sets and solve the 12x64 assignment problem (Hungarian).
  3. Metrics per t:
       - assignment RMS distance (embedding distortion);
       - shell occupancy of the 12 matched vertices (v >> 3);
       - Q6 graph distance of the 24 polyhedron edges under the
         matching (edge distortion; Q6 is bipartite so triangles must
         frustrate -- we count the distance histogram);
       - stability of the matched set across t.
  4. Holonomy: for each of the 8 triangular faces, close the matched
     triple by Q6 geodesics (canonical BFS paths) and compute
       - U(1) abelian phase sum along the walk;
       - SU(2) bifocal-link product W_gamma (T183 convention),
         angle alpha = arccos(Re Tr W / 2) and nonabelian norm.
     Links are built ONCE on the base carrier; only the vertex
     selection changes with t.

Outputs audits/Q6_JITTERBUG_PATH.json.
"""
from __future__ import annotations

import json
import sys
from collections import Counter, deque
from pathlib import Path

import numpy as np
from scipy.optimize import linear_sum_assignment

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.audit_q6_discrete_cartan import (
    reconstruct_seed, q6_squares)
import scripts.audit_q6_spinor_relative_holonomy as T181
import scripts.audit_q6_spinorial_gauge_sensitivity as T182
from scripts.audit_vesica_jitterbug_stachel_reconstruction import (
    reconstruct as stachel_reconstruct)

I2 = np.eye(2, dtype=complex)

T_GRID = np.linspace(0.15, 0.85, 29)
SPECIAL_T = {
    "cuboctahedron": 0.5,
    "icosa_golden1": (3.0 - np.sqrt(5.0)) / 2.0,
    "icosa_golden2": (np.sqrt(5.0) - 1.0) / 2.0,
}


def jitterbug_data(t):
    """12 joint points + 24 polyhedron edges + 8 triangular faces."""
    rep = stachel_reconstruct(float(t))
    pts = np.array([j["point"] for j in rep["joints"]])
    # faces: group joints by incident face label
    face_joints = {}
    for ji, j in enumerate(rep["joints"]):
        for f in j["incident_faces"]:
            face_joints.setdefault(tuple(f), []).append(ji)
    faces = [tuple(sorted(v)) for v in face_joints.values()]
    assert len(faces) == 8 and all(len(f) == 3 for f in faces)
    edges = set()
    for f in faces:
        for a in range(3):
            for b in range(a + 1, 3):
                edges.add((min(f[a], f[b]), max(f[a], f[b])))
    return pts, sorted(edges), faces


def q6_graph():
    """Adjacency + all-pairs shortest paths + canonical paths."""
    adj = [set() for _ in range(64)]
    for v in range(64):
        for b in range(6):
            adj[v].add(v ^ (1 << b))
    # BFS from every node; parent pointers for canonical paths
    dist = np.full((64, 64), -1, dtype=int)
    parent = np.full((64, 64), -1, dtype=int)
    for s in range(64):
        dist[s, s] = 0
        dq = deque([s])
        while dq:
            u = dq.popleft()
            for w in sorted(adj[u]):
                if dist[s, w] < 0:
                    dist[s, w] = dist[s, u] + 1
                    parent[s, w] = u
                    dq.append(w)
    return adj, dist, parent


def canon_path(s, t, parent):
    """Vertex list s -> ... -> t via BFS parents (t side stored)."""
    # parent[s, w] = predecessor of w on shortest path from s
    path = [t]
    while path[-1] != s:
        path.append(int(parent[s, path[-1]]))
    return path[::-1]


def kabsch(P, Q):
    """Similarity transform (rot+uniform scale+trans) mapping Q onto P.

    P, Q are (n,3) correspondences.  Returns (R, s, t) with
    Q' = s * Q @ R.T + t approximating P (row convention).
    """
    Pc = P - P.mean(axis=0)
    Qc = Q - Q.mean(axis=0)
    H = Qc.T @ Pc
    U, _, Vt = np.linalg.svd(H)
    d = np.sign(np.linalg.det(Vt.T @ U.T))
    D = np.diag([1.0, 1.0, d])
    R = Vt.T @ D @ U.T
    # scale: s = <P, Q R^T>_F / |Q|^2  (with rotated Q)
    QR = Qc @ R.T
    s = float((Pc * QR).sum() / (Qc ** 2).sum())
    t = P.mean(axis=0) - s * (Q.mean(axis=0) @ R.T)
    return R, s, t


def icp_assign(P, X, iters=12):
    """Iterated closest-point assignment of 12 jitterbug points P onto
    the 64 carrier points X.  Returns (assign, rms, Xn) where Xn is the
    carrier in jitterbug coordinates after the final similarity."""
    # init: center+scale only
    Pc = P - P.mean(axis=0)
    Xc = X - X.mean(axis=0)
    rp = np.sqrt((Pc ** 2).sum() / len(Pc))
    rq = np.sqrt((Xc ** 2).sum() / len(Xc))
    s0 = rp / rq
    cur = X * s0 + (P.mean(axis=0) - s0 * X.mean(axis=0))
    assign = None
    for _ in range(iters):
        cost = np.linalg.norm(cur[None, :, :] - P[:, None, :], axis=2)
        ri, ci = linear_sum_assignment(cost)
        order = np.argsort(ri)
        assign = ci[order]
        # refit similarity X -> P on matched pairs
        R, s, t = kabsch(P, X[assign])
        cur = X @ (s * R.T) + t
    rms = float(np.sqrt(np.mean(
        np.linalg.norm(cur[assign] - P, axis=1) ** 2)))
    return assign, rms, cur


def u1_phase(v, w, phases):
    """Abelian phase increment for directed edge v->w (w=v^2^a)."""
    a = int(round(np.log2(v ^ w)))
    if (v >> a) & 1:
        return -phases[a, v ^ (1 << a)]   # bit1->bit0: -phi at bit0 end
    return phases[a, v]                  # bit0->bit1: +phi at bit0 end


def walk_holonomy(path, bifocal, phases):
    """Closed walk -> (U1 angle, SU2 angle, nonab norm)."""
    ang = 0.0
    W = I2.copy()
    for u, v in zip(path[:-1], path[1:]):
        ang += u1_phase(u, v, phases)
        W = W @ bifocal[(u, v)]
    tr2 = float(np.real(np.trace(W)) / 2.0)
    alpha = float(np.arccos(np.clip(tr2, -1.0, 1.0)))
    vec = np.array([-1j * np.trace(W @ T181.SX) / 2.0,
                    -1j * np.trace(W @ T181.SY) / 2.0,
                    -1j * np.trace(W @ T181.SZ) / 2.0]).real
    return float(ang), alpha, float(np.linalg.norm(vec))


def run():
    X, edges = reconstruct_seed()
    T181.edges_g, T181.edges_h, T181.edges_ax = (
        edges[:, 0], edges[:, 1], edges[:, 2])
    nv = len(X)
    phases = T181.link_phases()
    eidx, links3 = T181.oriented_edge_data(X, edges)
    up, um = T182.build_oriented_links(eidx, links3, phases,
                                       T181.edges_g, T181.edges_h,
                                       T181.edges_ax, nv)
    Q, _, _, _ = T181.coframe_frames(X)
    S = [T181.so3_to_su2(Q[i]) for i in range(nv)]
    bifocal = {(a, b): S[a] @ um[(a, b)] @ S[b].conj().T
               for (a, b) in um}

    adj, dist, parent = q6_graph()

    rows = []
    prev_assign = None
    assign_changes = []
    for t in T_GRID:
        pts, pedges, faces = jitterbug_data(t)
        assign, rms, Xn = icp_assign(pts, X)
        # edge distortion: Q6 distance of matched polyhedron edges
        ed = [int(dist[assign[a], assign[b]])
              for a, b in pedges]
        ed_hist = Counter(ed)
        # classify distance-2 edges by bit pair -> ss/sr/rr sector
        sector_hist = Counter()
        for a, b in pedges:
            va, vb = int(assign[a]), int(assign[b])
            d = va ^ vb
            if d and (d & (d - 1)) == 0:
                sector_hist["edge_q6"] += 1
            elif bin(d).count("1") == 2:
                bits = [i for i in range(6) if (d >> i) & 1]
                cls = ("ss" if all(i < 3 for i in bits)
                       else "rr" if all(i >= 3 for i in bits)
                       else "sr")
                sector_hist[cls] += 1
            else:
                sector_hist["far"] += 1
        shells = Counter(int(v) >> 3 for v in assign)
        # holonomy per triangular face
        u1s, alps, nonabs = [], [], []
        for f in faces:
            va, vb, vc = (int(assign[i]) for i in f)
            walk = (canon_path(va, vb, parent)
                    + canon_path(vb, vc, parent)[1:]
                    + canon_path(vc, va, parent)[1:])
            a1, al, nb = walk_holonomy(walk, bifocal, phases)
            u1s.append(a1)
            alps.append(al)
            nonabs.append(nb)
        # assignment stability vs previous t
        if prev_assign is not None:
            same = int(np.sum(prev_assign == assign))
            assign_changes.append(same)
        prev_assign = assign.copy()
        rows.append({
            "t": float(t), "assign": [int(v) for v in assign],
            "rms_dist": rms,
            "edge_dist_hist": {str(k): v for k, v in
                               sorted(ed_hist.items())},
            "edge_sector_hist": {k: sector_hist.get(k, 0)
                                 for k in ("edge_q6", "ss", "sr",
                                           "rr", "far")},
            "edge_dist_mean": float(np.mean(ed)),
            "shells": {str(k): v for k, v in sorted(shells.items())},
            "u1_abs_mean": float(np.mean(np.abs(u1s))),
            "su2_alpha_mean": float(np.mean(alps)),
            "su2_alpha_max": float(np.max(alps)),
            "nonab_mean": float(np.mean(nonabs)),
        })

    # aggregate vs special t
    special = {}
    for name, ts in SPECIAL_T.items():
        idx = int(np.argmin(np.abs(T_GRID - ts)))
        special[name] = {"t_grid": float(T_GRID[idx]),
                         **{k: rows[idx][k] for k in
                            ("rms_dist", "edge_dist_mean",
                             "u1_abs_mean", "su2_alpha_mean",
                             "su2_alpha_max", "nonab_mean")}}

    rms = np.array([r["rms_dist"] for r in rows])
    edm = np.array([r["edge_dist_mean"] for r in rows])
    a1m = np.array([r["u1_abs_mean"] for r in rows])
    sam = np.array([r["su2_alpha_mean"] for r in rows])

    out = {
        "construction": "T189 jitterbug path embedding + walk holonomy",
        "n_t": len(T_GRID), "t_range": [float(T_GRID[0]),
                                        float(T_GRID[-1])],
        "special_t": special,
        "correlations": {
            "rms_vs_t": float(np.corrcoef(T_GRID, rms)[0, 1]),
            "edge_dist_vs_rms": float(np.corrcoef(edm, rms)[0, 1]),
            "su2alpha_vs_rms": float(np.corrcoef(sam, rms)[0, 1]),
            "u1_vs_su2alpha": float(np.corrcoef(a1m, sam)[0, 1]),
        },
        "assign_stability_mean": float(np.mean(assign_changes))
        if assign_changes else None,
        "rows": rows,
    }
    path = Path(__file__).resolve().parent.parent / "audits" / \
        "Q6_JITTERBUG_PATH.json"
    path.write_text(json.dumps(out, indent=2))
    # compact print
    print(json.dumps({k: v for k, v in out.items() if k != "rows"},
                     indent=2))
    for r in rows[::4]:
        print(f"t={r['t']:.3f} rms={r['rms_dist']:.4f} "
              f"ed={r['edge_dist_mean']:.2f} "
              f"u1={r['u1_abs_mean']:.3f} "
              f"su2={r['su2_alpha_mean']:.3f}")


if __name__ == "__main__":
    run()

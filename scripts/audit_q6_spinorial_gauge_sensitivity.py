#!/usr/bin/env python3
"""T182: gauge sensitivity of the SU(2) relative holonomy on Q6.

Separates two mathematically different questions left open by T181:

  A. GAUGE COVARIANCE -- apply independent G_i in SU(2) to all
     spinorial data: links U_ij -> G_i U_ij G_j^dagger and vertex
     identifications S_i -> G_i S_i.  Recompute W_f and compare
     Tr(W_f)/2, angle alpha_f, non-Abelian norm against baseline.

  B. STABILIZER SENSITIVITY -- at the 16 coframe-degenerate vertices
     (eigenvalues [a,a,b], the polar caps), rotate the frame inside the
     degenerate SO(2) plane by independent angles alpha_i and lift to
     SU(2).  This changes the *choice of section* S_i, NOT a gauge
     transform of the connection.  Measure how much W_f moves.

  C. FACE-RESOLVED COMPARISON -- split the 240 faces into those
     touching >=1 degenerate vertex (132) and those not (108), and
     compare the distributions of deltas under experiment B.

Baseline = T181 canonical gauge (radial-projection alignment), kept
immutable for comparison.

Outputs audits/Q6_SPINORIAL_GAUGE_SENSITIVITY.json.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.audit_q6_discrete_cartan import (
    reconstruct_seed, spatial_coframes, q6_squares)
import scripts.audit_q6_spinor_relative_holonomy as T181

I2 = np.eye(2, dtype=complex)
SX, SY, SZ = T181.SX, T181.SY, T181.SZ


def haar_su2(rng):
    q = rng.normal(size=4)
    q /= np.linalg.norm(q)
    w, x, y, z = q
    return np.array([[w + 1j * z, y + 1j * x],
                     [-y + 1j * x, w - 1j * z]], dtype=complex)


def build_oriented_links(eidx, links3, phases, edges_g, edges_h,
                         edges_ax, nv):
    """Precompute oriented SU(2) sheet links for every directed edge."""
    up = {}
    um = {}
    for a in range(nv):
        for b in range(nv):
            if a == b:
                continue
            if (a, b) in eidx or (b, a) in eidx:
                up[(a, b)] = T181.su2_link(eidx, links3, phases,
                                           a, b, +1.0)
                um[(a, b)] = T181.su2_link(eidx, links3, phases,
                                           a, b, -1.0)
    return up, um


def face_holonomies(up, um, S, squares):
    """W_f = prod W_ij with W_ij = U+_ij S_j (U-_ij)^dag S_i^dag."""
    out = []
    for g, j, k, l in squares:
        g, j, k, l = int(g), int(j), int(k), int(l)
        Wf = I2.copy()
        for a, b in ((g, j), (j, k), (k, l), (l, g)):
            W_ij = (up[(a, b)] @ S[b] @ um[(a, b)].conj().T
                    @ S[a].conj().T)
            Wf = Wf @ W_ij
        out.append(Wf)
    return out


def face_invariants(Ws):
    rows = []
    for W in Ws:
        tr2 = float(np.real(np.trace(W)) / 2.0)
        alpha = float(np.arccos(np.clip(tr2, -1.0, 1.0)))
        vec = np.array([-1j * np.trace(W @ SX) / 2.0,
                        -1j * np.trace(W @ SY) / 2.0,
                        -1j * np.trace(W @ SZ) / 2.0]).real
        rows.append({
            "tr2": tr2,
            "alpha": alpha,
            "nonab": float(np.linalg.norm(vec)),
        })
    return rows


def degenerate_sites(E, tol=1e-8):
    deg = []
    for i in range(len(E)):
        lam = np.linalg.eigvalsh(E[i])
        if lam[1] - lam[0] < tol:
            deg.append(i)
    return deg


def rotate_degenerate_frames(Q, E, alphas):
    """Return Q' = Q with columns (0,1) rotated by alphas[i] inside the
    degenerate plane at each degenerate site i (alphas dict, default 0)."""
    Q2 = Q.copy()
    deg = degenerate_sites(E)
    for i in deg:
        a = alphas.get(i, 0.0)
        if abs(a) < 1e-15:
            continue
        ca, sa = np.cos(a), np.sin(a)
        e1, e2, e3 = Q[i][:, 0].copy(), Q[i][:, 1].copy(), Q[i][:, 2].copy()
        Q2[i] = np.column_stack([ca * e1 + sa * e2,
                                 -sa * e1 + ca * e2, e3])
        if np.linalg.det(Q2[i]) < 0:
            Q2[i][:, 0] *= -1.0
    return Q2, deg


def summarize(rows):
    a = np.array([r["alpha"] for r in rows])
    t = np.array([r["tr2"] for r in rows])
    n = np.array([r["nonab"] for r in rows])
    return {"alpha_mean": float(a.mean()), "alpha_std": float(a.std()),
            "alpha_min": float(a.min()), "alpha_max": float(a.max()),
            "tr2_mean": float(t.mean()), "tr2_std": float(t.std()),
            "nonab_mean": float(n.mean()), "nonab_std": float(n.std())}


def deltas_vs_base(rows, base):
    da = np.array([abs(r["alpha"] - b["alpha"]) for r, b in zip(rows, base)])
    dt = np.array([abs(r["tr2"] - b["tr2"]) for r, b in zip(rows, base)])
    dn = np.array([abs(r["nonab"] - b["nonab"]) for r, b in zip(rows, base)])
    return {"dalpha_max": float(da.max()), "dalpha_mean": float(da.mean()),
            "dtr2_max": float(dt.max()), "dtr2_mean": float(dt.mean()),
            "dnonab_max": float(dn.max()), "dnonab_mean": float(dn.mean())}


def run():
    X, edges = reconstruct_seed()
    T181.edges_g, T181.edges_h, T181.edges_ax = (
        edges[:, 0], edges[:, 1], edges[:, 2])
    nv = len(X)

    E = spatial_coframes(X)
    Q, _, _, _ = T181.coframe_frames(X)
    deg = degenerate_sites(E)
    squares = [tuple(int(t) for t in s) for s in q6_squares()]

    # which faces touch a degenerate vertex
    degset = set(deg)
    face_touches = [any(v in degset for v in sq) for sq in squares]

    eidx, links3 = T181.oriented_edge_data(X, edges)
    phases = T181.link_phases()
    up, um = build_oriented_links(eidx, links3, phases,
                                  T181.edges_g, T181.edges_h,
                                  T181.edges_ax, nv)

    S_base = [T181.so3_to_su2(Q[i]) for i in range(nv)]

    # ---------- baseline ----------
    W_base = face_holonomies(up, um, S_base, squares)
    base_rows = face_invariants(W_base)
    base_summary = summarize(base_rows)

    results = {"baseline": {"summary": base_summary,
                            "n_degenerate_sites": len(deg),
                            "degenerate_sites": deg,
                            "faces_touching_degenerate":
                                int(sum(face_touches))}}

    # ---------- A. gauge covariance ----------
    rng = np.random.default_rng(182)
    G = [haar_su2(rng) for _ in range(nv)]
    up_g = {(a, b): G[a] @ U @ G[b].conj().T
            for (a, b), U in up.items()}
    um_g = {(a, b): G[a] @ U @ G[b].conj().T
            for (a, b), U in um.items()}
    S_g = [G[i] @ S_base[i] for i in range(nv)]
    rows_g = face_invariants(face_holonomies(up_g, um_g, S_g, squares))
    results["gauge_random_SU2"] = {
        "summary": summarize(rows_g),
        "delta_vs_base": deltas_vs_base(rows_g, base_rows)}

    # also pure S-only gauge (links fixed, S_i -> G_i S_i): W_ij picks up
    # G_i on the left only -> NOT expected invariant; measures whether
    # S alone carries the covariance.
    rows_sg = face_invariants(face_holonomies(up, um, S_g, squares))
    results["S_only_transform"] = {
        "summary": summarize(rows_sg),
        "delta_vs_base": deltas_vs_base(rows_sg, base_rows)}

    # ---------- B. stabilizer sensitivity ----------
    configs = []
    # deterministic patterns
    patterns = {
        "all_pi/2": {i: np.pi / 2 for i in deg},
        "all_pi": {i: np.pi for i in deg},
        "alt_pm_pi/3": {i: (np.pi / 3 if k % 2 else -np.pi / 3)
                        for k, i in enumerate(deg)},
        "first4_pi/2": {i: np.pi / 2 for i in deg[:4]},
        "polar63_only": {63: np.pi / 2},
        "polar0_only": {0: np.pi / 2},
    }
    for name, al in patterns.items():
        configs.append((name, al))
    # random seeds
    for seed in (1, 2, 3):
        r = np.random.default_rng(seed)
        configs.append((f"random_seed{seed}",
                        {i: float(r.uniform(-np.pi, np.pi)) for i in deg}))

    stab_results = []
    for name, alphas in configs:
        Qp, _ = rotate_degenerate_frames(Q, E, alphas)
        S_p = [T181.so3_to_su2(Qp[i]) for i in range(nv)]
        rows_p = face_invariants(face_holonomies(up, um, S_p, squares))
        d = deltas_vs_base(rows_p, base_rows)
        # split deltas by face class
        dt = np.array([abs(rp["alpha"] - rb["alpha"])
                       for rp, rb in zip(rows_p, base_rows)])
        touch = np.array(face_touches)
        stab_results.append({
            "config": name,
            "summary": summarize(rows_p),
            "delta_vs_base": d,
            "dalpha_max_touching": float(dt[touch].max()),
            "dalpha_max_untouched": float(dt[~touch].max()),
            "dalpha_mean_touching": float(dt[touch].mean()),
            "dalpha_mean_untouched": float(dt[~touch].mean()),
        })
    results["stabilizer"] = stab_results

    out = Path(__file__).resolve().parent.parent / "audits" / \
        "Q6_SPINORIAL_GAUGE_SENSITIVITY.json"
    out.write_text(json.dumps(results, indent=2))
    print(json.dumps(results, indent=2)[:6000])


if __name__ == "__main__":
    run()

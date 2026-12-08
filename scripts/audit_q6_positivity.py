#!/usr/bin/env python3
"""T200: positivity, quadratic forms, spectral structure of Q6.

Point 5 of the structural program.  Four exact computations:

  1. Graph Laplacian spectrum + Dirichlet form E(f) = sum_edges
     (f_u - f_v)^2 : PSD certificate, Poincare constant = gap.
  2. Dirichlet energy RESTRICTED to each ANOVA sector
     (00,10,01,11): is positivity sector-wise?
  3. Ollivier-Ricci curvature kappa(x,y) = 1 - W1(m_x,m_y) on all
     192 edges, exact LP via scipy.optimize.linprog.
  4. Discrete Bonnet-Myers: if min kappa > 0 then
     diam <= 2/kappa; compare with actual diameter (BFS).

Outputs audits/Q6_POSITIVITY.json.
"""
from __future__ import annotations

import json
import sys
from collections import deque
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import scripts.audit_q6_discrete_cartan as DC


def build_graph(X, edges):
    """Q6 graph = Hamming-1 graph on 6-bit hexagrams: 192 edges
    supplied by reconstruct_seed (each vertex degree 6)."""
    n = len(X)
    adj = [set() for _ in range(n)]
    E = []
    for g, h, _axis in edges:
        g, h = int(g), int(h)
        adj[g].add(h)
        adj[h].add(g)
        E.append((g, h))
    return E, adj, 1.0  # combinatorial edge length


def laplacian_spectrum(n, edges):
    L = np.zeros((n, n))
    for i, j in edges:
        L[i, i] += 1
        L[j, j] += 1
        L[i, j] -= 1
        L[j, i] -= 1
    w = np.linalg.eigvalsh(L)
    return w, L


def anova_basis():
    """Orthonormal-ish basis masks for sectors on 64 = 8x8 grid.

    Returns list of (name, list_of_basis_vectors) using simple
    Helmert contrasts on rep and sign axes plus the product."""
    rep = np.repeat(np.arange(8), 8)
    sign = np.tile(np.arange(8), 8)
    sectors = {}
    # V10: rep contrasts (7-dim) embedded as f(k)
    B10 = []
    for k in range(1, 8):
        f = np.zeros(64)
        f[rep == k] = 1.0
        f[rep == 0] = -1.0 / 7.0
        B10.append(f)
    # V01: sign contrasts (7-dim) embedded as f(s)
    B01 = []
    for s in range(1, 8):
        f = np.zeros(64)
        f[sign == s] = 1.0
        f[sign == 0] = -1.0 / 7.0
        B01.append(f)
    # V11: product contrasts (49-dim): rep contrast x sign contrast
    B11 = []
    rk = []
    for k in range(1, 8):
        v = np.zeros(8)
        v[k] = 1.0
        v[0] = -1.0 / 7.0
        rk.append(v)
    sk = []
    for s in range(1, 8):
        v = np.zeros(8)
        v[s] = 1.0
        v[0] = -1.0 / 7.0
        sk.append(v)
    for a in range(7):
        for b in range(7):
            C = np.outer(rk[a], sk[b])
            f = C[rep, sign]
            B11.append(f)
    return {"00": [np.ones(64)], "10": B10, "01": B01,
            "11": B11}


def sector_dirichlet(eigvecs_L, basis):
    """Min/max of f^T L f over unit vectors in span(basis)."""
    B = np.column_stack(basis)
    B, _ = np.linalg.qr(B)
    M = B.T @ eigvecs_L @ B
    w = np.linalg.eigvalsh(M)
    return float(w.min()), float(w.max()), len(basis)


def bfs_diameter(adj):
    n = len(adj)
    diam = 0
    for s in range(n):
        dist = [-1] * n
        dist[s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if dist[v] < 0:
                    dist[v] = dist[u] + 1
                    q.append(v)
        diam = max(diam, max(dist))
    return diam


def ollivier_curvature(adj, edges):
    """kappa(x,y) = 1 - W1(m_x, m_y)/d, m = uniform on closed
    neighborhood N[v].  Exact LP per edge."""
    n = len(adj)
    # all-pairs distances
    D = np.full((n, n), -1)
    for s in range(n):
        dist = {s: 0}
        q = deque([s])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if v not in dist:
                    dist[v] = dist[u] + 1
                    q.append(v)
        for v, d in dist.items():
            D[s, v] = d
    kappas = []
    for x, y in edges:
        Nx = sorted(adj[x] | {x})
        Ny = sorted(adj[y] | {y})
        px = np.full(len(Nx), 1.0 / len(Nx))
        py = np.full(len(Ny), 1.0 / len(Ny))
        # variables: transport plan T[i,j] on Nx x Ny
        c = np.array([[D[Nx[i], Ny[j]] for j in range(len(Ny))]
                      for i in range(len(Nx))]).ravel()
        A_eq = []
        b_eq = []
        for i in range(len(Nx)):
            row = np.zeros(len(Nx) * len(Ny))
            row[i * len(Ny):(i + 1) * len(Ny)] = 1.0
            A_eq.append(row)
            b_eq.append(px[i])
        for j in range(len(Ny)):
            row = np.zeros(len(Nx) * len(Ny))
            row[j::len(Ny)] = 1.0
            A_eq.append(row)
            b_eq.append(py[j])
        res = linprog(c, A_eq=np.array(A_eq), b_eq=np.array(b_eq),
                      bounds=(0, None), method="highs")
        w1 = res.fun if res.success else np.nan
        kappas.append(1.0 - w1 / D[x, y])
    return np.array(kappas)


def run():
    X, seed_edges = DC.reconstruct_seed()
    edges, adj, dmin = build_graph(X, seed_edges)
    n = len(X)

    w, L = laplacian_spectrum(n, edges)
    deg = np.array([len(a) for a in adj])

    basis = anova_basis()
    sec = {}
    for name, B in basis.items():
        mn, mx, dim = sector_dirichlet(L, B)
        sec[name] = {"dim": dim, "min_eig": mn, "max_eig": mx,
                     "psd": mn > -1e-9}

    diam = bfs_diameter(adj)
    kap = ollivier_curvature(adj, edges)

    out = {
        "n_vertices": n,
        "n_edges": len(edges),
        "edge_length": float(dmin),
        "degree": {"min": int(deg.min()), "max": int(deg.max()),
                   "uniform": bool((deg == deg[0]).all())},
        "laplacian_spectrum": {
            "min": float(w[0]), "lambda2_gap": float(w[1]),
            "max": float(w[-1]),
            "distinct": sorted(set(np.round(w, 8).tolist()))},
        "dirichlet_form": {
            "definition": "E(f)=sum_edges (f_u-f_v)^2 = f^T L f",
            "psd": bool(w[0] >= -1e-9),
            "poincare_constant": float(w[1]),
            "kernel_dim": int(np.sum(w < 1e-9))},
        "sector_dirichlet": sec,
        "diameter": diam,
        "ollivier_ricci": {
            "edges": len(kap),
            "min": float(np.nanmin(kap)),
            "max": float(np.nanmax(kap)),
            "mean": float(np.nanmean(kap)),
            "all_positive": bool(np.nanmin(kap) > 0),
            "nan_count": int(np.isnan(kap).sum())},
        "bonnet_myers": {
            "bound_if_kappa_min_pos":
                float(2.0 / np.nanmin(kap)) if np.nanmin(kap) > 0
                else None,
            "actual_diameter": diam,
            "consistent": bool(
                np.nanmin(kap) <= 0 or
                diam <= 2.0 / np.nanmin(kap) + 1e-9)},
    }
    path = Path(__file__).resolve().parent.parent / "audits" / \
        "Q6_POSITIVITY.json"
    path.write_text(json.dumps(out, indent=2))
    print(json.dumps(out, indent=2)[:6000])


if __name__ == "__main__":
    run()

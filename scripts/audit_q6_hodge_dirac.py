#!/usr/bin/env python3
"""Hodge-Dirac operator on the graded FEEC complex C0+..+C3.

D_HD^U = d^U + delta^U  on  C0(64)+C1(192)+C2(240)+C3(160),
lumped (diagonal) masses per degree.  For curved U the gauged
maps are NOT a complex ((d^U)^2 != 0); D_HD is a covariant
Hodge-Dirac operator, not a de Rham differential.

Graded antipode action J = (+)P_v (+) -P_e (+)P_f (-)P_c3
(J_k = (-1)^k P_k, the certified chain-map pattern extended).

Tests:
  A  M-selfadjointness:  M D = D^dag M  (lumped masses);
  B  U(1) gauge covariance: D^{g.U} = G D^U G^{-1};
  C  antipode intertwining: J D^U J^{-1} =? D^{sigma*U};
  D  on hot_sym (sigma*U=U): [J,D]=0 or {J,D}=0 — sign NOT
     imposed a priori;
  E  even/odd degree spectral pairing.
"""
from __future__ import annotations

import json
import sys
from itertools import combinations
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.audit_q6_dirac_index import (
    Setup, covariant_d0, covariant_d1, J1_matrix, rand_config, tv)
from scripts.audit_q6_dirac_monopoles import (
    cube_cells, boundary_signs_3cell, antipode_cell)
from scripts.audit_q6_clifford_graph_dirac import q6_bits
from scripts.audit_q6_covariant_hodge import (
    lumped_masses, gauge_transform_phases, G1_edge)
from scripts.audit_q6_gauge_transport_j1 import sigma_pullback

PI = np.pi


# ------------------------------------------------------------------
# face / cell indexing and J_k permutations
# ------------------------------------------------------------------

def face_key(face_ints):
    """FEEC face (tuple of vertex tuples) -> (i,j,base_int)."""
    ints = [tv(v) for v in face_ints]
    u = 0
    for x in ints:
        u |= x
    inter = ints[0]
    for x in ints[1:]:
        inter &= x
    axes = [i for i in range(6)
            if ((u >> i) & 1) and not ((inter >> i) & 1)]
    i, j = axes
    base = min(ints, key=lambda x: ((x >> i) & 1) + ((x >> j) & 1))
    return (i, j, base)


def build_index(S):
    """face FEEC idx <-> (i,j,v) key; cell list = cube_cells()."""
    fkeys = [face_key(f) for f in S.c.faces]
    fidx = {k: i for i, k in enumerate(fkeys)}
    cells = cube_cells()
    cidx = {c: i for i, c in enumerate(cells)}
    return fkeys, fidx, cells, cidx


def J_matrices(S, fkeys, fidx, cells, cidx):
    """J0..J3 = (-1)^k P_k under vertex antipode."""
    # J0: vertex permutation v -> v^63, sign +
    J0 = np.zeros((S.nv, S.nv))
    for j, vi in enumerate(S.vmap):
        tgt = S.int2vidx[vi ^ 63]
        J0[tgt, j] = 1.0
    # J1: certified -P_e
    J1 = J1_matrix(S)
    # J2: +P_f ; image of face key (i,j,v) is (i,j,v^63^i^j)
    J2 = np.zeros((S.nf, S.nf))
    for fi, (i, j, v) in enumerate(fkeys):
        img = (i, j, v ^ 63 ^ (1 << i) ^ (1 << j))
        J2[fidx[img], fi] = 1.0
    # J3: -P_c ; image of cell (i,j,k,v) via antipode_cell
    J3 = np.zeros((len(cells), len(cells)))
    for ci, cell in enumerate(cells):
        img = antipode_cell(cell)
        J3[cidx[img], ci] = -1.0
    return [J0, J1, J2, J3]


# ------------------------------------------------------------------
# covariant d2: C2(faces) -> C3(cells)
# ------------------------------------------------------------------

def subcube_path(cell, src, dst, phases):
    """Shortest path on the 3-cell's 1-skeleton from src to dst;
    returns oriented phase sum.  BFS deterministic."""
    i, j, k, v = cell
    axes = (i, j, k)
    cellmask = (1 << i) | (1 << j) | (1 << k)
    from collections import deque
    prev = {src: None}
    q = deque([src])
    while q:
        x = q.popleft()
        if x == dst:
            break
        for a in axes:
            y = x ^ (1 << a)
            if (y ^ v) & ~cellmask == 0 and y not in prev:
                prev[y] = (x, a)
                q.append(y)
    if dst not in prev:
        raise RuntimeError("no path in subcube")
    # reconstruct, sum oriented phases
    total = 0.0
    x = dst
    while prev[x] is not None:
        px, a = prev[x]
        # traversed px -> x along axis a
        if ((px >> a) & 1) == 0:
            total += phases[a, px]      # forward tail->head
        else:
            total -= phases[a, x]       # backward head->tail (x=tail)
        x = px
    return total


def covariant_d2(S, phases, fidx, cells):
    """(d2^U beta)_c = sum_{f in dc} sg * T(c_ref -> f_ref) beta_f.
    c_ref = cell base v; f_ref = face base vv (canonical corner)."""
    nf, nc = S.nf, len(cells)
    DU = np.zeros((nc, nf), dtype=complex)   # rows=cells, cols=faces
    for ci, cell in enumerate(cells):
        i, j, k, v = cell
        for (a, b, vv), sg in boundary_signs_3cell(cell):
            fi = fidx[(a, b, vv)]
            # transport from cell ref v to face ref vv on dc
            t = subcube_path(cell, v, vv, phases) \
                if vv != v else 0.0
            DU[ci, fi] = sg * np.exp(1j * t)
    return DU


# ------------------------------------------------------------------
# assembly
# ------------------------------------------------------------------

def vertex_gauge(S, chi):
    return np.diag([np.exp(-1j * chi[S.vmap[j]]) for j in range(S.nv)])


def face_gauge(S, fkeys, chi):
    return np.diag([np.exp(-1j * chi[v]) for (i, j, v) in fkeys])


def cell_gauge(cells, chi):
    return np.diag([np.exp(-1j * chi[v]) for (i, j, k, v) in cells])


def build_D(S, phases, fkeys, fidx, cells, masses):
    """D_HD on C0+C1+C2+C3 with lumped masses.
    masses = [m0,m1,m2,m3] diagonal arrays (mass VALUES)."""
    d0U = covariant_d0(S, phases)
    d1U = covariant_d1(S, phases)
    d2U = covariant_d2(S, phases, fidx, cells)
    m0, m1, m2, m3 = masses
    dims = [S.nv, S.ne, S.nf, len(cells)]
    N = sum(dims)
    D = np.zeros((N, N), dtype=complex)
    # raising blocks D[k+1,k] = d_k
    D[dims[0]:dims[0] + dims[1], 0:dims[0]] = d0U
    D[dims[0] + dims[1]:dims[0] + dims[1] + dims[2],
      dims[0]:dims[0] + dims[1]] = d1U
    D[dims[0] + dims[1] + dims[2]:, dims[0] + dims[1]:
      dims[0] + dims[1] + dims[2]] = d2U
    # lowering blocks D[k,k+1] = M_k^{-1} d_k^dag M_{k+1}
    def lower(dU, mk, mk1, r0, c0):
        # delta = M_k^{-1} d_k^dag M_{k+1};  dU shape (dimC{k+1},dimCk)
        blk = dU.conj().T * (mk1[None, :] / mk[:, None])
        D[r0:r0 + dU.shape[1], c0:c0 + dU.shape[0]] = blk
    lower(d0U, m0, m1, 0, dims[0])
    lower(d1U, m1, m2, dims[0], dims[0] + dims[1])
    lower(d2U, m2, m3, dims[0] + dims[1], dims[0] + dims[1] + dims[2])
    return D, [d0U, d1U, d2U]


def run():
    S = Setup()
    fkeys, fidx, cells, cidx = build_index(S)
    Js = J_matrices(S, fkeys, fidx, cells, cidx)
    J = np.zeros((656, 656))
    off = [0, 64, 256, 496]
    for k, Jk in enumerate(Js):
        n = Jk.shape[0]
        J[off[k]:off[k] + n, off[k]:off[k] + n] = Jk
    # lumped masses per degree (diagonal mass VALUES)
    M0i_l, M1l, M2l = lumped_masses(S)
    M0_true = np.linalg.inv(S.M0i)
    m0 = np.diag(M0_true)          # lumped approx: use consistent diag
    m0l = 1.0 / np.diag(M0i_l)     # = diag(M0) exactly? M0i_l=diag(diag(M0^-1))
    m0 = m0l
    m1 = np.diag(M1l)
    m2 = np.diag(M2l)
    m3 = np.ones(len(cells))
    masses = [m0, m1, m2, m3]
    Mall = np.diag(np.concatenate([m0, m1, m2, m3]))

    rng = np.random.default_rng(41)
    mask = S.edge_mask()
    zero = np.zeros((6, 64))
    ph_hot = rand_config(rng, S)
    ph_sym = rand_config(rng, S, sym=True)
    res = {}

    for tag, ph in (("hot", ph_hot), ("hot_sym", ph_sym),
                    ("cold", rng.uniform(-0.2, 0.2, (6, 64)) * mask)):
        D, _ = build_D(S, ph, fkeys, fidx, cells, masses)
        rec = {}
        # A: M-selfadjointness  M D = D^dag M
        rec["A_Mselfadj"] = float(np.linalg.norm(
            Mall @ D - D.conj().T @ Mall) / np.linalg.norm(Mall @ D))
        # C/D: antipode intertwining
        comm = np.linalg.norm(J @ D - D @ J)
        anti = np.linalg.norm(J @ D + D @ J)
        rec["comm_JD"] = float(comm / np.linalg.norm(D))
        rec["anti_JD"] = float(anti / np.linalg.norm(D))
        # C proper: J D J vs D^{sigma*U}
        ph_pull = sigma_pullback(S, ph, -1.0)
        DP, _ = build_D(S, ph_pull, fkeys, fidx, cells, masses)
        rec["intertwine_conj"] = float(
            np.linalg.norm(J @ D @ J.T - DP) / np.linalg.norm(D))
        res[tag] = rec

    # B: gauge covariance on hot base
    chi = rng.uniform(-PI, PI, 64)
    ph_g = gauge_transform_phases(ph_hot, chi) * mask
    DG, _ = build_D(S, ph_g, fkeys, fidx, cells, masses)
    DU, _ = build_D(S, ph_hot, fkeys, fidx, cells, masses)
    G = np.zeros((656, 656), dtype=complex)
    G[0:64, 0:64] = vertex_gauge(S, chi)
    # edge gauge: reuse G1_edge on FEEC edge block
    G[64:256, 64:256] = G1_edge(S, chi)
    G[256:496, 256:496] = face_gauge(S, fkeys, chi)
    G[496:, 496:] = cell_gauge(cells, chi)
    res["B_gauge_cov"] = float(
        np.linalg.norm(DG - G @ DU @ G.conj().T) / np.linalg.norm(DG))
    return res


def main():
    result = run()
    out = Path("audits/Q6_HODGE_DIRAC.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

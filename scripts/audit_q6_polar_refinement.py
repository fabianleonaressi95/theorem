#!/usr/bin/env python3
"""Persistence test: does W* = polar cap survive mesh refinement?

Refined cubical 6-cube, level m (n=2^m subdivisions/axis).
Connection model (first convention, flagged as a choice):
  - fine edges lying on a coarse edge inherit phase U_e/n
    (n segments compose to the coarse link phase);
  - interior fine edges are flat (phase 0): curvature is
    concentrated on the coarse 1-skeleton, all coarse
    plaquette holonomies preserved exactly.

Operators: covariant_d0/d1 corner-path convention identical
to the certified Q6 operators, on the fine 2-skeleton.
F_m = D1 D0  (nf x nv).  Tests:
  - flat nilpotence of the fine complex at U=0 phases
  - dim ker F_m(U) for random coarse U
  - distance of ker F_m to span(P_m W*) via principal angles
"""
import json
import sys
from itertools import product
from pathlib import Path

import numpy as np
from scipy.linalg import svd
from scipy.sparse import coo_matrix, csr_matrix

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

DIM = 6


def fine_vertices(n):
    return list(product(range(n + 1), repeat=DIM))


def build_skeleton(n):
    """Return dicts: vlist, vidx; edges (a, w) w_a<n -> ei;
    faces (a,b,w) a<b, w_a<n,w_b<n -> fi.  Grid coords."""
    V = fine_vertices(n)
    vidx = {v: i for i, v in enumerate(V)}
    edges = []   # (axis, lower vertex tuple)
    eidx = {}
    for a in range(DIM):
        for w in V:
            if w[a] < n:
                eidx[(a, w)] = len(edges)
                edges.append((a, w))
    faces = []
    fidx = {}
    for a in range(DIM):
        for b in range(a + 1, DIM):
            for w in V:
                if w[a] < n and w[b] < n:
                    fidx[(a, b, w)] = len(faces)
                    faces.append((a, b, w))
    return V, vidx, edges, eidx, faces, fidx


def coarse_link(ph, n, a, w):
    """Coarse edge containing fine edge (a,w->w+e_a):
    requires all other coords of w in {0,n}.  Returns coarse
    link phase angle or None if interior."""
    bits = []
    for c in range(DIM):
        if c == a:
            continue
        if w[c] == 0:
            bits.append(0)
        elif w[c] == n:
            bits.append(1)
        else:
            return None
    # coarse vertex int: bit a=0 (canonical tail), others=bits
    v = 0
    bi = 0
    for c in range(DIM):
        if c == a:
            continue
        if bits[bi]:
            v |= 1 << c
        bi += 1
    # phase index: phases[ax, tl] with tl = vertex int
    return ph[a, v]


def build_gauged(n, ph):
    """ph: (6,64) coarse link phases (radians).  Returns
    D0 (ne x nv), D1 (nf x ne) complex."""
    V, vidx, edges, eidx, faces, fidx = build_skeleton(n)
    nv, ne, nf = len(V), len(edges), len(faces)
    # fine link phase per edge
    feph = np.zeros(ne)
    for ei, (a, w) in enumerate(edges):
        cph = coarse_link(ph, n, a, w)
        feph[ei] = 0.0 if cph is None else cph / n
    # D0[e,v] = exp(i ph) at head, -1 at tail  (axis-aligned)
    rows, cols, dat = [], [], []
    for ei, (a, w) in enumerate(edges):
        w2 = list(w); w2[a] += 1; w2 = tuple(w2)
        vh, vt = vidx[w2], vidx[w]
        rows += [ei, ei]; cols += [vh, vt]
        dat += [np.exp(1j * feph[ei]), -1.0 + 0j]
    D0 = coo_matrix((dat, (rows, cols)),
                    shape=(ne, nv)).tocsr()
    # D1[f,e]: face (a,b,w): cycle V0=w,V1=w+ea,V2=w+ea+eb,
    # V3=w+eb.  edges: e0 V0->V1 (a fwd), e1 V1->V2 (b fwd),
    # e2 V2->V3 (a bwd), e3 V3->V0 (b bwd).
    # transport to canonical tail along boundary from V0.
    # canonical edge (axis, lower vertex): e0 tail=V0; e1
    # tail=V1; e2 canonical tail=V3 (a-coord smaller); e3
    # canonical tail=V0 (b-coord smaller).
    rows, cols, dat = [], [], []
    for fi, (a, b, w) in enumerate(faces):
        V0 = w
        V1 = list(w); V1[a] += 1; V1 = tuple(V1)
        V2 = list(V1); V2[b] += 1; V2 = tuple(V2)
        V3 = list(w); V3[b] += 1; V3 = tuple(V3)
        # edge keys (axis, lower-corner vertex)
        e0 = eidx[(a, V0)]
        e1 = eidx[(b, V1)]
        # e2: axis a between V3(a=w_a) and V2(a=w_a+1): lower=V3
        e2 = eidx[(a, V3)]
        # e3: axis b between V0(b=w_b) and V3(b=w_b+1): lower=V0
        e3 = eidx[(b, V0)]
        # oriented traversal phases along V0->V1->V2->V3->V0:
        # seg phases: s01=e0 fwd, s12=e1 fwd, s23=e2 bwd (V2->V3
        # decreasing a => conj), s30=e3 bwd (V3->V0 decreasing b)
        g = [np.exp(1j * feph[x]) for x in (e0, e1, e2, e3)]
        # transport to canonical tail:
        # e0 tail V0: T=1 ; sign +
        # e1 tail V1: T=g0 ; sign +
        # e2 tail V3: path V0->V1->V2->V3 = g0*g1*conj(g2); sign -
        # e3 tail V0: T=1 ; sign -
        entries = [(e0, 1.0 + 0j, +1),
                   (e1, g[0], +1),
                   (e2, g[0] * g[1] * np.conj(g[2]), -1),
                   (e3, 1.0 + 0j, -1)]
        for ei, t, s in entries:
            rows.append(fi); cols.append(ei); dat.append(s * t)
    D1 = coo_matrix((dat, (rows, cols)),
                    shape=(nf, ne)).tocsr()
    return D0, D1, V, vidx, edges, faces


def prolongation(n):
    """Q1 prolongation: fine vertex -> 64 coarse corners."""
    V = fine_vertices(n)
    P = np.zeros((len(V), 64))
    for r, w in enumerate(V):
        x = [c / n for c in w]
        for v in range(64):
            wt = 1.0
            for a in range(DIM):
                bit = (v >> a) & 1
                wt *= x[a] if bit else (1.0 - x[a])
            P[r, v] = wt
    return P, V


def main():
    m = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    n = 2 ** m
    out = {"level": m, "n": n}
    # random coarse phases
    rng = np.random.default_rng(42)
    ph = rng.uniform(-np.pi, np.pi, (6, 64)) * \
        __import__("scripts.audit_q6_hodge_dirac",
                   fromlist=["Setup"]).Setup().edge_mask()
    D0, D1, V, vidx, edges, faces = build_gauged(n, ph)
    nv, ne, nf = len(V), len(edges), len(faces)
    out.update(nv=nv, ne=ne, nf=nf)
    # flat check: zero phases -> d1 d0 = 0 ?
    D0f, D1f, *_ = build_gauged(n, np.zeros((6, 64)))
    Ff = (D1f @ D0f).toarray()
    out["flat_d1d0_norm"] = float(np.linalg.norm(Ff))
    # gauged F
    F = (D1 @ D0).toarray()
    out["F_norm"] = float(np.linalg.norm(F))
    # numerical rank/kernel of F (nf x nv)
    U, s, Vh = np.linalg.svd(F, full_matrices=False)
    tol = 1e-8 * s[0]
    rk = int(np.sum(s > tol))
    kdim = nv - rk
    out["rank_F"] = rk
    out["dim_ker_F"] = kdim
    # kernel basis
    K = Vh[rk:].conj().T          # nv x kdim
    # prolongation of W*
    P, Vf = prolongation(n)
    vidx2int = None
    # coarse cap vertices: weight>=5 -> columns of P
    cap_cols = [v for v in range(64) if bin(v).count("1") >= 5]
    PW = P[:, cap_cols]           # nv x 7
    # orthonormalize PW
    Qw, _ = np.linalg.qr(PW)
    # distance: component of ker basis outside span(Qw)
    if kdim:
        resid = K - Qw @ (Qw.conj().T @ K)
        out["ker_escape_Frob"] = float(np.linalg.norm(resid))
        out["ker_capture_frac"] = float(
            1 - np.linalg.norm(resid) ** 2
            / max(np.linalg.norm(K) ** 2, 1e-30))
    Path(f"audits/Q6_POLAR_REFINEMENT_m{m}.json").write_text(
        json.dumps(out, indent=2) + "\n")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()

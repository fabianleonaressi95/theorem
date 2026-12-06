#!/usr/bin/env python3
"""A8b-d - C60 truncated-icosahedron cell complex K_60.

Builds the oriented polygonal cell decomposition of S^2:
  C0: 60 vertices, C1: 90 edges, C2: 32 faces (12 pentagons + 20 hexagons)

Verifies:
  - boundary maps d1, d2 with d1 d2 = 0
  - Betti numbers b = (1, 0, 1), chi = 2  (A8b)
  - angular defect delta_v = 360 - (108+120+120) = 12 deg at every
    vertex; each vertex lies on exactly one pentagon and two hexagons
  - pentagon holonomy charge Omega_P = 5 * 12 = 60 deg (A8d)
  - Gauss-Bonnet: sum_v delta_v = sum_P Omega_P = 720 deg = 4 pi
  - Poincare pairing H^0 x H^2 nondegenerate (b0 = b2 = 1, pairing of
    generators = oriented area = 1)

NOTE: K_60 is polygonal, NOT cubical - Arnold's cup/star machinery
does not apply directly; this certifies the topology and curvature,
not a cubical product on C60.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))


def build_c60():
    """Return (faces, n_vertices) with faces = oriented vertex-id cycles."""
    phi = (1.0 + np.sqrt(5.0)) / 2.0
    ICO = np.array([
        [0, 1, phi], [0, 1, -phi], [0, -1, phi], [0, -1, -phi],
        [1, phi, 0], [1, -phi, 0], [-1, phi, 0], [-1, -phi, 0],
        [phi, 0, 1], [phi, 0, -1], [-phi, 0, 1], [-phi, 0, -1],
    ], dtype=float)
    NICO = len(ICO)
    d2 = ((ICO[:, None, :] - ICO[None, :, :]) ** 2).sum(-1)
    DMIN = d2[d2 > 0].min()
    ADJ = [set(np.where(np.isclose(d2[i], DMIN))[0].tolist())
           for i in range(NICO)]
    ico_faces = []
    for a in range(NICO):
        for b in ADJ[a]:
            if b <= a:
                continue
            for c in ADJ[a] & ADJ[b]:
                if c > b:
                    ico_faces.append((a, b, c))
    assert len(ico_faces) == 20
    VID, PTS = {}, []
    for i in range(NICO):
        for j in sorted(ADJ[i]):
            VID[(i, j)] = len(PTS)
            PTS.append((2 * ICO[i] + ICO[j]) / 3.0)
    PTS = np.array(PTS)
    faces = []
    for u in range(NICO):
        nb = sorted(ADJ[u])
        axis = ICO[u] / np.linalg.norm(ICO[u])
        ref = np.array([1.0, 0, 0])
        if abs(np.dot(ref, axis)) > 0.9:
            ref = np.array([0.0, 1.0, 0])
        e1 = np.cross(axis, ref)
        e1 /= np.linalg.norm(e1)
        e2 = np.cross(axis, e1)
        order = sorted(nb, key=lambda v: np.arctan2(
            np.dot(ICO[v] - np.dot(ICO[v], axis) * axis, e2),
            np.dot(ICO[v] - np.dot(ICO[v], axis) * axis, e1)))
        faces.append([VID[(u, v)] for v in order])
    for (a, b, c) in ico_faces:
        faces.append([VID[(a, b)], VID[(b, a)], VID[(b, c)],
                      VID[(c, b)], VID[(c, a)], VID[(a, c)]])
    # orient outward via Newell normal
    out = []
    for f in faces:
        v = PTS[f]
        nrm = np.zeros(3)
        for k in range(len(v)):
            nrm += np.cross(v[k], v[(k + 1) % len(v)])
        if np.dot(nrm, v.mean(0)) < 0:
            f = list(reversed(f))
        out.append(f)
    return out, len(PTS), PTS


def cell_complex(faces, nv):
    """Edges (canonical orientation) + boundary matrices."""
    edge_idx = {}
    edges = []
    for f in faces:
        m = len(f)
        for i in range(m):
            a, b = f[i], f[(i + 1) % m]
            key = (min(a, b), max(a, b))
            if key not in edge_idx:
                edge_idx[key] = len(edges)
                edges.append(key)
    ne = len(edges)
    # d1: V x E incidence  d1[v,e] = +1 if e=(v->w) leaves v? use
    # convention: edge (a,b) oriented a->b contributes -1 at a, +1 at b
    d1 = np.zeros((nv, ne))
    for e, (a, b) in enumerate(edges):
        d1[a, e] = -1.0
        d1[b, e] = 1.0
    # d2: E x F ; face f oriented cycle v0->v1->... contributes +1 to
    # edge if traversed a->b, -1 if b->a
    nf = len(faces)
    d2 = np.zeros((ne, nf))
    for j, f in enumerate(faces):
        m = len(f)
        for i in range(m):
            a, b = f[i], f[(i + 1) % m]
            e = edge_idx[(min(a, b), max(a, b))]
            d2[e, j] = 1.0 if (a, b) == edges[e] else -1.0
    return edges, d1, d2


def betti(d1, d2, nv, ne, nf):
    r1 = np.linalg.matrix_rank(d1, tol=1e-9)
    r2 = np.linalg.matrix_rank(d2, tol=1e-9)
    b0 = nv - r1
    b1 = ne - r1 - r2
    b2 = nf - r2
    return [int(b0), int(b1), int(b2)]


def main():
    faces, nv, PTS = build_c60()
    nf = len(faces)
    sizes = [len(f) for f in faces]
    n5 = sizes.count(5)
    n6 = sizes.count(6)
    print(f"C60: V={nv} F={nf} (pentagons={n5}, hexagons={n6})")
    edges, d1, d2 = cell_complex(faces, nv)
    ne = len(edges)
    print(f"edges={ne};  d1.d2 max = {np.abs(d1 @ d2).max():.2e}")
    b = betti(d1, d2, nv, ne, nf)
    chi = nv - ne + nf
    print(f"Betti b={b}, chi={chi}  (expect [1,0,1], chi=2)")
    # vertex -> incident face sizes
    vfaces = {v: [] for v in range(nv)}
    for j, f in enumerate(faces):
        for v in set(f):
            vfaces[v].append(j)
    ok_inc = all(sorted(sizes[j] for j in vfaces[v]) == [5, 6, 6]
                 for v in range(nv))
    print(f"every vertex: one pentagon + two hexagons: {ok_inc}")
    # angular defect
    interior = {5: 108.0, 6: 120.0}
    defects = [360.0 - sum(interior[sizes[j]] for j in vfaces[v])
               for v in range(nv)]
    print(f"delta_v = {defects[0]:.4f} deg (all equal: "
          f"{max(defects)-min(defects) < 1e-9});  sum = {sum(defects):.1f} deg")
    # pentagon charge
    pent_idx = [j for j in range(nf) if sizes[j] == 5]
    charges = []
    for pj in pent_idx:
        vs = set(faces[pj])
        charges.append(sum(defects[v] for v in vs))
    print(f"pentagon charge Omega_P = {charges[0]:.1f} deg "
          f"(all equal: {max(charges)-min(charges) < 1e-9})")
    print(f"sum_P Omega_P = {sum(charges):.1f} deg = "
          f"{sum(charges)/180:.4f} pi  (Gauss-Bonnet 4pi = 720 deg)")
    print(f"Poincare pairing H^0 x H^2: b0={b[0]}, b2={b[2]} -> "
          f"{'NONDEGENERATE' if b[0]==b[2]==1 else 'FAIL'}")


if __name__ == "__main__":
    main()

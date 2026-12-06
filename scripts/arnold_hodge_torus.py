#!/usr/bin/env python3
"""Cubical torus T^n (2 vertices + 2 edges per axis) for Arnold's
closed-manifold discrete Hodge theory (Def. 3.3.1 requires dM = 0,
which fails on the single cube).

Cell model per axis a in {0..n-1}:
  - vertex: (a, level)        level in {0,1}
  - edge:   (a, eidx)         eidx in {0,1}; param t in [0,1]
      e0: t=0 -> level 0, t=1 -> level 1
      e1: t=0 -> level 1, t=1 -> level 0   (orientation reversed)

cell_id = (vfix, efree):
  vfix  = tuple sorted (axis, level) over vertex axes
  efree = tuple sorted (axis, eidx)  over edge axes

Top cells: efree covers all axes (2^n of them).
Orientation signs eps[tau] are solved once from dM = 0 (each interior
facet is shared by exactly two top cells with opposite incidence).

Cup product on a top cell tau uses Arnold Def. 3.2.1 verbatim with
G = all axes; vertex levels are read off through each axis's edge
orientation.  [M] = sum_tau eps[tau] * (alpha cup beta)(tau).
"""
from __future__ import annotations

import itertools
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from scripts.arnold_cubical_cup_product import _shuffle_sign


def cell_id(vfix, efree):
    return (tuple(sorted(vfix)), tuple(sorted(efree)))


def parse_tcell(cid):
    vfix, efree = cid
    return dict(vfix), dict(efree)


def level_of(eidx, t):
    """Vertex level at edge parameter t for edge index eidx."""
    return t if eidx == 0 else 1 - t


def torus_cells(n):
    """All cells of T^n, grouped by dimension."""
    cells = {k: [] for k in range(n + 1)}
    axes = range(n)
    # choose which axes are edges; remaining are vertices with 2 levels
    for k in range(n + 1):
        for edge_axes in itertools.combinations(axes, k):
            edge_axes = frozenset(edge_axes)
            vert_axes = [a for a in axes if a not in edge_axes]
            for eidxs in itertools.product((0, 1), repeat=k):
                efree = tuple(sorted(zip(edge_axes, eidxs)))
                for levels in itertools.product((0, 1), repeat=n - k):
                    vfix = tuple(sorted(zip(vert_axes, levels)))
                    cells[k].append(cell_id(vfix, efree))
    return cells


def coboundary_t(alpha, cells_by_dim, p):
    """delta alpha on T^n: for each (p+1)-cell tau,
    (d alpha)(tau) = sum_i (-1)^i [alpha(tau|_{x_i=1})
                                - alpha(tau|_{x_i=0}]
    i = 0-based position of edge axis in sorted order; this equals
    Arnold's (-1)^{i+1} with 1-based i (Def. 2.2.11 boundary sign).
    Faces keep edge indices; the restricted axis becomes a vertex whose
    level is read through the edge orientation."""
    out = {}
    for tau in cells_by_dim.get(p + 1, []):
        vfix, efree = parse_tcell(tau)
        eaxes = sorted(efree)
        val = 0.0
        for i, a in enumerate(eaxes):
            eidx = efree[a]
            for t, sgn in ((1, 1.0), (0, -1.0)):
                lvl = level_of(eidx, t)
                vf = dict(vfix)
                vf[a] = lvl
                ef = {b: e for b, e in efree.items() if b != a}
                cid = cell_id(vf.items(), ef.items())
                val += ((-1) ** i) * sgn * alpha.get(cid, 0.0)
        if val != 0.0:
            out[tau] = val
    return out


def facet_incidence(tau, cells_by_dim):
    """(facet_cell_id, coeff) for boundary of top cell tau, Arnold sign."""
    n = len(parse_tcell(tau)[1])
    vfix, efree = parse_tcell(tau)
    eaxes = sorted(efree)
    res = []
    for i, a in enumerate(eaxes):
        eidx = efree[a]
        for t, sgn in ((1, 1.0), (0, -1.0)):
            lvl = level_of(eidx, t)
            vf = dict(vfix)
            vf[a] = lvl
            ef = {b: e for b, e in efree.items() if b != a}
            cid = cell_id(vf.items(), ef.items())
            res.append((cid, ((-1) ** i) * sgn))
    return res


def orientation_signs(cells):
    """Solve eps so that sum_tau eps[tau] d(tau) = 0 (dM = 0).
    Each (n-1)-facet is incident to exactly two top cells; the two
    incidences must cancel, fixing eps up to global sign."""
    top_dim = max(k for k in cells if cells[k])
    n = len(parse_tcell(cells[top_dim][0])[1])
    tops = cells[n]
    facets = cells[n - 1]
    fidx = {f: i for i, f in enumerate(facets)}
    A = np.zeros((len(facets), len(tops)))
    for j, tau in enumerate(tops):
        for fid, c in facet_incidence(tau, cells):
            A[fidx[fid], j] += c
    # null vector of A (should be 1-dim, entries +-1)
    _, _, Vt = np.linalg.svd(A)
    eps = Vt[-1]
    eps = eps / np.abs(eps[np.argmax(np.abs(eps))])
    # snap to +-1
    eps = np.sign(np.round(eps, 6))
    return {tops[j]: float(eps[j]) for j in range(len(tops))}


def cup_on_top(alpha, beta, tau, p, q, n):
    """Arnold Def. 3.2.1 evaluated on a single top cell tau of T^n.

    alpha: p-cochain dict, beta: q-cochain dict, p+q = n.
    G = all n axes (sorted).  For each Fp subset and v in {0,1}^n:
      yp  = p-cell, free axes Fp keep tau's edge indices, comp axes
            become vertices at level_of(tau.eidx[a], v[pos[a]])
      ypc = q-cell, comp axes keep edge indices, Fp axes become
            vertices at level_of(tau.eidx[a], v[pos[a]])
    """
    vfix, efree = parse_tcell(tau)
    assert len(efree) == n
    G = sorted(efree)
    pos = {g: i for i, g in enumerate(G)}
    total = 0.0
    norm = 1.0 / (2 ** n)
    for Fp in itertools.combinations(G, p):
        Fp = frozenset(Fp)
        comp = [g for g in G if g not in Fp]
        sgn = _shuffle_sign(Fp, comp, G)
        for v in itertools.product((0, 1), repeat=n):
            # yp: edge axes = Fp (tau's eidx), vertex axes = comp
            vf_p = {}
            ef_p = {}
            for a in comp:
                vf_p[a] = level_of(efree[a], v[pos[a]])
            for a in Fp:
                ef_p[a] = efree[a]
            yp = cell_id(vf_p.items(), ef_p.items())
            av = alpha.get(yp, 0.0)
            if av == 0.0:
                continue
            vf_c = {}
            ef_c = {}
            for a in Fp:
                vf_c[a] = level_of(efree[a], v[pos[a]])
            for a in comp:
                ef_c[a] = efree[a]
            ypc = cell_id(vf_c.items(), ef_c.items())
            bv = beta.get(ypc, 0.0)
            if bv != 0.0:
                total += sgn * av * bv
    return norm * total


def cup_fundamental(alpha, beta, cells, p, q, eps, n):
    """(alpha cup_c beta)[M] = sum_tau eps[tau] (alpha cup beta)(tau)."""
    return float(sum(eps[t] * cup_on_top(alpha, beta, t, p, q, n)
                     for t in cells[n]))


def check_stokes(cells, eps, n, seed=0):
    """(d gamma)[M] = 0 for random (n-1)-cochain gamma."""
    rng = np.random.default_rng(seed)
    gamma = {c: float(rng.normal()) for c in cells[n - 1]}
    dg = coboundary_t(gamma, cells, n - 1)
    return abs(sum(eps.get(t, 0.0) * v for t, v in dg.items()))


def check_leibniz_M(cells, eps, n, p, seed=0):
    """Lemma 3.3.2 pairing form:
    (d alpha cup beta)[M] = (-1)^{p+1} (alpha cup d beta)[M]
    for alpha in C^p, beta in C^{n-p-1}."""
    rng = np.random.default_rng(seed)
    alpha = {c: float(rng.normal()) for c in cells[p]}
    beta = {c: float(rng.normal()) for c in cells[n - p - 1]}
    da = coboundary_t(alpha, cells, p)
    db = coboundary_t(beta, cells, n - p - 1)
    lhs = cup_fundamental(da, beta, cells, p + 1, n - p - 1, eps, n)
    rhs = cup_fundamental(alpha, db, cells, p, n - p, eps, n)
    return abs(lhs - ((-1) ** (p + 1)) * rhs)


def main():
    print("== Arnold cubical Hodge star on closed T^n ==")
    for n in (2, 3):
        cells = torus_cells(n)
        counts = [len(cells[k]) for k in range(n + 1)]
        print(f"T^{n}: f-vector {counts}")
        eps = orientation_signs(cells)
        print("  |eps| values:", sorted(set(abs(v) for v in eps.values())))
        print(f"  Stokes (dg)[M]: {check_stokes(cells, eps, n):.3e}")
        for p in range(n):
            err = check_leibniz_M(cells, eps, n, p, seed=p)
            print(f"  p={p}: lemma pairing err = {err:.3e}")
    # T^6 sampled check
    n = 6
    cells = torus_cells(n)
    counts = [len(cells[k]) for k in range(n + 1)]
    print(f"T^{6}: f-vector {counts}")
    eps = orientation_signs(cells)
    print(f"  Stokes (dg)[M]: {check_stokes(cells, eps, n):.3e}")
    for p in (0, 1, 2, 3):
        err = check_leibniz_M(cells, eps, n, p, seed=100 + p)
        print(f"  p={p}: lemma pairing err = {err:.3e}")


if __name__ == "__main__":
    main()

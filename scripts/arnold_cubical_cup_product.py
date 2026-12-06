#!/usr/bin/env python3
"""Arnold cubical cup product — faithful implementation of Def. 3.2.1
(R. F. Arnold, "The Discrete Hodge Star Operator and Poincare Duality",
Virginia Tech 2012) plus the coboundary, for verification of the
Leibniz rule (Thm. 3.2.3) on cubical complexes, including Q6 = [0,1]^6.

Cell model: a p-face of the unit n-cube is
    (fixed, free)
where `free` is a frozenset of p axis indices (the cell's standard
orientation = ascending axis order) and `fixed` is a tuple of
(axis, value) pairs with value in {0,1} for the n-p constant axes.

Cochain: dict cell_id -> float (missing = 0).

Cup product (Def. 3.2.1): for sigma a (p+q)-cell with free axes
G = {x_1 < ... < x_{p+q}},

  (a ^c b)(sigma) = 1/2^{p+q} * sum_{F_p subset G, |F_p|=p}
                    sum_{v in {0,1}^{p+q}} sgn(F_p, F_p^c)
                    a(y_p(v)) b(y_p^c(v))

where y_p(v) is the p-face with free axes F_p and the complementary
axes fixed to v's values, y_p^c(v) the q-face with free axes F_p^c and
F_p fixed to v's values, and sgn is the sign of the shuffle taking
(F_p ascending ++ F_p^c ascending) into the standard order of G.
"""
from __future__ import annotations

import itertools
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))


def cell_id(fixed, free):
    if not isinstance(fixed, dict):
        fixed = dict(fixed)
    return (tuple(sorted(fixed.items())), frozenset(free))


def parse_cell(cid):
    fixed, free = cid
    return dict(fixed), set(free)


def cube_complex(n):
    """All cells of the unit n-cube [0,1]^n, grouped by dimension."""
    cells = {k: [] for k in range(n + 1)}
    axes = tuple(range(n))
    for r in range(n + 1):
        for free in itertools.combinations(axes, r):
            free = frozenset(free)
            comp = [a for a in axes if a not in free]
            for vals in itertools.product((0, 1), repeat=len(comp)):
                fixed = tuple(sorted(zip(comp, vals)))
                cells[r].append(cell_id(fixed, free))
    return cells


def coboundary(alpha, cells_by_dim, p):
    """(d alpha)(tau) for tau a (p+1)-cell:
    sum_k (-1)^k [alpha(tau|_{x_k=1}) - alpha(tau|_{x_k=0}]
    where k is the position of axis x_k in tau's sorted free axes.
    """
    out = {}
    for tau in cells_by_dim.get(p + 1, []):
        fixed, free = parse_cell(tau)
        G = sorted(free)
        val = 0.0
        for k, a in enumerate(G):
            for c, sgn in ((1, 1.0), (0, -1.0)):
                f2 = dict(fixed)
                f2[a] = c
                cid = cell_id(f2.items(), free - {a})
                val += ((-1) ** k) * sgn * alpha.get(cid, 0.0)
        if val != 0.0:
            out[tau] = val
    return out


def _shuffle_sign(free_p, comp_q, G):
    """Sign of permutation taking (F_p ++ F_p^c) into G's sorted order.

    Sequence: ranks of elements of free_p++comp_q within G sorted.
    sign = (-1)^{#inversions}.
    """
    seq = list(free_p) + list(comp_q)
    rank = {g: i for i, g in enumerate(sorted(G))}
    inv = 0
    for i in range(len(seq)):
        for j in range(i + 1, len(seq)):
            if rank[seq[i]] > rank[seq[j]]:
                inv += 1
    return -1.0 if inv % 2 else 1.0


def cup_product(alpha, beta, sigma, p, q):
    """(alpha ^c beta)(sigma) for a single (p+q)-cell sigma."""
    fixed, Gset = parse_cell(sigma)
    G = sorted(Gset)
    assert len(G) == p + q
    total = 0.0
    norm = 1.0 / (2 ** (p + q))
    for Fp in itertools.combinations(G, p):
        Fp = frozenset(Fp)
        comp = [g for g in G if g not in Fp]
        sgn = _shuffle_sign(Fp, comp, G)
        pos = {g: i for i, g in enumerate(G)}
        for v in itertools.product((0, 1), repeat=p + q):
            # y_p(v): free Fp, complement fixed to v
            f_p = dict(fixed)
            for g in comp:
                f_p[g] = v[pos[g]]
            yp = cell_id(f_p.items(), Fp)
            # y_p^c(v): free comp, Fp fixed to v
            f_c = dict(fixed)
            for g in Fp:
                f_c[g] = v[pos[g]]
            ypc = cell_id(f_c.items(), frozenset(comp))
            total += sgn * alpha.get(yp, 0.0) * beta.get(ypc, 0.0)
    return norm * total


def cup_cochain(alpha, beta, cells_by_dim, p, q):
    """Full (p+q)-cochain alpha ^c beta."""
    out = {}
    for sigma in cells_by_dim.get(p + q, []):
        val = cup_product(alpha, beta, sigma, p, q)
        if val != 0.0:
            out[sigma] = val
    return out


def random_cochain(cells, rng, scale=1.0):
    return {c: float(rng.normal(0, scale)) for c in cells}


def cochain_sub(a, b):
    keys = set(a) | set(b)
    return {k: a.get(k, 0.0) - b.get(k, 0.0) for k in keys}


def cochain_maxdiff(a, b):
    keys = set(a) | set(b)
    return max((abs(a.get(k, 0.0) - b.get(k, 0.0)) for k in keys),
               default=0.0)


def check_leibniz(n, p, q, seed=0):
    """Verify d(a^c b) = d a ^c b + (-1)^p a ^c d b on the n-cube."""
    cells = cube_complex(n)
    rng = np.random.default_rng(seed)
    alpha = random_cochain(cells[p], rng)
    beta = random_cochain(cells[q], rng)
    ab = cup_cochain(alpha, beta, cells, p, q)
    lhs = coboundary(ab, cells, p + q)
    da = coboundary(alpha, cells, p)
    db = coboundary(beta, cells, q)
    t1 = cup_cochain(da, beta, cells, p + 1, q)
    t2 = cup_cochain(alpha, db, cells, p, q + 1)
    if p % 2 == 1:
        t2 = {k: -v for k, v in t2.items()}
    rhs = {}
    for d in (t1, t2):
        for k, v in d.items():
            rhs[k] = rhs.get(k, 0.0) + v
    return cochain_maxdiff(lhs, rhs), len(lhs), len(rhs)


def main():
    print("== Arnold cubical cup product (Def. 3.2.1) ==")
    # cell counts sanity
    import math
    for n, name in ((3, "3-cube"), (6, "Q6 = 6-cube")):
        cells = cube_complex(n)
        counts = [len(cells[k]) for k in range(n + 1)]
        expected = [math.comb(n, k) * 2 ** (n - k) for k in range(n + 1)]
        print(f"{name}: f-vector {counts}")
        assert counts == expected, (counts, expected)
    # Leibniz on 3-cube, all degrees
    print("\nLeibniz on 3-cube (all p,q):")
    worst = 0.0
    for p in range(3):
        for q in range(3 - p):
            err, nl, nr = check_leibniz(3, p, q, seed=p * 10 + q)
            worst = max(worst, err)
            print(f"  p={p} q={q}: max|lhs-rhs| = {err:.3e} "
                  f"({nl} vs {nr} cells)")
    print(f"  worst: {worst:.3e}")
    # Leibniz on Q6 for a spread of degrees (full complex available)
    print("\nLeibniz on Q6 (selected degrees):")
    for p, q in ((0, 0), (0, 1), (1, 0), (1, 1), (0, 2), (2, 0),
                 (1, 2), (2, 1), (0, 3), (3, 0), (2, 2), (1, 3),
                 (3, 1), (0, 4), (4, 0), (2, 3), (3, 2)):
        if p + q + 1 > 6:
            continue
        err, nl, nr = check_leibniz(6, p, q, seed=p * 10 + q)
        print(f"  p={p} q={q}: max|lhs-rhs| = {err:.3e}")


if __name__ == "__main__":
    main()

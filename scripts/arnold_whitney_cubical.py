#!/usr/bin/env python3
"""Cubical Whitney forms (Arnold Def. 3.2.10) and the cup/wedge identity.

For the unit n-cube, a p-cell tau = (fixed, free) has Whitney form

    W(tau_hat) = prod_{a notin free} hat_a(x_a) * dx_{f1} ^...^ dx_{fp}

where hat_a(x) = x_a if fixed value is 1, else (1 - x_a).

Forms are represented as
    {axes_tuple(sorted): {exp_tuple(length n): coeff}}
polynomials in the cube coordinates.  Wedge multiplies coefficients,
signs by the axis shuffle, and kills repeated axes.  Integration over
a cell fixes the constant coordinates and integrates the free ones
(int_0^1 x^e dx = 1/(e+1)).

A4 check: (alpha cup_c beta)(sigma) == int_sigma W alpha ^ W beta.
"""
from __future__ import annotations

import itertools
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.arnold_cubical_cup_product import (
    cell_id, cube_complex, cup_cochain, parse_cell,
)


def _poly_mul(P, Q, n):
    out = {}
    for e1, c1 in P.items():
        for e2, c2 in Q.items():
            e = tuple(a + b for a, b in zip(e1, e2))
            out[e] = out.get(e, 0.0) + c1 * c2
    return {e: c for e, c in out.items() if c != 0.0}


def _hat_poly(axis, value, n):
    """hat function for a constant coordinate: x if value==1 else 1-x."""
    e = [0] * n
    e[axis] = 1
    e = tuple(e)
    if value == 1:
        return {e: 1.0}
    return {tuple([0] * n): 1.0, e: -1.0}


def whitney_basis_form(tau, n):
    """W(tau_hat) as {axes_tuple: poly}."""
    fixed, free = parse_cell(tau)
    F = sorted(free)
    poly = {tuple([0] * n): 1.0}
    for a in range(n):
        if a in free:
            continue
        val = dict(fixed).get(a, 0)
        poly = _poly_mul(poly, _hat_poly(a, val, n), n)
    return {tuple(F): poly}


def whitney_form(cochain, p, n):
    """W of a p-cochain: sum_tau alpha(tau) W(tau_hat)."""
    out = {}
    for tau, val in cochain.items():
        wf = whitney_basis_form(tau, n)
        for axes, poly in wf.items():
            dst = out.setdefault(axes, {})
            for e, c in poly.items():
                dst[e] = dst.get(e, 0.0) + val * c
    return {a: {e: c for e, c in P.items() if c != 0.0}
            for a, P in out.items() if P}


def _shuffle_sign(seq, target_sorted):
    rank = {g: i for i, g in enumerate(target_sorted)}
    inv = 0
    for i in range(len(seq)):
        for j in range(i + 1, len(seq)):
            if rank[seq[i]] > rank[seq[j]]:
                inv += 1
    return -1.0 if inv % 2 else 1.0


def wedge(formA, formB):
    """Exterior product of two forms (dict axes->poly)."""
    out = {}
    for axA, pA in formA.items():
        for axB, pB in formB.items():
            if set(axA) & set(axB):
                continue
            merged = tuple(sorted(axA + axB))
            sgn = _shuffle_sign(axA + axB, merged)
            poly = _poly_mul(pA, pB, len(next(iter(pA))))
            dst = out.setdefault(merged, {})
            for e, c in poly.items():
                dst[e] = dst.get(e, 0.0) + sgn * c
    return {a: {e: c for e, c in P.items() if c != 0.0}
            for a, P in out.items() if P}


def integrate_over_cell(form, cell, n):
    """Integral of a top-degree-on-cell form over a cubical cell.

    Keeps only the component whose axes equal the cell's free axes,
    substitutes fixed coordinates, integrates free ones.
    """
    fixed, free = parse_cell(cell)
    F = tuple(sorted(free))
    poly = form.get(F)
    if poly is None:
        return 0.0
    fdict = dict(fixed)
    total = 0.0
    for e, c in poly.items():
        # substitute fixed coords: x_a^k at x_a=v in {0,1} -> v if k>=1
        keep = True
        for a in range(n):
            if a in free:
                continue
            v = fdict.get(a, 0)
            if e[a] >= 1 and v == 0:
                keep = False
                break
        if not keep:
            continue
        # integrate over free axes: prod 1/(e_a+1)
        integ = 1.0
        for a in free:
            integ *= 1.0 / (e[a] + 1)
        total += c * integ
    return total


def check_wedge_cup_identity(n, p, q, seed=0):
    """Verify (alpha cup_c beta)(sigma) = int_sigma W a ^ W b for all
    (p+q)-cells sigma of the n-cube."""
    from scripts.arnold_cubical_cup_product import (
        random_cochain, cochain_maxdiff,
    )
    cells = cube_complex(n)
    rng = np.random.default_rng(seed)
    alpha = random_cochain(cells[p], rng)
    beta = random_cochain(cells[q], rng)
    cup = cup_cochain(alpha, beta, cells, p, q)
    Wa = whitney_form(alpha, p, n)
    Wb = whitney_form(beta, q, n)
    Wab = wedge(Wa, Wb)
    maxerr = 0.0
    nchecked = 0
    for sigma in cells[p + q]:
        val = integrate_over_cell(Wab, sigma, n)
        ref = cup.get(sigma, 0.0)
        maxerr = max(maxerr, abs(val - ref))
        nchecked += 1
    return maxerr, nchecked


def main():
    print("== Cubical Whitney forms + cup/wedge identity ==")
    # sanity: W of a 0-cochain on 1-cube: hat functions
    cells1 = cube_complex(1)
    a0 = {cells1[0][0]: 1.0}
    W = whitney_form(a0, 0, 1)
    print("W(0-cochain on [0,1]):", W)
    for n in (2, 3):
        print(f"\nidentity checks on {n}-cube:")
        for p in range(n):
            for q in range(n - p):
                err, nc = check_wedge_cup_identity(n, p, q,
                                                    seed=p * 10 + q)
                print(f"  p={p} q={q}: max|cup - int(Wa^Wb)| = {err:.3e}"
                      f" over {nc} cells")


if __name__ == "__main__":
    main()

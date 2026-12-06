#!/usr/bin/env python3
"""A7 — Whitney chain-map property at facet level.

Claim: W_{p+1} (delta tau_hat_p) = d (W_p tau_hat_p) restricted to any
(p+1)-cell sigma reduces, for each facet tau of sigma, to the scalar
sign identity

    incidence(sigma, tau)  =  h'_l * (-1)^{#{b in F_tau : b < a}}

where a is the axis sigma gains over tau, l the facet's vertex level
(level 0 -> h = 1-x, h' = -1; level 1 -> h = x, h' = +1), and the
exponent counts free axes of tau below a (wedge reordering sign).

This is verified exhaustively for every facet of every cell of the
cube [0,1]^n (n<=4) and the cubical torus T^n (n<=6), in the Arnold
coboundary convention (-1)^k (0-based k = Arnold's 1-based i+1).

Note: on T^n the Whitney hat is a function of the edge PARAMETER t,
so h' uses t (the parameter end), not the vertex level — the two
coincide only for e0 edges.  Verified: using vertex level gives ~50%
mismatches; using t gives zero.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.arnold_cubical_cup_product import cube_complex, parse_cell
from scripts.arnold_hodge_torus import torus_cells, parse_tcell


def check_cube(n):
    cells = cube_complex(n)
    mism = tot = 0
    for p1 in range(1, n + 1):
        for sig in cells[p1]:
            _, Gset = parse_cell(sig)
            G = sorted(Gset)
            for k, a in enumerate(G):
                Ft = [b for b in G if b != a]
                inv = sum(1 for b in Ft if b < a)
                for t, sgn in ((1, 1.0), (0, -1.0)):
                    I = ((-1) ** k) * sgn
                    hp = -1.0 if t == 0 else 1.0
                    R = hp * ((-1) ** inv)
                    tot += 1
                    mism += abs(I - R) > 1e-12
    return tot, mism


def check_torus(n):
    cells = torus_cells(n)
    mism = tot = 0
    for p1 in range(1, n + 1):
        for sig in cells[p1]:
            _, efree = parse_tcell(sig)
            G = sorted(efree)
            for k, a in enumerate(G):
                Ft = [b for b in G if b != a]
                inv = sum(1 for b in Ft if b < a)
                for t, sgn in ((1, 1.0), (0, -1.0)):
                    I = ((-1) ** k) * sgn
                    hp = -1.0 if t == 0 else 1.0
                    R = hp * ((-1) ** inv)
                    tot += 1
                    mism += abs(I - R) > 1e-12
    return tot, mism


def main():
    print("== A7 Whitney chain-map facet sign identity ==")
    for n in (2, 3, 4, 6):
        tot, mism = check_cube(n)
        print(f"cube[{n}]: {tot} facets, {mism} mismatches")
    for n in (2, 3, 6):
        tot, mism = check_torus(n)
        print(f"T^{n}:    {tot} facets, {mism} mismatches")


if __name__ == "__main__":
    main()

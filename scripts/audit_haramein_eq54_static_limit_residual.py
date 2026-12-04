#!/usr/bin/env python3
"""Exact static-limit Einstein-tensor audit for the modified metric (54).

This checks only the a=q=0 metric in ordinary Levi-Civita GR.  A nonzero
Einstein tensor rules out a vacuum-Schwarzschild interpretation of the
modified metric, but does NOT test the paper's torsion-modified equations.
"""
from __future__ import annotations

import sympy as sp


def einstein_tensor():
    t, r, th, ph = sp.symbols("t r theta phi", real=True)
    m, C = sp.symbols("m C", positive=True, real=True)
    coords = (t, r, th, ph)
    f = 1 - 2 * m / r

    # Equation (54), with a=q=0:
    # delta(g_rr) = C r^4 cos(theta)^2,
    # C = pi ell^2 W Theta / (2 m R).
    g = sp.diag(
        -f,
        1 / f + C * r**4 * sp.cos(th)**2,
        r**2,
        r**2 * sp.sin(th)**2,
    )
    g_inv = sp.simplify(g.inv())
    dim = 4

    gamma = [[[
        sp.S.Zero for _ in range(dim)
    ] for _ in range(dim)] for _ in range(dim)]
    for a in range(dim):
        for b in range(dim):
            for c in range(b, dim):
                value = sp.S.Zero
                for d in range(dim):
                    value += g_inv[a, d] * (
                        sp.diff(g[d, c], coords[b])
                        + sp.diff(g[d, b], coords[c])
                        - sp.diff(g[b, c], coords[d])
                    ) / 2
                value = sp.factor(value)
                gamma[a][b][c] = value
                gamma[a][c][b] = value

    ricci = sp.MutableDenseMatrix.zeros(dim, dim)
    for a in range(dim):
        for b in range(dim):
            value = sp.S.Zero
            for c in range(dim):
                value += sp.diff(gamma[c][a][b], coords[c])
                value -= sp.diff(gamma[c][a][c], coords[b])
                for d in range(dim):
                    value += gamma[c][c][d] * gamma[d][a][b]
                    value -= gamma[c][b][d] * gamma[d][a][c]
            ricci[a, b] = sp.factor(value)

    scalar = sp.factor(sum(g_inv[a, b] * ricci[a, b]
                           for a in range(dim) for b in range(dim)))
    einstein = sp.MutableDenseMatrix.zeros(dim, dim)
    for a in range(dim):
        for b in range(dim):
            einstein[a, b] = sp.factor(
                ricci[a, b] - g[a, b] * scalar / 2
            )
    return coords, m, C, einstein


def main():
    coords, m, C, G = einstein_tensor()

    # Baseline gate: C=0 must recover vacuum Schwarzschild exactly.
    baseline = [sp.simplify(G[i, j].subs(C, 0))
                for i in range(4) for j in range(4)]
    if any(value != 0 for value in baseline):
        raise AssertionError("C=0 failed to recover vacuum Schwarzschild.")

    # Horizon regularity gate in ingoing Eddington-Finkelstein coordinates.
    # With v=t+r_* and dr_*/dr=1/f, the radial sector becomes
    # -f dv^2 + 2 dv dr + A dr^2, A=C r^4 cos(theta)^2.
    r, th = coords[1], coords[2]
    f_static = 1 - 2 * m / r
    A = C * r**4 * sp.cos(th)**2
    ef_det = sp.factor((-1 - f_static * A) * r**4 * sp.sin(th)**2)
    horizon_det = sp.simplify(ef_det.subs(r, 2 * m))
    expected_horizon_det = -16 * m**4 * sp.sin(th)**2
    if sp.simplify(horizon_det - expected_horizon_det) != 0:
        raise AssertionError("Ingoing EF determinant is not regular at r=2m.")

    # Modified-metric gate: at a regular generic point the GR Einstein
    # tensor must be nonzero.  This is not a test of the HR torsion source.
    point = {m: sp.Integer(1), coords[1]: sp.Integer(8),
             coords[2]: sp.pi / 3, C: sp.Rational(1, 1000)}
    evaluated = []
    for i in range(4):
        for j in range(i, 4):
            value = sp.N(G[i, j].subs(point), 30)
            if abs(float(value)) > 1e-12:
                evaluated.append((i, j, value))
    if not evaluated:
        raise AssertionError("No nonzero GR Einstein residual found at test point.")

    print("PASS: C=0 gives G_ab=0 (Schwarzschild vacuum).")
    print("PASS: modified static metric has nonzero Levi-Civita G_ab.")
    print("PASS: ingoing Eddington-Finkelstein determinant is finite and "
          "nonzero at r=2m away from the axis.")
    print("Coordinates: (t, r, theta, phi); test point m=1, r=8, "
          "theta=pi/3, C=1/1000.")
    for i, j, value in evaluated:
        print(f"G[{i},{j}] = {value}")

    # Emit the exact factored component functions as well as the pointwise
    # witness, so the symbolic residual is inspectable from the CI log.
    print("Exact symbolic components (factored):")
    for i, j in ((0, 0), (1, 1), (1, 2), (2, 2), (3, 3)):
        print(f"G[{i},{j}] = {sp.factor(G[i, j])}")

    print("SCOPE: this does not evaluate torsion terms, T_ab, tau_ab, "
          "Maxwell equations, or the full Haramein-Rauscher field equations.")


if __name__ == "__main__":
    main()

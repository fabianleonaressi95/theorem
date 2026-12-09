#!/usr/bin/env python3
"""Metric C6-intertwiner between Q(sqrt(3), 2cos(2pi/7)) and Q6 directions.

Exact algebra is done with SymPy over Q; the sole floating-point step is
positive-definite matrix whitening (mpmath, 80 digits).  The chosen normal
basis generator is theta=(1+t)(1+sqrt(3)), where t^3+t^2-2t-1=0.
"""
from __future__ import annotations

import sympy as sp
import mpmath as mp

t = sp.symbols("t")
MOD = sp.Poly(t**3 + t**2 - 2*t - 1, t)
ZERO = sp.Integer(0)
ONE = sp.Integer(1)
N = 6


def red(p):
    return sp.rem(sp.Poly(sp.expand(p), t), MOD).as_expr().expand()


def pair_add(x, y):
    return red(x[0] + y[0]), red(x[1] + y[1])


def pair_mul(x, y):
    # Represent a+b*s, s^2=3.
    a, b = x
    c, d = y
    return red(a*c + 3*b*d), red(a*d + b*c)


def pair_trace(x):
    # Tr_{K/Q}(a+b*s)=2 Tr_{F/Q}(a), F=Q(t).
    p = sp.Poly(red(x[0]), t)
    tr_t = (3*p.coeff_monomial(1)
            - p.coeff_monomial(t)
            + 5*p.coeff_monomial(t**2))
    return sp.expand(2*tr_t)


def sigma_poly(p):
    return red(sp.sympify(p).subs(t, t**2 - 2))


def sigma(x):
    # Generator sigma: t -> t^2-2 (order 3), s -> -s (order 2).
    return sigma_poly(x[0]), -sigma_poly(x[1])


def coords(x):
    a = sp.Poly(red(x[0]), t)
    b = sp.Poly(red(x[1]), t)
    return sp.Matrix([
        a.coeff_monomial(1), a.coeff_monomial(t), a.coeff_monomial(t**2),
        b.coeff_monomial(1), b.coeff_monomial(t), b.coeff_monomial(t**2),
    ])


def main():
    s = sp.sqrt(3)  # symbolic label only; coordinates remain rational
    basis = [(1, 0), (t, 0), (t**2, 0), (0, 1), (0, t), (0, t**2)]

    # Exact trace Gram matrix in the rational power basis.
    G = sp.Matrix(N, N, lambda i, j: pair_trace(pair_mul(basis[i], basis[j])))
    assert G == G.T
    assert G.det() == 4148928
    assert sp.factorint(int(G.det())) == {2: 6, 3: 3, 7: 4}

    # The normal element theta=(1+t)(1+s); its six Galois conjugates form
    # a rational basis. Columns of B are sigma^j(theta).
    theta = (1 + t, 1 + t)
    beta = [theta]
    for _ in range(N - 1):
        beta.append(sigma(beta[-1]))
    B = sp.Matrix.hstack(*[coords(x) for x in beta])
    assert B.det() == 32

    # C6 generator on the six Q6 coordinate-direction labels.
    P = sp.zeros(N)
    for j in range(N):
        P[(j + 1) % N, j] = 1

    # Exact representation matrix of sigma on K; sigma(B)=B P.
    S = sp.Matrix.hstack(*[coords(sigma(x)) for x in basis])
    assert S * B == B * P
    assert S**6 == sp.eye(N)
    assert all(S**j != sp.eye(N) for j in (1, 2, 3))

    # H is the Gram matrix in the normal basis. It is symmetric circulant,
    # hence commutes with P and so does its positive inverse square root.
    H = B.T * G * B
    assert H == H.T
    assert H.det() == G.det() * B.det()**2
    assert all(H[i, j] == H[(i+1) % N, (j+1) % N]
               for i in range(N) for j in range(N))
    assert H * P == P * H
    assert H == sp.Matrix([
        [48, 4, -8, -24, -8, 4],
        [4, 48, 4, -8, -24, -8],
        [-8, 4, 48, 4, -8, -24],
        [-24, -8, 4, 48, 4, -8],
        [-8, -24, -8, 4, 48, 4],
        [4, -8, -24, -8, 4, 48],
    ])

    # Exact multiplication matrix m_kappa in the rational power basis.
    kappa = (0, 1 + 2*t - 2*t**2)  # sqrt(3)*(1+2t-2t^2)
    M = sp.Matrix.hstack(*[
        coords(pair_mul(kappa, b)) for b in basis
    ])
    sextic = sp.Symbol("x")**6 - 249*sp.Symbol("x")**4 + 171*sp.Symbol("x")**2 - 27
    assert sp.expand(M.charpoly().as_expr() - sextic) == 0
    M_beta = B.inv() * M * B

    # Real metric whitening. R=H^(-1/2), C=B R is trace-orthonormal.
    # U=C^(-1)=R^(-1)B^(-1) maps K isometrically to the Q6 direction space.
    mp.mp.dps = 80
    Hm = mp.matrix([[mp.mpf(int(H[i, j])) for j in range(N)]
                    for i in range(N)])
    Mm = mp.matrix([[mp.mpf(int(M_beta[i, j])) for j in range(N)]
                    for i in range(N)])
    evals, V = mp.eigsy(Hm)
    assert min(evals) > 0
    R = V * mp.diag(mp.matrix([1/mp.sqrt(x) for x in evals])) * V.T
    Rinv = V * mp.diag(mp.matrix([mp.sqrt(x) for x in evals])) * V.T
    T_dir = Rinv * Mm * R
    asymmetry = max(abs(T_dir[i, j] - T_dir[j, i])
                    for i in range(N) for j in range(N))
    assert asymmetry < mp.mpf("1e-65")

    # U in the original power basis, and the two defining conditions.
    Bm = mp.matrix([[mp.mpf(int(B[i, j])) for j in range(N)]
                    for i in range(N)])
    Binv = Bm**-1
    U = Rinv * Binv
    Gm = mp.matrix([[mp.mpf(int(G[i, j])) for j in range(N)]
                    for i in range(N)])
    Sm = mp.matrix([[mp.mpf(int(S[i, j])) for j in range(N)]
                    for i in range(N)])
    Pm = mp.matrix([[mp.mpf(int(P[i, j])) for j in range(N)]
                    for i in range(N)])
    metric_error = max(abs((U.T*U)[i, j] - Gm[i, j])
                       for i in range(N) for j in range(N))
    equivariance_error = max(abs((U*Sm - Pm*U)[i, j])
                             for i in range(N) for j in range(N))
    assert metric_error < mp.mpf("1e-65")
    assert equivariance_error < mp.mpf("1e-65")

    roots = sorted(mp.eigsy((T_dir + T_dir.T)/2)[0])
    target_roots = sorted(mp.polyroots(
        [1, 0, -249, 0, 171, 0, -27], maxsteps=1000))
    spectral_error = max(abs(a-b) for a, b in zip(roots, target_roots))
    assert spectral_error < mp.mpf("1e-60")

    # A rational isometry is impossible in this power basis: det(U)^2=det(G)
    # would make 4148928 a rational square, but its 3-adic valuation is odd.
    assert not sp.sqrt(G.det()).is_rational

    print("EXACT: [K:Q]=6; sigma has order 6; Q6 direction action is regular C6")
    print("EXACT: normal element theta=(1+t)(1+sqrt(3)); det(B) =", B.det())
    print("EXACT: trace Gram determinant =", G.det(), "=", sp.factorint(int(G.det())))
    print("EXACT: normal-basis Gram H is circulant and commutes with C6 shift")
    print("EXACT: chi(m_kappa) =", sp.factor(M.charpoly().as_expr()))
    print("NUMERIC 80 dps: metric U^T U=G residual =", mp.nstr(metric_error, 5))
    print("NUMERIC 80 dps: equivariance U sigma=P U residual =", mp.nstr(equivariance_error, 5))
    print("NUMERIC 80 dps: symmetry residual of T_dir =", mp.nstr(asymmetry, 5))
    print("NUMERIC 80 dps: max spectral error =", mp.nstr(spectral_error, 5))
    print("T_dir eigenvalues =", [mp.nstr(x, 18) for x in roots])
    print("OBSTRUCTION: no rational isometry in this rational basis (disc is nonsquare)")
    print("SCOPE: real metric-compatible equivariant intertwiner exists;")
    print("       its choice depends on theta and the chosen C6 generator.")
    print("       Integral-lattice and Hodge/holonomy compatibility remain OPEN.")


if __name__ == "__main__":
    main()

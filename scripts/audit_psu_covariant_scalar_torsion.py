#!/usr/bin/env python3
"""Exact torsion-scalar and spin-connection-constraint audit for the PSU T2 coframe."""
import sympy as sp

N, H1, H2, A, a, b, q = sp.symbols("N H1 H2 A a b q", nonzero=True)
g = sp.diag(-N**2, 1, H1**2, H2**2)
gi = sp.simplify(g.inv())

# T^rho_{mu nu}; coordinate order (t,l,x,y)=(0,1,2,3).
T = sp.MutableDenseNDimArray.zeros(4, 4, 4)
for upper, scale in ((0, A), (2, a), (3, b)):
    T[upper, 1, upper] = scale
    T[upper, upper, 1] = -scale

Tl = sp.MutableDenseNDimArray.zeros(4, 4, 4)
for r in range(4):
    for m in range(4):
        for n in range(4):
            Tl[r, m, n] = sp.simplify(sum(g[r, s]*T[s, m, n] for s in range(4)))

# K^rho_{mu nu} = 1/2(T_mu^rho_nu + T_nu^rho_mu - T^rho_mu_nu).
K = sp.MutableDenseNDimArray.zeros(4, 4, 4)
for r in range(4):
    for m in range(4):
        for n in range(4):
            t1 = sum(gi[r, s]*Tl[m, s, n] for s in range(4))
            t2 = sum(gi[r, s]*Tl[n, s, m] for s in range(4))
            K[r, m, n] = sp.simplify((t1+t2-T[r, m, n])/2)

trace = [
    sp.simplify(sum(sum(gi[nu, x]*T[s, s, x] for x in range(4)) for s in range(4)))
    for nu in range(4)
]
S = sp.MutableDenseNDimArray.zeros(4, 4, 4)
for rho in range(4):
    for mu in range(4):
        for nu in range(4):
            # K^{mu nu}{}_rho = g^{nu sigma} K^mu{}_{sigma rho}
            Kup = sum(gi[nu, s]*K[mu, s, rho] for s in range(4))
            S[rho, mu, nu] = sp.simplify(
                Kup - (1 if mu == rho else 0)*trace[nu]
                    + (1 if nu == rho else 0)*trace[mu]
            )

torsion_scalar = sp.simplify(
    sum(T[r, m, n]*S[r, m, n] for r in range(4) for m in range(4) for n in range(4))/2
)
expected = -2*(a*b + A*(a+b))
assert sp.simplify(torsion_scalar-expected) == 0, torsion_scalar

# Spin-connection equation: d f_T has only a radial component q.
# Fully antisymmetrized C_{rho mu nu}=partial_[rho f_T T^rho_{mu nu]}.
# Its three cyclic contributions are evaluated explicitly.
df = [0, q, 0, 0]
def cyclic_constraint(mu, nu):
    c1 = sum(df[r]*T[r, mu, nu] for r in range(4))
    c2 = sum(df[mu]*T[r, nu, r] for r in range(4))
    c3 = sum(df[nu]*T[r, r, mu] for r in range(4))
    return sp.simplify(c1+c2+c3)

constraints = [cyclic_constraint(mu, nu) for mu in range(4) for nu in range(mu+1, 4)]
assert all(c == 0 for c in constraints), constraints

print("PASS: covariant superpotential contraction gives T=-2(ab+A(a+b)).")
print("PASS: all six radial flat-spin-connection/antisymmetric constraints vanish.")

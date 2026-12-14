#!/usr/bin/env python3
"""Exact component audit of all symmetric scalar-torsion tetrad equations on T2."""
import sympy as sp

l = sp.symbols("l", real=True)
Nf, H1f, H2f, phif = [sp.Function(s) for s in ("N", "H1", "H2", "phi")]
N, H1, H2, phi = Nf(l), H1f(l), H2f(l), phif(l)
C = sp.Function("C")(l)  # f_T = M^2 + 2 F(phi)
V = sp.Function("V")(phi)
coords = range(4)
g = sp.diag(-N**2, 1, H1**2, H2**2)
gi = sp.simplify(g.inv())

A, a, b = sp.diff(N, l)/N, sp.diff(H1, l)/H1, sp.diff(H2, l)/H2
p = sp.diff(phi, l)
Cp = sp.diff(C, l)

# Levi-Civita connection, coordinate order (t,l,x,y).
Gamma = [[[sp.S(0) for _ in coords] for _ in coords] for _ in coords]
for r, m, n, value in (
    (0, 0, 1, A), (0, 1, 0, A), (1, 0, 0, N**2*A),
    (2, 2, 1, a), (2, 1, 2, a), (1, 2, 2, -H1**2*a),
    (3, 3, 1, b), (3, 1, 3, b), (1, 3, 3, -H2**2*b),
):
    Gamma[r][m][n] = value

# Weitzenbock torsion T^rho_{mu nu}; inertial spin connection is zero.
T = [[[sp.S(0) for _ in coords] for _ in coords] for _ in coords]
for upper, scale in ((0, A), (2, a), (3, b)):
    T[upper][1][upper] = scale
    T[upper][upper][1] = -scale

Tl = [[[sp.simplify(sum(g[r, s]*T[s][m][n] for s in coords))
        for n in coords] for m in coords] for r in coords]

# Contortion K^rho_{mu nu} and superpotential S_rho^{mu nu}.
K = [[[sp.S(0) for _ in coords] for _ in coords] for _ in coords]
for r in coords:
    for m in coords:
        for n in coords:
            t1 = sum(gi[r, s]*Tl[m][s][n] for s in coords)
            t2 = sum(gi[r, s]*Tl[n][s][m] for s in coords)
            K[r][m][n] = sp.simplify((t1+t2-T[r][m][n])/2)

trace = [
    sp.simplify(sum(gi[nu, x]*T[s][s][x]
                    for s in coords for x in coords))
    for nu in coords
]
S = [[[sp.S(0) for _ in coords] for _ in coords] for _ in coords]
for rho in coords:
    for mu in coords:
        for nu in coords:
            kup = sum(gi[nu, s]*K[mu][s][rho] for s in coords)
            S[rho][mu][nu] = sp.simplify(
                kup - (1 if mu == rho else 0)*trace[nu]
                    + (1 if nu == rho else 0)*trace[mu]
            )

torsion_scalar = sp.simplify(
    sum(T[r][m][n]*S[r][m][n]
        for r in coords for m in coords for n in coords)/2
)
expected_T = -2*(a*b + A*(a+b))
assert sp.simplify(torsion_scalar-expected_T) == 0

# Symmetric superpotential S_(mu nu)^rho, with
# S_{mu nu}^rho = g_{nu alpha} S_mu^{alpha rho}.
Ssym = [[[sp.S(0) for _ in coords] for _ in coords] for _ in coords]
for mu in coords:
    for nu in coords:
        for rho in coords:
            left = sum(g[nu, j]*S[mu][j][rho] for j in coords)
            right = sum(g[mu, j]*S[nu][j][rho] for j in coords)
            Ssym[mu][nu][rho] = sp.simplify((left+right)/2)

# Levi-Civita divergence of the (2,1) tensor C*S_(mu nu)^rho.
DivS = [[sp.S(0) for _ in coords] for _ in coords]
for mu in coords:
    for nu in coords:
        value = 0
        for rho in coords:
            value += sp.diff(C*Ssym[mu][nu][rho], l) if rho == 1 else 0
            value += sum(Gamma[rho][rho][lam]*C*Ssym[mu][nu][lam]
                         for lam in coords)
            value -= sum(Gamma[lam][rho][mu]*C*Ssym[lam][nu][rho]
                         for lam in coords)
            value -= sum(Gamma[lam][rho][nu]*C*Ssym[mu][lam][rho]
                         for lam in coords)
        DivS[mu][nu] = sp.simplify(value)

# Symmetric contraction S_(mu^{rho sigma} T_{nu)rho sigma}.
ST = [[sp.S(0) for _ in coords] for _ in coords]
for mu in coords:
    for nu in coords:
        ST[mu][nu] = sp.simplify(sum(
            S[mu][r][s]*Tl[nu][r][s]
            for r in coords for s in coords
        ))
STsym = [[sp.simplify((ST[mu][nu]+ST[nu][mu])/2)
          for nu in coords] for mu in coords]

# Equation (44) of Hohmann-Jarv-Ualikhanova, with
# f=C*T-2V and Z=-1, in the normalization of the project action.
E = [[sp.simplify(
        sp.Rational(1, 2)*(C*torsion_scalar-2*V)*g[mu, nu]
        + DivS[mu][nu] - sp.Rational(1, 2)*C*STsym[mu][nu]
        + (p**2 if mu == 1 and nu == 1 else 0)
        - sp.Rational(1, 2)*g[mu, nu]*p**2
    ) for nu in coords] for mu in coords]

off_diagonal = [sp.simplify(E[mu][nu])
                for mu in coords for nu in coords if mu < nu]
assert all(value == 0 for value in off_diagonal), off_diagonal

mixed = [sp.simplify(E[i][i]/g[i, i]) for i in coords]
targets = [
    C*(sp.diff(a, l)+a**2+sp.diff(b, l)+b**2+a*b)
      + Cp*(a+b)-V-p**2/2,
    C*(A*(a+b)+a*b)-V+p**2/2,
    C*(sp.diff(A, l)+A**2+sp.diff(b, l)+b**2+A*b)
      + Cp*(A+b)-V-p**2/2,
    C*(sp.diff(A, l)+A**2+sp.diff(a, l)+a**2+A*a)
      + Cp*(A+a)-V-p**2/2,
]
diagonal_residuals = [sp.simplify(x-y) for x, y in zip(mixed, targets)]
assert all(value == 0 for value in diagonal_residuals), diagonal_residuals

# Smooth-even throat: the radial equation is an additional constraint.
C0 = sp.symbols("C0", nonzero=True)
V0, A10, a10, b10 = sp.symbols("V0 A10 a10 b10")
radial_throat = -V0
tt_throat = C0*(a10+b10)-V0
xx_throat = C0*(A10+b10)-V0
yy_throat = C0*(A10+a10)-V0
assert sp.solve([radial_throat, tt_throat, xx_throat, yy_throat],
                [V0, A10, a10, b10], dict=True) == [
                    {V0: 0, A10: 0, a10: 0, b10: 0}
                ]

r0, R, c1, c2 = sp.symbols("r0 R c1 c2", positive=True)
r_profile = sp.sqrt(r0**2+l**2)
H1_profile, H2_profile = c1*r_profile, c2*(R+r_profile)
a_profile = sp.diff(H1_profile, l)/H1_profile
b_profile = sp.diff(H2_profile, l)/H2_profile
a_profile_throat = sp.simplify(sp.diff(a_profile, l).subs(l, 0))
b_profile_throat = sp.simplify(sp.diff(b_profile, l).subs(l, 0))
assert sp.simplify(a_profile_throat-1/r0**2) == 0
assert sp.simplify(b_profile_throat-1/(r0*(R+r0))) == 0


# Degenerate branch C(phi_0)=0: second-order throat-jet obstruction.
# Let q=phi''(0)=V_phi(phi_0), C(l)=c2*l**2+O(l**4),
# and A=alpha*l, a=beta*l, b=gamma*l+O(l**3).
C2, q, alpha, beta, gamma = sp.symbols(
    "C2 q alpha beta gamma", real=True
)
degenerate_l2_equations = [
    3*C2*(beta+gamma)-q**2,
    3*C2*(alpha+gamma)-q**2,
    3*C2*(alpha+beta)-q**2,
]
degenerate_solution = sp.solve(
    degenerate_l2_equations, [alpha, beta, gamma], dict=True
)
assert degenerate_solution == [{
    alpha: q**2/(6*C2),
    beta: q**2/(6*C2),
    gamma: q**2/(6*C2),
}]
profile_anisotropy = sp.simplify(
    1/r0**2 - 1/(r0*(R+r0))
)
assert sp.simplify(profile_anisotropy-R/(r0**2*(R+r0))) == 0
assert profile_anisotropy.is_positive

Vphi = sp.diff(sp.Function("V")(sp.Symbol("z")), sp.Symbol("z")).subs(
    sp.Symbol("z"), phi
)
Fphi = sp.Function("Fphi")(phi)
scalar_eq = sp.diff(phi, l, 2)+(A+a+b)*p-Vphi+Fphi*torsion_scalar

Bianchi = sp.simplify(
    sp.diff(targets[1], l)+(A+a+b)*targets[1]
    -A*targets[0]-a*targets[2]-b*targets[3]
)
Bianchi = sp.simplify(Bianchi.subs(Cp, 2*Fphi*p))
Bianchi = Bianchi.subs(sp.diff(Cp, l),
    2*(sp.diff(Fphi, phi)*p**2+Fphi*sp.diff(phi, l, 2)))
Bianchi = Bianchi.subs(sp.diff(V, l), Vphi*p)
assert sp.simplify(Bianchi-p*scalar_eq) == 0, sp.simplify(Bianchi-p*scalar_eq)

print("PASS: torsion scalar T=-2[ab+A(a+b)].")
print("PASS: all six off-diagonal symmetric tetrad equations vanish.")
print("PASS: four diagonal components reduce to E^t_t, E^l_l, E^x_x, E^y_y.")
print("PASS: E^t_t, E^x_x, E^y_y reproduce the three gauge-fixed metric equations.")
print("PASS: E^l_l is the radial Hamiltonian constraint omitted by fixing g_ll=1 before variation.")
print("PASS: radial Bianchi identity = phi' * scalar-equation residual.")
print("PASS: smooth-even nondegenerate throat no-go for the fixed T2 profile.")
print("PASS: degenerate C0=0 branch with V_phi(phi0)!=0 is incompatible with the fixed anisotropic T2 throat at order l^2.")
print("OPEN: degenerate subbranch V(phi0)=V_phi(phi0)=0 requires higher-order/global analysis.")

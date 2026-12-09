#!/usr/bin/env python3
"""Exact audit of the Vesica/Eisenstein/C6/kappa7 bridge.

K = Q(s,t), s^2=3, t^3+t^2-2t-1=0.
sigma(s)=-s, sigma(t)=t^2-2.  Basis: 1,t,t^2,s,st,st^2.

The embedding matrix E sends power-basis coordinates to the six real
embeddings y_j=sigma^j(x).  It proves the exact identity
    E M_kappa = diag(sigma^j(kappa)) E,
so the diagonal six-orbit operator is exactly the transported multiplication
operator, once the orbit labels are ordered by these six embeddings.
"""
from __future__ import annotations

import sympy as sp

x = sp.symbols("x")
ZERO = sp.Integer(0)
I6 = sp.eye(6)
one = sp.Matrix([1, 0, 0, 0, 0, 0])
t_basis = sp.Matrix([0, 1, 0, 0, 0, 0])
s_basis = sp.Matrix([0, 0, 0, 1, 0, 0])


def mul_t(a, b):
    c = [ZERO] * 5
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            c[i + j] += ai * bj
    # t^3 = 1 + 2t - t^2; reduce t^4 before t^3.
    for k in range(4, 2, -1):
        q = c[k]
        c[k - 3] += q
        c[k - 2] += 2 * q
        c[k - 1] -= q
    return [sp.simplify(c[i]) for i in range(3)]


def mul(a, b):
    a0, a1 = list(a[:3]), list(a[3:])
    b0, b1 = list(b[:3]), list(b[3:])
    c00, c01 = mul_t(a0, b0), mul_t(a0, b1)
    c10, c11 = mul_t(a1, b0), mul_t(a1, b1)
    return sp.Matrix(
        [sp.simplify(c00[i] + 3 * c11[i]) for i in range(3)]
        + [sp.simplify(c01[i] + c10[i]) for i in range(3)]
    )


def power(a, n):
    out = one
    for _ in range(n):
        out = mul(out, a)
    return out


# Correct field automorphism: apply sigma to BOTH factors in st and st^2.
t_image = sp.Matrix([-2, 0, 1, 0, 0, 0])
s_image = -s_basis
sigma = sp.Matrix.hstack(
    one,
    t_image,
    power(t_image, 2),
    s_image,
    mul(s_image, t_image),
    mul(s_image, power(t_image, 2)),
)
assert sigma**6 == I6
assert sigma**3 == sp.diag(1, 1, 1, -1, -1, -1)

kappa = sp.Matrix([0, 0, 0, 1, 2, -2])
def multiplication_matrix(a):
    return sp.Matrix.hstack(*[mul(a, I6[:, j]) for j in range(6)])

M = multiplication_matrix(kappa)
assert sp.factor(M.charpoly(x).as_expr()) == x**6 - 249*x**4 + 171*x**2 - 27
assert M.det() == -27
assert sp.trace(M) == 0

# Exact trace metric in the power basis.
basis = [I6[:, j] for j in range(6)]
G = sp.Matrix(
    6, 6,
    lambda i, j: sp.trace(multiplication_matrix(mul(basis[i], basis[j]))),
)
G_expected = sp.Matrix([
    [6, -2, 10, 0, 0, 0],
    [-2, 10, -8, 0, 0, 0],
    [10, -8, 26, 0, 0, 0],
    [0, 0, 0, 18, -6, 30],
    [0, 0, 0, -6, 30, -24],
    [0, 0, 0, 30, -24, 78],
])
assert G == G_expected
assert [G[:i, :i].det() for i in range(1, 7)] == [
    6, 56, 392, 7056, 197568, 4148928
]

# Verify that sigma is a genuine field isometry and M is self-adjoint.
assert sigma.T * G * sigma == G
assert M.T * G == G * M

# Rational central idempotents of Q[C6]: 1, sign, Phi_6, Phi_3.
powers = [sigma**j for j in range(6)]
P_triv = sum(powers, sp.zeros(6)) / 6
P_sign = sum([((-1)**j) * powers[j] for j in range(6)], sp.zeros(6)) / 6
P_phi6 = (2*I6 + powers[1] - powers[2] - 2*powers[3] - powers[4] + powers[5]) / 6
P_phi3 = (2*I6 - powers[1] - powers[2] + 2*powers[3] - powers[4] - powers[5]) / 6
Ps = [P_triv, P_sign, P_phi6, P_phi3]
assert [P.rank() for P in Ps] == [1, 1, 2, 2]
assert sum(Ps, sp.zeros(6)) == I6
for i in range(4):
    for j in range(4):
        assert Ps[i] * Ps[j] == (Ps[i] if i == j else sp.zeros(6))
assert P_phi6 * (sigma**2 - sigma + I6) == sp.zeros(6)

# Antipodal grading: kappa multiplication is odd and exchanges the two
# three-dimensional parity sectors.
S = sigma**3
assert S * M * S == -M
P_minus = P_sign + P_phi6
P_plus = P_triv + P_phi3
assert S * P_minus == -P_minus
assert S * P_plus == P_plus
assert P_plus * M * P_plus == sp.zeros(6)
assert P_minus * M * P_minus == sp.zeros(6)
assert (P_plus * M * P_minus).rank() == 3
assert (P_minus * M * P_plus).rank() == 3
assert (P_plus * M * P_phi6).rank() == 2
assert P_phi6 * M * P_phi6 == sp.zeros(6)

# Eisenstein lattice Z[zeta_6], with zeta_6^2-zeta_6+1=0.
A6 = sp.Matrix([[0, -1], [1, 1]])
H_hex = sp.Matrix([[1, sp.Rational(1, 2)], [sp.Rational(1, 2), 1]])
B_embed = sp.Matrix([[1, sp.Rational(1, 2)], [0, sp.sqrt(3)/2]])
R60 = sp.Matrix([
    [sp.Rational(1, 2), -sp.sqrt(3)/2],
    [sp.sqrt(3)/2, sp.Rational(1, 2)],
])
assert A6**6 == sp.eye(2)
assert A6**3 == -sp.eye(2)
assert A6.T * H_hex * A6 == H_hex
assert sp.simplify(B_embed * A6 * B_embed.inv() - R60) == sp.zeros(2)

# Exact embedding intertwiner.  E[j,i] is sigma^j(b_i), represented as
# a six-vector in K.  Lambda[j] is sigma^j(kappa).  All identities below
# are checked in the quotient algebra, without floating-point arithmetic.
E = [[sigma**j * basis[i] for i in range(6)] for j in range(6)]
Lambda = [sigma**j * kappa for j in range(6)]

for j in range(6):
    for col in range(6):
        lhs = sp.zeros(6, 1)
        for i in range(6):
            lhs += M[i, col] * E[j][i]
        rhs = mul(Lambda[j], E[j][col])
        assert lhs == rhs

# E^T E is the trace Gram matrix: sum over the six real embeddings.
for i in range(6):
    for j in range(6):
        total = sp.zeros(6, 1)
        for r in range(6):
            total += mul(E[r][i], E[r][j])
        assert total == G[i, j] * one

# Hence E is invertible (det(E)^2=det(G)>0), and
# E M E^{-1}=diag(sigma^j(kappa)) exactly.
assert G.det() == 4148928

# Numerical display only: the exact algebraic identities above do not rely
# on these decimal approximations.
t0 = 2 * sp.cos(2 * sp.pi / 7)
s0 = sp.sqrt(3)
def evaluate(v):
    return sp.N(
        v[0] + v[1]*t0 + v[2]*t0**2
        + v[3]*s0 + v[4]*s0*t0 + v[5]*s0*t0**2,
        18,
    )
eigenvalues = [evaluate(v) for v in Lambda]
expected = [
    sp.N(sp.Float("0.665181890014943623112619680691"), 18),
    sp.N(sp.Float("0.495727255167483870110000000000"), 18),
    sp.N(sp.Float("-15.7579119029673553950000000000"), 18),
    sp.N(sp.Float("-0.665181890014943623112619680691"), 18),
    sp.N(sp.Float("-0.495727255167483870110000000000"), 18),
    sp.N(sp.Float("15.7579119029673553950000000000"), 18),
]
assert all(abs(eigenvalues[i] - expected[i]) < sp.Float("1e-16") for i in range(6))

print("VESICA_EISENSTEIN_C6_KAPPA7_AUDIT=PASS")
print("sigma_is_field_automorphism_order=6; sigma^3=antipodal")
print("kappa_charpoly=x^6-249*x^4+171*x^2-27")
print("trace_metric_det=4148928; positive_definite=True")
print("Q[C6]_isotypic_dimensions=1+1+2(Phi6)+2(Phi3)")
print("Eisenstein_Phi6_action=rotation_60_degrees; ROT^3=-I")
print("kappa_self_adjoint=True; S*M_kappa*S=-M_kappa")
print("parity_blocks_rank=3,3; Vesica_to_opposite_sector_rank=2")
print("EXACT_EMBEDDING_INTERTWINER=PASS")
print("T_hex=E*M_kappa*E^{-1}=diag(sigma^j(kappa)), j=0..5")
print("embedding_eigenvalues=" + ", ".join(str(v) for v in eigenvalues))

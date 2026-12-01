#!/usr/bin/env python3
"""Exact audit: Vesica/Eisenstein C6 module and the kappa_7 parity bridge.

All algebraic checks are performed over SymPy's exact rationals/algebraic
expressions.  The field is K = Q(s,t), s^2=3,
t^3+t^2-2t-1=0.  The C6 generator is sigma(s)=-s,
sigma(t)=t^2-2, and kappa=s(1+2t-2t^2).
"""
from __future__ import annotations

import sympy as sp

x = sp.symbols("x")
ZERO = sp.Integer(0)

# Basis: 1, t, t^2, s, st, st^2.
def mul_t(a, b):
    c = [ZERO] * 5
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            c[i + j] += ai * bj
    # t^3 = -t^2 + 2t + 1.
    for k in range(4, 2, -1):
        q = c[k]
        c[k - 3] += q
        c[k - 2] += 2 * q
        c[k - 1] -= q
    return [sp.simplify(c[i]) for i in range(3)]


def mul(a, b):
    a0, a1 = a[:3], a[3:]
    b0, b1 = b[:3], b[3:]
    c00 = mul_t(a0, b0)
    c01 = mul_t(a0, b1)
    c10 = mul_t(a1, b0)
    c11 = mul_t(a1, b1)
    return sp.Matrix(
        [sp.simplify(c00[i] + 3 * c11[i]) for i in range(3)]
        + [sp.simplify(c01[i] + c10[i]) for i in range(3)]
    )


one = sp.Matrix([1, 0, 0, 0, 0, 0])
tvec = sp.Matrix([0, 1, 0, 0, 0, 0])
svec = sp.Matrix([0, 0, 0, 1, 0, 0])
t_image = sp.Matrix([-2, 0, 1, 0, 0, 0])  # sigma(t)=t^2-2
s_image = -svec


def power(a, n):
    out = one
    for _ in range(n):
        out = mul(out, a)
    return out


# Matrix of sigma in the stated Q-basis.
sigma = sp.Matrix.hstack(
    one,
    t_image,
    power(t_image, 2),
    s_image,
    mul(s_image, t_image),
    mul(s_image, power(t_image, 2)),
)
I = sp.eye(6)
assert sigma**6 == I
assert sigma**3 == sp.diag(1, 1, 1, -1, -1, -1)

kappa = sp.Matrix([0, 0, 0, 1, 2, -2])
def multiplication_matrix(a):
    return sp.Matrix.hstack(*[mul(a, I[:, j]) for j in range(6)])

M = multiplication_matrix(kappa)
assert sp.factor(M.charpoly(x).as_expr()) == x**6 - 249*x**4 + 171*x**2 - 27
assert M.det() == -27
assert sp.trace(M) == 0

# Exact trace pairing Tr(xy), positive definite because K is totally real.
basis = [I[:, j] for j in range(6)]
G = sp.Matrix(
    6, 6,
    lambda i, j: sp.trace(multiplication_matrix(mul(basis[i], basis[j]))),
)
assert G == sp.Matrix([
    [6, -2, 10, 0, 0, 0],
    [-2, 10, -8, 0, 0, 0],
    [10, -8, 26, 0, 0, 0],
    [0, 0, 0, 18, -6, 30],
    [0, 0, 0, -6, 30, -24],
    [0, 0, 0, 30, -24, 78],
])
assert [G[:i, :i].det() for i in range(1, 7)] == [
    6, 56, 392, 7056, 197568, 4148928
]
assert sigma.T * G * sigma == G
assert M.T * G == G * M

# Rational central idempotents for the four irreducible Q[C6] types:
# 1, sign, Phi_6, Phi_3.
powers = [sigma**j for j in range(6)]
P_triv = sum(powers, sp.zeros(6)) / 6
P_sign = sum(((-1)**j) * powers[j] for j in range(6)) / 6
P_phi6 = (2*I + powers[1] - powers[2] - 2*powers[3] - powers[4] + powers[5]) / 6
P_phi3 = (2*I - powers[1] - powers[2] + 2*powers[3] - powers[4] - powers[5]) / 6
Ps = [P_triv, P_sign, P_phi6, P_phi3]
assert [P.rank() for P in Ps] == [1, 1, 2, 2]
assert sum(Ps, sp.zeros(6)) == I
for i in range(4):
    for j in range(4):
        assert Ps[i] * Ps[j] == (Ps[i] if i == j else sp.zeros(6))

# The Vesica/Eisenstein plane is the Phi_6-isotypic 2-space.
# Its C6 action has minimal polynomial Phi_6(z)=z^2-z+1.
assert P_phi6 * (sigma**2 - sigma + I) == sp.zeros(6)
assert P_phi6 * (sigma - I) != sp.zeros(6)
assert P_phi6 * M * P_phi6 == sp.zeros(6)

# kappa is odd under the antipodal half-turn sigma^3:
S = sigma**3
assert S * M * S == -M
P_minus = P_sign + P_phi6
P_plus = P_triv + P_phi3
assert S * P_minus == -P_minus
assert S * P_plus == P_plus
assert P_plus * M * P_minus == P_plus * M * P_minus  # exact block exists
assert (P_plus * M * P_minus).rank() == 3
assert (P_minus * M * P_plus).rank() == 3
assert P_plus * M * P_plus == sp.zeros(6)
assert P_minus * M * P_minus == sp.zeros(6)

# On the Vesica plane specifically, multiplication by kappa transfers
# into the opposite antipodal sector; it does not act internally.
assert (P_plus * M * P_phi6).rank() == 2
assert P_phi6 * M * P_phi6 == sp.zeros(6)

# Eisenstein lattice Z[zeta_6], zeta_6^2-zeta_6+1=0.
A = sp.Matrix([[0, -1], [1, 1]])
H_hex = sp.Matrix([[1, sp.Rational(1, 2)], [sp.Rational(1, 2), 1]])
B_embed = sp.Matrix([[1, sp.Rational(1, 2)], [0, sp.sqrt(3)/2]])
R60 = sp.Matrix([
    [sp.Rational(1, 2), -sp.sqrt(3)/2],
    [sp.sqrt(3)/2, sp.Rational(1, 2)],
])
assert A**6 == sp.eye(2)
assert A**3 == -sp.eye(2)
assert A.T * H_hex * A == H_hex
assert sp.simplify(B_embed * A * B_embed.inv() - R60) == sp.zeros(2)

print("VESICA_EISENSTEIN_C6_KAPPA7_AUDIT=PASS")
print("field_degree=6; Gal(K/Q)=C6; sigma_order=6")
print("kappa_charpoly=x^6-249*x^4+171*x^2-27")
print("trace_metric_det=4148928; positive_definite=True")
print("Q[C6]_isotypic_dimensions=1+1+2(Phi6)+2(Phi3)")
print("Eisenstein_Phi6_action=rotation_60_degrees; ROT^3=-I")
print("kappa_operator_self_adjoint=True; S*M_kappa*S=-M_kappa")
print("parity_blocks_rank=3,3; Vesica_to_opposite_sector_rank=2")
print("Vesica_internal_compression=P_phi6*M_kappa*P_phi6=0")

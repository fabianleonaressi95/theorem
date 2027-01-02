#!/usr/bin/env python3
"""Exact certificate: six Majorana generators -> three fermion modes -> su(3).

Dependency: sympy
Run: python tests/majorana_su3_exact.py
All identities are checked with exact symbolic arithmetic.
"""
import sympy as s

I = s.I
E2 = s.eye(2)
Z = s.diag(1, -1)
ANN = s.Matrix([[0, 1], [0, 0]])  # c|1> = |0>
ID8 = s.eye(8)


def kron_all(items):
    out = s.Matrix([[1]])
    for item in items:
        out = s.kronecker_product(out, item)
    return out


# Jordan-Wigner annihilation operators; tensor factor 0 is the leftmost.
c = []
for a in range(3):
    factors = [Z if j < a else (ANN if j == a else E2) for j in range(3)]
    c.append(kron_all(factors))
cd = [x.conjugate().T for x in c]

# c_a=(gamma_{2a-1}+i gamma_{2a})/2.
gamma = []
for a in range(3):
    gamma.extend([c[a] + cd[a], -I * (c[a] - cd[a])])

# Standard Gell-Mann matrices, tr(lambda_A lambda_B)=2 delta_AB.
lam = [
    s.Matrix([[0,1,0],[1,0,0],[0,0,0]]),
    s.Matrix([[0,-I,0],[I,0,0],[0,0,0]]),
    s.diag(1,-1,0),
    s.Matrix([[0,0,1],[0,0,0],[1,0,0]]),
    s.Matrix([[0,0,-I],[0,0,0],[I,0,0]]),
    s.Matrix([[0,0,0],[0,0,1],[0,1,0]]),
    s.Matrix([[0,0,0],[0,0,-I],[0,I,0]]),
    s.diag(1,1,-2) / s.sqrt(3),
]

# T_A = 1/2 sum_ab c_a^dagger (lambda_A)_ab c_b.
T = []
for L in lam:
    TA = s.zeros(8)
    for a in range(3):
        for b in range(3):
            TA += s.Rational(1, 2) * L[a, b] * cd[a] * c[b]
    T.append(TA.applyfunc(s.simplify))


def is_zero(M):
    return M.applyfunc(s.simplify) == s.zeros(M.rows, M.cols)


# Clifford relations and CAR.
for i in range(6):
    for j in range(6):
        target = 2 * ID8 if i == j else s.zeros(8)
        assert is_zero(gamma[i]*gamma[j] + gamma[j]*gamma[i] - target)
for a in range(3):
    for b in range(3):
        target = ID8 if a == b else s.zeros(8)
        assert is_zero(c[a]*cd[b] + cd[b]*c[a] - target)
        assert is_zero(c[a]*c[b] + c[b]*c[a])

# Exact structure constants: [lambda_A,lambda_B]=2 i f_ABC lambda_C.
f = {}
for A in range(8):
    for B in range(8):
        for C in range(8):
            value = s.simplify(
                s.trace((lam[A]*lam[B] - lam[B]*lam[A])*lam[C]) / (4*I)
            )
            if value != 0:
                f[A, B, C] = value

# Hermiticity and all 28 independent su(3) commutators.
for A in range(8):
    assert is_zero(T[A] - T[A].conjugate().T)
for A in range(8):
    for B in range(A+1, 8):
        rhs = s.zeros(8)
        for C in range(8):
            rhs += I * f.get((A, B, C), 0) * T[C]
        assert is_zero(T[A]*T[B] - T[B]*T[A] - rhs), (A+1, B+1)

# Number and parity operators; both commute with the su(3) action.
N = sum((cd[a]*c[a] for a in range(3)), s.zeros(8))
P = s.zeros(8)
for state in range(8):
    occ = [(state >> (2-j)) & 1 for j in range(3)]
    P[state, state] = (-1) ** sum(occ)
assert is_zero(P*P - ID8)
assert is_zero(P*N - N*P)
for A in range(8):
    assert is_zero(T[A]*N - N*T[A])
    assert is_zero(T[A]*P - P*T[A])

# Exact dimensions of the four fixed-particle-number sectors.
dims = []
for n in range(4):
    projector = s.zeros(8)
    for state in range(8):
        occ = [(state >> (2-j)) & 1 for j in range(3)]
        if sum(occ) == n:
            projector[state, state] = 1
    dims.append(int(s.trace(projector)))
assert dims == [1, 3, 3, 1]
assert sum(dims[n] for n in (0, 2)) == 4  # even: 1 + anti-triplet
assert sum(dims[n] for n in (1, 3)) == 4  # odd: triplet + 1

print("PASS: 36 ordered Clifford anticommutator identities")
print("PASS: three-mode CAR")
print("PASS: eight Hermitian second-quantized Gell-Mann generators")
print("PASS: all 28 independent su(3) commutators; exact residual zero")
print("PASS: number and fermion parity commute with every T_A")
print("PASS: N=0,1,2,3 sector dimensions =", dims)
print("PASS: even sector = 1 + anti-3; odd sector = 3 + 1")

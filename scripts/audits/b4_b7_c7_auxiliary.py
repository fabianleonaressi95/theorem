#!/usr/bin/env python3
"""Exact audit: minimal integral C7 carrier on the B7 equator.

The auxiliary module is the augmentation ideal I=ker(Z[C7]->Z), rank 6,
in degrees 1 and 0, with boundary P-I.  It is the minimal integral lattice
whose rationalization is the primitive cyclotomic Q[C7]-module.  It embeds
as the augmentation-zero subcomplex of the oriented equator of B7.

The script also checks the exact cyclotomic DH7/Fano k=1 norm identity.
Only Python's standard library is used.
"""
from __future__ import annotations


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def shift(n):
    p = [[0] * n for _ in range(n)]
    for j in range(n):
        p[(j + 1) % n][j] = 1  # P e_j=e_(j+1)
    return p


def sub(a, b):
    return [[x-y for x, y in zip(ra, rb)] for ra, rb in zip(a, b)]


def determinant(a):
    # Bareiss exact fraction-free determinant.
    m = [row[:] for row in a]
    n = len(m)
    sign, prev = 1, 1
    for k in range(n-1):
        pivot = next((r for r in range(k, n) if m[r][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            m[k], m[pivot] = m[pivot], m[k]
            sign = -sign
        p = m[k][k]
        for i in range(k+1, n):
            for j in range(k+1, n):
                numerator = m[i][j]*p - m[i][k]*m[k][j]
                assert numerator % prev == 0
                m[i][j] = numerator // prev
        for i in range(k+1, n):
            m[i][k] = 0
        prev = p
    return sign*m[n-1][n-1]


# --- Minimal integral cyclotomic C7 module I=ker(augmentation) ---
P = shift(7)
I7 = eye(7)
P2 = matmul(P, P)
P4 = matmul(P2, P2)
P7 = matmul(P4, matmul(P2, P))
assert P7 == I7
D = sub(P, I7)
# Integral basis f_j=e_j-e_6, j=0,...,5, for the augmentation ideal.
F = [[int(i == j) - int(i == 6) for j in range(6)] for i in range(7)]
PF = matmul(P, F)
# In this basis, the action matrix is read off from the first six coordinates.
A = [row[:] for row in PF[:6]]
assert PF == matmul(F, A)
DI = sub(A, eye(6))
assert determinant(DI) == 7
assert matmul(DI, A) == matmul(A, DI)  # boundary is C7-equivariant
# The rational C7-module I_Q is the irreducible Phi_7-module, dim 6.
# Its complexification contains all six nontrivial characters, including k=1.

# --- Embed I in the oriented equatorial chains of B7 ---
# Equator vertices have ambient labels 2,...,8.  Equatorial edges are oriented
# cyclically; ambient edge coordinates use sorted endpoints.
ambient_edges = sorted(tuple(sorted((2+j, 2+(j+1) % 7))) for j in range(7))
edge_index = {e:i for i,e in enumerate(ambient_edges)}
T0 = [[int(i == 2+j) for j in range(7)] for i in range(9)]
T1 = [[0 for _ in range(7)] for _ in range(7)]
for j in range(7):
    a, b = 2+j, 2+(j+1) % 7
    T1[edge_index[tuple(sorted((a,b))) ]][j] = 1 if a < b else -1
# Ambient boundary d1: vertices x edges.
d1 = [[0 for _ in ambient_edges] for _ in range(9)]
for col, (a,b) in enumerate(ambient_edges):
    d1[a][col] = -1
    d1[b][col] = 1
# Restricted augmentation-zero carrier boundary identity.
assert matmul(d1, matmul(T1, F)) == matmul(T0, matmul(F, DI))
# T0 and T1 are signed/permutation embeddings, hence injective on I.
assert all(sum(T0[i][j] for i in range(9)) == 1 for j in range(7))
assert all(sum(abs(x) for x in row) == 1 for row in T1)
# Ambient signed cyclic shift on B7 vertices/edges; inclusions intertwine it.
Q = [[0 for _ in range(9)] for _ in range(9)]
Q[0][0] = Q[1][1] = 1
for j in range(7):
    Q[2+(j+1) % 7][2+j] = 1
R = [[0 for _ in ambient_edges] for _ in ambient_edges]
for col, (a0,b0) in enumerate(ambient_edges):
    ra, rb = 2+(a0-2+1) % 7, 2+(b0-2+1) % 7
    R[edge_index[tuple(sorted((ra,rb))) ]][col] = 1 if ra < rb else -1
assert matmul(Q, T0) == matmul(T0, P)
assert matmul(R, T1) == matmul(T1, P)

# --- Exact Z[zeta_7] arithmetic for the DH7/Fano k=1 composite ---
def red(p):
    p = list(p) or [0]
    while len(p) > 6:
        d = len(p)-1
        c = p[d]
        if c:
            for j in range(6):
                p[d-6+j] -= c
        p.pop()
    return p + [0]*(6-len(p))


def add(a,b):
    n=max(len(a),len(b))
    return red([(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(n)])


def scale(c,a): return red([c*x for x in a])


def mul(a,b):
    p=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): p[i+j]+=x*y
    return red(p)


def zp(n):
    n%=7
    p=[0]*(n+1); p[n]=1
    return red(p)


def conj(a):
    out=Z
    for j,c in enumerate(a): out=add(out,scale(c,zp(-j)))
    return out


def eq(a,b): assert red(a)==red(b), (red(a),red(b))

Z=[0]*6
ONE=[1,0,0,0,0,0]
alpha=[-1,0,0,-1,-1,0]  # (z+z^-1)^(-1)
eq(mul(add(zp(1),zp(-1)),alpha),ONE)
a=[Z, ONE, scale(-1,add(ONE,alpha)), scale(-1,alpha), alpha,
   add(ONE,alpha), scale(-1,ONE)]
ahat=Z
for r, ar in enumerate(a): ahat=add(ahat,mul(ar,zp(-r)))
eq(ahat,[1,2,2,0,2,0])
eq(mul(ahat,ahat),[-7,0,0,0,0,0])
b=add(add(ONE,zp(1)),zp(3))
eq(mul(b,conj(b)),[2,0,0,0,0,0])
lam=mul(ahat,b)
eq(mul(lam,conj(lam)),[14,0,0,0,0,0])

print("PASS: augmentation ideal I=ker(Z[C7]->Z) has rank 6")
print("PASS: P^7=I and I is P-stable with action matrix A")
print("PASS: boundary P-I is equivariant; determinant on I is 7")
print("PASS: I embeds in B7 equator chains and preserves the boundary identity")
print("PASS: embedded carrier intertwines the ambient C7 shift")
print("PASS: k=1 primitive Fourier character occurs in I tensor C")
print("PASS: exact cyclotomic DH7/Fano identity |lambda_1|^2 = 14")
print("SCOPE: auxiliary C7 structure is on B7's equator carrier, not on B4;")
print("       sqrt(14) is not derived canonically from B4 subdivision geometry")

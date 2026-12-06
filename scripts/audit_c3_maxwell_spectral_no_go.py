#!/usr/bin/env python3
"""Exact rational audit of the C3-symmetric reciprocal three-phase no-go theorem."""
from fractions import Fraction as Q

def mm(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B)))
             for j in range(len(B[0]))] for i in range(len(A))]

def add(A, B):
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))]
            for i in range(len(A))]

def scale(c, A):
    return [[c*x for x in row] for row in A]

def eye(n):
    return [[Q(int(i == j)) for j in range(n)] for i in range(n)]

def zero(n, m):
    return [[Q(0) for _ in range(m)] for _ in range(n)]

I = eye(3)
J = [[Q(1) for _ in range(3)] for _ in range(3)]
P0 = scale(Q(1,3), J)
Pbal = add(I, scale(Q(-1,3), J))
assert mm(P0, P0) == P0
assert mm(Pbal, Pbal) == Pbal
assert mm(P0, Pbal) == zero(3,3)
assert add(P0, Pbal) == I

# Cyclic shift; all C3-commuting matrices are circulant.
S = [[Q(0),Q(1),Q(0)],
     [Q(0),Q(0),Q(1)],
     [Q(1),Q(0),Q(0)]]

for a,b in ((Q(2),Q(1)), (Q(5,2),Q(-1,3)), (Q(0),Q(7))):
    M = [[a,b,b],[b,a,b],[b,b,a]]
    assert mm(M,S) == mm(S,M)
    assert M == add(scale(a-b,I), scale(b,J))
    assert mm(M,P0) == scale(a+2*b,P0)
    assert mm(M,Pbal) == scale(a-b,Pbal)

# Canonical three-phase cycle.
B = [[Q(1),Q(-1),Q(0)],
     [Q(0),Q(1),Q(-1)],
     [Q(-1),Q(0),Q(1)]]
BT = [[B[j][i] for j in range(3)] for i in range(3)]
L3 = mm(BT,B)
assert L3 == scale(Q(3),Pbal)

# Its two balanced eigenvalues coincide; cannot equal diag(0,4,6).
Lred = [[Q(0),Q(0),Q(0)],
        [Q(0),Q(4),Q(0)],
        [Q(0),Q(0),Q(6)]]
assert L3 != Lred
assert L3 != [[Q(0),Q(0),Q(0)],
               [Q(0),Q(4),Q(0)],
               [Q(0),Q(0),Q(4)]]
assert Lred[1][1] != Lred[2][2]

print("PASS: P0 and Pbal are orthogonal complementary projectors")
print("PASS: every tested reciprocal C3-symmetric phase matrix has spectrum {a+2b,a-b,a-b}")
print("PASS: canonical phase-cycle Laplacian = 3 Pbal, spectrum {0,3,3}")
print("PASS: distinct reduced spectrum {0,4,6} is excluded by exact C3 symmetry + reciprocity")
print("SCOPE: no-go applies to homogeneous reciprocal 3x3 phase operators; enlarged Maxwell state spaces remain open.")

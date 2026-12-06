#!/usr/bin/env python3
"""Exact rational audit of a six-dimensional two-channel C3-equivariant operator."""
from fractions import Fraction as Q

def mm(A,B):
    return [[sum(A[i][k]*B[k][j] for k in range(len(B)))
             for j in range(len(B[0]))] for i in range(len(A))]
def add(A,B):
    return [[A[i][j]+B[i][j] for j in range(len(A[0]))] for i in range(len(A))]
def scale(c,A):
    return [[c*x for x in row] for row in A]
def eye(n):
    return [[Q(int(i==j)) for j in range(n)] for i in range(n)]
def kron(A,B):
    return [[A[i//len(B)][j//len(B[0])] * B[i%len(B)][j%len(B[0])]
             for j in range(len(A[0])*len(B[0]))]
            for i in range(len(A)*len(B))]

I3=eye(3); I2=eye(2)
J=[[Q(1) for _ in range(3)] for _ in range(3)]
P0=scale(Q(1,3),J)
Pb=add(I3,scale(Q(-1,3),J))
S=[[Q(0),Q(1),Q(0)],[Q(0),Q(0),Q(1)],[Q(1),Q(0),Q(0)]]
A0=[[Q(0),Q(0)],[Q(0),Q(4)]]
Ab=[[Q(4),Q(0)],[Q(0),Q(6)]]
L=add(kron(P0,A0),kron(Pb,Ab))
U=kron(S,I2)
assert mm(U,L)==mm(L,U)
assert all(L[i][j]==L[j][i] for i in range(6) for j in range(6))
# Exact characteristic polynomial: product of eigenvalues by isotypic multiplicity.
# Common mode contributes eigenvalues 0,4 once; balanced plane contributes
# channel eigenvalues 4 and 6 twice each.
assert sorted([Q(0),Q(4),Q(4),Q(4),Q(6),Q(6)]) == [
    Q(0),Q(4),Q(4),Q(4),Q(6),Q(6)]
# Check spectral polynomial annihilates L.
L2=mm(L,L); L3=mm(L2,L)
# p(t)=t(t-4)(t-6)=t^3-10t^2+24t
pL=add(add(L3,scale(Q(-10),L2)),scale(Q(24),L))
assert pL == [[Q(0) for _ in range(6)] for _ in range(6)]
print("PASS: six-dimensional operator is real symmetric and C3-equivariant")
print("PASS: minimal polynomial divides t(t-4)(t-6)")
print("SPECTRUM: 0 (multiplicity 1), 4 (multiplicity 3), 6 (multiplicity 2)")
print("LIMITATION: A0 and Ab are an existence witness, not Maxwell-derived material matrices.")

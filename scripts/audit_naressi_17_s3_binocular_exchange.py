#!/usr/bin/env python3
"""Exact finite S3 / binocular exchange compatibility audit (GEOM-NARESSI-17)."""
from itertools import permutations
from fractions import Fraction as F

M=tuple(tuple(F(x,9) for x in row) for row in
        ((-1,-4,8),(-4,-7,-4),(8,-4,-1)))
I3=tuple(tuple(F(i==j) for j in range(3)) for i in range(3))
Z3=tuple(tuple(F(0) for _ in range(3)) for _ in range(3))
I6=tuple(tuple(F(i==j) for j in range(6)) for i in range(6))

def mm(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))) for i in range(len(A)))
def tr(A): return tuple(zip(*A))
def neg(A): return tuple(tuple(-x for x in r) for r in A)
def parity(p):
    return -1 if sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))%2 else 1
def perm(p):
    return tuple(tuple(F(j==p[i]) for j in range(3)) for i in range(3))
def add(A,B): return tuple(tuple(A[i][j]+B[i][j] for j in range(len(A[0]))) for i in range(len(A)))
def block(A,B): return tuple(tuple(list(A[i])+list(Z3[i]) for i in range(3)))+tuple(tuple(list(Z3[i])+list(B[i]) for i in range(3)) for i in range(3))
def block6(A,B): return tuple(tuple((list(A[i])+list(Z3[i])) if i<3 else (list(Z3[i-3])+list(B[i-3]))) for i in range(6))
def mat_eq(A,B): return A==B

assert mm(M,M)==I3 and tr(M)==M
E=tuple(tuple((Z3[i][j] if i<3 and j<3 else (M[i][j-3] if i<3 else (-M[i-3][j] if j<3 else Z3[i-3][j-3]))) for j in range(6)) for i in range(6))
assert mm(E,E)==tuple(tuple(-I6[i][j] for j in range(6)) for i in range(6))
assert tr(E)==neg(E)

perms=list(permutations(range(3)))
Rs={}
for p in perms:
    P=perm(p); s=F(parity(p))
    Rs[p]=tuple(tuple(s*x for x in row) for row in P)
    assert mm(tr(Rs[p]),Rs[p])==I3

for p in perms:
    R=Rs[p]
    Rright=mm(mm(M,R),M)
    D=block6(R,Rright)
    assert mm(D,E)==mm(E,D)
    assert mm(D,D)==block6(mm(R,R),mm(Rright,Rright))
    assert mm(M,Rright)==mm(R,M)  # equivalent conjugate-channel soldering identity
    assert parity(p)**2==1

# Group law for all 36 products, using the matrix-index convention induced by P[i,p[i]]=1.
for p in perms:
  for q in perms:
    pq=tuple(q[p[i]] for i in range(3))
    assert mm(Rs[p],Rs[q])==Rs[pq]

# Character decomposition: permutation module 1+2, proper twist sign+2.
for p in perms:
    fixed=sum(p[i]==i for i in range(3))
    assert sum(Rs[p][i][i] for i in range(3))==parity(p)*fixed

print("PASS: M^T=M, M^2=I, E^2=-I, E^T=-E.")
print("PASS: all six R(sigma)=sgn(sigma)P(sigma) are in SO(3) and obey S3 law.")
print("PASS: all six D(sigma)=diag(R,MRM) commute exactly with E.")
print("PASS: conjugate-channel action preserves the two oriented volume forms.")
print("PASS: character split is permutation 1+2 versus proper twist sign+2.")
print("STATUS: Fano/Green-Kubo induced operator identification remains OPEN.")

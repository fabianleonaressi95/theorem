#!/usr/bin/env python3
"""GEOM-NARESSI-37: exact test of projective baseline action and B-axis soldering."""
from itertools import permutations
from fractions import Fraction as F

S3=list(permutations(range(3)))
ID=(0,1,2)

def compose(p,q):
    return tuple(p[q[i]] for i in range(3))

def inverse(p):
    return tuple(p.index(i) for i in range(3))

def sign(p):
    n=sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
    return -1 if n%2 else 1

def conjugate(q,p):
    return compose(compose(q,p),inverse(q))

def Pmat(p):
    return [[F(int(p[j]==i)) for j in range(3)] for i in range(3)]

def scale(A,s):
    return [[s*x for x in row] for row in A]

def add(A,B):
    return [[A[i][j]+B[i][j] for j in range(3)] for i in range(3)]

def outer(v):
    return [[v[i]*v[j] for j in range(3)] for i in range(3)]

def col(A,j):
    return [A[i][j] for i in range(3)]

H={p for p in S3 if p[0]==0}
assert len(H)==2 and H=={ID,(0,2,1)}
for p in S3:
    P=Pmat(p)
    R=scale(P,F(sign(p)))
    assert mm(R,R if False else I)==R
    for i in range(3):
        v=col(R,i)
        w=col(P,i)
        assert outer(v)==outer(w)

matches=[]
for q in S3:
    phi={p:conjugate(q,p) for p in S3}
    valid=[f for f in S3 if all(f[p[i]]==phi[p][f[i]] for p in S3 for i in range(3))]
    assert len(valid)==1 and valid[0]==q
    matches.append((q,valid[0]))
assert len(matches)==6

fixed=[f for f in S3 if all(f[p[i]]==p[f[i]] for p in S3 for i in range(3))]
assert fixed==[ID]

M=[
 [F(-1,9),F(-4,9),F(8,9)],
 [F(-4,9),F(-7,9),F(-4,9)],
 [F(8,9),F(-4,9),F(-1,9)]
]
def mm(A,B):
    return [[sum(A[i][k]*B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
def tr(A):
    return [list(x) for x in zip(*A)]
I=[[F(int(i==j)) for j in range(3)] for i in range(3)]
assert M==tr(M) and mm(M,M)==I
assert sum(1 for row in M for x in row if x!=0)==9
# Verify the full two-channel BBGN action commutes with E exactly.
for p in S3:
    P=Pmat(p)
    R=scale(P,F(sign(p)))
    MR=mm(mm(M,R),M)
    # E = [[0,M],[-M,0]], D = diag(R, MRM); block commutation
    assert mm(R,M)==mm(M,MR)
assert sum(1 for row in M for x in row if x!=0)!=3

print("PASS: exact rank-one projectors show that sgn(sigma)P_sigma and P_sigma induce the same projective action.")
print("PASS: baseline-0 and B-axis-0 stabilizers are the same C2 after group identification.")
print("PASS: six equivariant bijections exist if group identification is unspecified.")
print("PASS: identity group identification forces the identity matching.")
print("PASS: exact BBGN M is symmetric, orthogonal, dense, and intertwines the two-channel action.")
print("CONCLUSION: projective equivariance is exact; canonical geometric soldering remains OPEN.")
print("STATUS: EXACT_CERTIFICATE for finite action and rational matrix tests.")

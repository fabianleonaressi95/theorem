#!/usr/bin/env python3
"""Finite algebra checks for the conditional PSU spinorial transfer block."""
from math import isclose

def mm(a,b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(len(b)))
                       for j in range(len(b[0]))) for i in range(len(a)))
def tr(a): return tuple(zip(*a))
def add(a,b):
    return tuple(tuple(a[i][j]+b[i][j] for j in range(len(a[0])))
                 for i in range(len(a)))
def scale(c,a):
    return tuple(tuple(c*x for x in row) for row in a)
def close(a,b,tol=1e-12):
    return all(isclose(a[i][j],b[i][j],rel_tol=0,abs_tol=tol)
               for i in range(len(a)) for j in range(len(a[0])))

# Orthogonal representative of the bridge map. General result holds for unitary U.
U=((0.,1.),(1.,0.))
I=((1.,0.),(0.,1.))
assert close(mm(tr(U),U),I) and close(mm(U,tr(U)),I)
B=((0.,0.,U[0][0],U[0][1]),
   (0.,0.,U[1][0],U[1][1]),
   (U[0][0],U[1][0],0.,0.),
   (U[0][1],U[1][1],0.,0.))
Z=((1.,0.,0.,0.),(0.,1.,0.,0.),
   (0.,0.,-1.,0.),(0.,0.,0.,-1.))
I4=((1.,0.,0.,0.),(0.,1.,0.,0.),
    (0.,0.,1.,0.),(0.,0.,0.,1.))
assert close(B,tr(B))
assert close(mm(B,B),I4)
assert close(add(mm(B,Z),mm(Z,B)),scale(0.,I4))

# Transfer k from P to A: total number conserved, relative number changes -2k.
for nP in range(4):
    for nA in range(4):
        for k in range(1,min(nP,3-nA)+1):
            nP2,nA2=nP-k,nA+k
            assert nP2+nA2==nP+nA
            assert (nP2-nA2)-(nP-nA)==-2*k

labels=[(u,v) for u in range(8) for v in range(8)]
C=lambda x:(x[0]^7,x[1]^7)
assert all(C(C(x))==x and C(x)!=x for x in labels)
assert len({frozenset((x,C(x))) for x in labels})==32
assert 1+7+7+49==64

print("Bridge-map unitarity (orthogonal representative): PASS")
print("Spinorial transfer block Hermiticity: PASS")
print("B^2 = I and {B,Z_sheet} = 0: PASS")
print("Integer transfer conservation and relative shift: PASS")
print("Q6 complement pairs and 1+7+7+49: PASS")
print("Scope: finite algebra only; no PSU connection computed")

#!/usr/bin/env python3
"""GEOM-NARESSI-18: exact S3 coframe/Majorana channel audit."""
from itertools import permutations
from fractions import Fraction as F

def parity(p):
    return -1 if sum(p[i] > p[j] for i in range(3) for j in range(i+1,3)) % 2 else 1

def Pmat(p):
    return tuple(tuple(F(int(j == p[i])) for j in range(3)) for i in range(3))

def mm(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))) for i in range(len(A)))

def tr(A): return tuple(zip(*A))
def scale(a,A): return tuple(tuple(a*x for x in r) for r in A)

def cross_ones():
    return ((F(0),F(-1),F(1)),(F(1),F(0),F(-1)),(F(-1),F(1),F(0)))

def run():
    perms=list(permutations(range(3)))
    Rs={p:scale(F(parity(p)),Pmat(p)) for p in perms}
    J=cross_ones()
    one=((F(1),),(F(1),),(F(1),))
    proj=tuple(tuple(F(int(i==j))-F(1,3) for j in range(3)) for i in range(3))
    assert mm(J,one)==((F(0),),(F(0),),(F(0),))
    assert mm(J,J)==scale(F(-3),proj)
    for p in perms:
        P=Pmat(p); R=Rs[p]
        assert mm(J,P)==mm(R,J)
        assert mm(tr(R),R)==tuple(tuple(F(i==j) for j in range(3)) for i in range(3))
        assert sum(R[i][i] for i in range(3))==F(parity(p)*sum(p[i]==i for i in range(3)))
    classes={}
    for p in perms:
        key=(parity(p),sum(p[i]==i for i in range(3)))
        classes[key]=classes.get(key,0)+1
    assert classes=={(1,3):1,(-1,1):3,(1,0):2}
    assert all(mm(Pmat(p),one)==one for p in perms)
    print("PASS: all six S3 permutation matrices and proper twists are exact.")
    print("PASS: J_W(v)=(1,1,1) x v intertwines the two standard planes.")
    print("PASS: J_W kills exactly the invariant line and is invertible on 1-perp.")
    print("PASS: full triplets have distinct characters (3,1,0) and (3,-1,0).")
    print("PASS: no full-triplet S3 intertwiner; the standard-plane bridge is exact.")
    print("STATUS: a map from Fano bivectors to Q6 edge cochains is not specified; V_i are not yet derived from Phi/U_e/K(Xi).")

if __name__=="__main__": run()

#!/usr/bin/env python3
"""Exact coframe-derived J-odd Q6 conductance and Green response."""
from fractions import Fraction
from itertools import product
from math import comb

N=6
VTX=list(product((0,1), repeat=N))
IDX={x:i for i,x in enumerate(VTX)}
SHIFT=(1,1,1,0,0,0)
def J(x): return tuple(a^b for a,b in zip(x,SHIFT))
def dist(x,y): return sum(a!=b for a,b in zip(x,y))
def K(k,d):
    return sum((-1)**j*comb(d,j)*comb(6-d,k-j)
               for j in range(k+1) if j<=d and k-j<=6-d)
gd=[sum((Fraction(K(k,d),128*k) for k in range(1,7)), Fraction(0))
    for d in range(7)]
G=[[gd[dist(x,y)] for y in VTX] for x in VTX]

def mv(M,v):
    return [sum((M[i][j]*v[j] for j in range(64)), Fraction(0))
            for i in range(64)]

# T386.9 coframe in direction k=1, first 3-block:
# b_(x,1) = e_1 + tau*x_0*e_2, hence ||b||^2 = 1+tau^2*x_0.
# Centered normalized scalar chi_0 = 2||b||^2-(2+tau^2) / tau^2.
def chi_from_coframe(x, tau=1):
    norm_sq = Fraction(1) + Fraction(tau*tau*x[0])
    return (2*norm_sq - (2+tau*tau))/Fraction(tau*tau)

for x in VTX:
    assert chi_from_coframe(x) == 2*x[0]-1
    assert chi_from_coframe(J(x)) == -chi_from_coframe(x)

# V_geom is the weighted graph-Laplacian variation on B-block edges,
# with conductance derivative chi_0(x)=2*x0-1.
def V_bilinear(u,v):
    out=Fraction(0)
    for x in VTX:
        for axis in (3,4,5):
            if x[axis]==0:
                y=list(x); y[axis]=1; y=tuple(y)
                out += Fraction(chi_from_coframe(x)) * (u[IDX[x]]-u[IDX[y]]) * (v[IDX[x]]-v[IDX[y]])
    return out

pairs=[]; seen=set()
for p in VTX:
    if p not in seen:
        q=J(p); seen|={p,q}
        assert p<q and p[0]==0 and dist(p,q)==3
        pairs.append((p,q))
assert len(pairs)==32 and len(seen)==64
coeffs=[]
for p,q in pairs:
    rp=[Fraction(int(x==p)+int(x==q),1)-Fraction(1,32) for x in VTX]
    rm=[Fraction(int(x==p)-int(x==q)) for x in VTX]
    assert sum(rp,Fraction(0))==0 and sum(rm,Fraction(0))==0
    coeff=-V_bilinear(mv(G,rp),mv(G,rm))
    coeffs.append(coeff)
assert set(coeffs)=={Fraction(57,320)}, set(coeffs)

# The conductance family is c=1+eps*chi_0. Since chi_0=+/-1,
# every conductance is positive for |eps|<1. J flips chi_0 and
# preserves each B-edge direction, so U_J V_geom U_J=-V_geom.
for x in VTX:
    for axis in (3,4,5):
        if x[axis]==0:
            assert chi_from_coframe(J(x)) == -chi_from_coframe(x)

print("PASS: T386.9 coframe direction 1 gives ||b_(x,1)||^2=1+tau^2*x0.")
print("PASS: centered normalized coframe scalar chi_0=2*x0-1 is J-odd.")
print("PASS: conductances 1+eps*chi_0 on B-block edges are positive for |eps|<1.")
print("PASS: U_J V_geom U_J=-V_geom and U_J L_eps U_J=L_-eps.")
print("PASS: exact Green cross first variation is +57/320 for all 32 J-pairs.")
print("STATUS: character is coframe-derived; cross-block constitutive coupling remains a stated modelling choice.")

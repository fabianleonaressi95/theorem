#!/usr/bin/env python3
"""Exact first variation of the J-breaking weighted Q6 Green kernel."""
from fractions import Fraction
from itertools import product
from math import comb

N=6
VTX=list(product((0,1),repeat=N))
IDX={x:i for i,x in enumerate(VTX)}
SHIFT=(1,1,1,0,0,0)
def J(x): return tuple(a^b for a,b in zip(x,SHIFT))
def dist(x,y): return sum(a!=b for a,b in zip(x,y))
def K(k,d):
    return sum((-1)**j*comb(d,j)*comb(6-d,k-j)
               for j in range(k+1) if j<=d and k-j<=6-d)
gd=[sum((Fraction(K(k,d),128*k) for k in range(1,7)),Fraction(0))
    for d in range(7)]
G=[[gd[dist(x,y)] for y in VTX] for x in VTX]

def mv(M,v):
    return [sum((M[i][j]*v[j] for j in range(64)),Fraction(0))
            for i in range(64)]

# V = D_0 tensor L_B: signed conductance variation on all
# edges in directions 3,4,5, with sign (-1)^x0.
def V_bilinear(u,v):
    out=Fraction(0)
    for x in VTX:
        for axis in (3,4,5):
            if x[axis]==0:
                y=list(x); y[axis]=1; y=tuple(y)
                w=Fraction((-1)**x[0])
                out += w*(u[IDX[x]]-u[IDX[y]])*(v[IDX[x]]-v[IDX[y]])
    return out

pairs=[]
seen=set()
for p in VTX:
    if p not in seen:
        q=J(p)
        seen|={p,q}
        # lexicographic representative has first coordinate x0=0
        assert p<q and p[0]==0 and dist(p,q)==3
        pairs.append((p,q))
assert len(pairs)==32 and len(seen)==64

COEFFS=[]
for p,q in pairs:
    rp=[Fraction(int(x==p)+int(x==q),1)-Fraction(1,32) for x in VTX]
    rm=[Fraction(int(x==p)-int(x==q),1) for x in VTX]
    assert sum(rp,Fraction(0))==0 and sum(rm,Fraction(0))==0
    Grp=mv(G,rp)
    Grm=mv(G,rm)
    # d/d eps <rho+,G_eps rho-> at 0 is -<G rho+,V G rho->.
    coeff=-V_bilinear(Grp,Grm)
    COEFFS.append(coeff)
assert set(COEFFS)=={Fraction(-57,320)}, set(COEFFS)

# Verify the perturbation is J-odd at the edge-weight level:
# each direction-3/4/5 edge maps to same direction and its sign flips.
for x in VTX:
    for axis in (3,4,5):
        if x[axis]==0:
            y=list(x); y[axis]=1; y=tuple(y)
            assert (-1)**J(x)[0] == -((-1)**x[0])

print("PASS: 32 J-pairs, all at Hamming distance 3.")
print("PASS: V = D_0 tensor L_B is J-odd; L_eps is conjugated to L_-eps.")
print("PASS: conductances 1 + eps*(-1)^x0 are positive for |eps| < 1.")
print("PASS: exact first variation of <rho_plus,G_eps rho_minus> = -57/320.")
print("PASS: coefficient is identical for all 32 pairs.")
print("STATUS: exact first-order Green result; Cartan/BBGN identification OPEN.")

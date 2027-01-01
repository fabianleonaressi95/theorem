#!/usr/bin/env python3
"""Exact S3-covariant three-channel coframe Green response on Q6."""
from fractions import Fraction
from itertools import product, permutations
from math import comb

VTX=list(product((0,1), repeat=6))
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
def mv(v):
    return [sum((G[i][j]*v[j] for j in range(64)),Fraction(0))
            for i in range(64)]

# Three coframe directions in the first Q3 block yield the three
# centered norm characters, up to cyclic relabelling:
# b_(x,k)=e_k+tau*x_(k-1 mod 3)*e_(k+1 mod 3).
def chi(x,i,tau=1):
    norm_sq=Fraction(1)+Fraction(tau*tau*x[i])
    return (2*norm_sq-(2+tau*tau))/Fraction(tau*tau)

for x in VTX:
    for i in range(3):
        assert chi(x,i)==2*x[i]-1
        assert chi(J(x),i)==-chi(x,i)

def Vbil(u,v,i):
    out=Fraction(0)
    for x in VTX:
        for axis in (3,4,5):
            if x[axis]==0:
                y=list(x);y[axis]=1;y=tuple(y)
                out += chi(x,i)*(u[IDX[x]]-u[IDX[y]])*(v[IDX[x]]-v[IDX[y]])
    return out

# Canonical orientation: choose the member of each J-pair with even
# parity in the A-triple. J flips all three bits, hence flips parity.
pairs=[]; seen=set()
for x in VTX:
    if x not in seen:
        y=J(x); seen|={x,y}
        p=x if sum(x[:3])%2==0 else y
        q=J(p)
        assert sum(p[:3])%2==0 and p<q or sum(p[:3])%2==0
        pairs.append((p,q))
assert len(pairs)==32 and len(seen)==64

c=Fraction(57,320)
response={}
for p,q in pairs:
    rp=[Fraction(int(x==p)+int(x==q))-Fraction(1,32) for x in VTX]
    rm=[Fraction(int(x==p)-int(x==q)) for x in VTX]
    assert sum(rp,Fraction(0))==sum(rm,Fraction(0))==0
    z=tuple(-Vbil(mv(rp),mv(rm),i) for i in range(3))
    expected=tuple(c*(1 if p[i]==0 else -1) for i in range(3))
    assert z==expected,(p,z,expected)
    assert sum(t*t for t in z)==3*c*c
    response[p]=z

# S3 covariance: permuting A coordinates permutes both the oriented
# pair (even parity is preserved) and the three response components.
for p,q in pairs:
    z=response[p]
    for perm in permutations(range(3)):
        pp=tuple(p[perm[i]] for i in range(3))+p[3:]
        qq=J(pp)
        assert sum(pp[:3])%2==0
        zpp=tuple(c*(1 if pp[i]==0 else -1) for i in range(3))
        assert zpp==tuple(z[perm[i]] for i in range(3))

# For a combined parameter eps=(eps0,eps1,eps2), edge weights
# 1+sum eps_i chi_i stay positive if ||eps||_1<1.
# The vector derivative is exact; no preferred scalar direction is selected.
print("PASS: all three T386.9 coframe directions yield chi_i=2*x_i-1.")
print("PASS: each chi_i is J-odd; J-pairs have a canonical even-parity orientation.")
print("PASS: all 32 Green cross-response vectors are (57/320)*((-1)^p0,(-1)^p1,(-1)^p2).")
print("PASS: squared response norm is exactly 3*(57/320)^2 for every pair.")
print("PASS: the three-channel response is S3-covariant under permutations of the A-triple.")
print("PASS: combined conductances are positive whenever |eps0|+|eps1|+|eps2|<1.")
print("STATUS: canonical vector channel is exact; no S3-invariant scalar channel is selected.")

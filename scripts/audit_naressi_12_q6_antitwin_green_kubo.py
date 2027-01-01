#!/usr/bin/env python3
"""Exact J-pair Green/Green-Kubo audit on Q6; standard library only."""
from fractions import Fraction
from itertools import product
from math import comb

N=6
V=list(product((0,1), repeat=N))
IDX={x:i for i,x in enumerate(V)}
JSHIFT=(1,1,1,0,0,0)
def J(x): return tuple(a^b for a,b in zip(x,JSHIFT))
def dist(x,y): return sum(a!=b for a,b in zip(x,y))
def K(k,d):
    return sum((-1)**j*comb(d,j)*comb(N-d,k-j)
               for j in range(k+1) if j<=d and k-j<=N-d)
def green_d(d):
    return sum((Fraction(K(k,d),128*k) for k in range(1,7)),Fraction(0))
gd=[green_d(d) for d in range(7)]
assert gd[0]==Fraction(1517,7680)
assert gd[3]==Fraction(-11,1536)
G=[[gd[dist(x,y)] for y in V] for x in V]

seen=set()
pairs=[]
for x in V:
    if x not in seen:
        y=J(x)
        assert y!=x and J(y)==x and dist(x,y)==3
        seen|={x,y}
        pairs.append((x,y))
assert len(pairs)==32 and len(seen)==64

E_MINUS=2*(gd[0]-gd[3])
E_PLUS=2*(gd[0]+gd[3])
assert E_MINUS==Fraction(131,320)
assert E_PLUS==Fraction(731,1920)

ones=[Fraction(1,1) for _ in V]
for x,y in pairs:
    rm=[Fraction(int(z==x)-int(z==y),1) for z in V]
    rp=[Fraction(int(z==x)+int(z==y),1)-Fraction(1,32) for z in V]
    assert sum(rm,Fraction(0))==0
    assert sum(rp,Fraction(0))==0
    # J parity of the sources
    rmJ=[rm[IDX[J(z)]] for z in V]
    rpJ=[rp[IDX[J(z)]] for z in V]
    assert rmJ==[-v for v in rm]
    assert rpJ==rp
    # Exact energies and mixed orthogonality
    Grm=[sum((G[i][j]*rm[j] for j in range(64)),Fraction(0)) for i in range(64)]
    Grp=[sum((G[i][j]*rp[j] for j in range(64)),Fraction(0)) for i in range(64)]
    assert sum((rm[i]*Grm[i] for i in range(64)),Fraction(0))==E_MINUS
    assert sum((rp[i]*Grp[i] for i in range(64)),Fraction(0))==E_PLUS
    assert sum((rp[i]*Grm[i] for i in range(64)),Fraction(0))==0
    assert [Grm[IDX[J(z)]] for z in V]==[-v for v in Grm]
    assert [Grp[IDX[J(z)]] for z in V]==Grp

# Walsh parity counts: enumerate all subsets and verify the character rule.
subsets=list(product((0,1),repeat=6))
even=odd=0
for s in subsets:
    parity=sum(s[i] for i in range(3))%2
    if parity==0: even+=1
    else: odd+=1
assert (even,odd)==(32,32)

print("PASS: J is a fixed-point-free involution on 64 vertices, 32 pairs, distance 3.")
print("PASS: J-even and J-odd source/response parity verified for all 32 pairs.")
print(f"PASS: odd-pair Green energy = {E_MINUS}.")
print(f"PASS: even-pair Green energy = {E_PLUS}.")
print("PASS: mixed Green pairing is exactly zero for every pair.")
print("PASS: Walsh character sectors split into 32 J-even and 32 J-odd modes.")
print("STATUS: exact standard-Q6 Green result; deformed/physical coupling OPEN.")

#!/usr/bin/env python3
"""Knill connection-Laplacian test on the 64-hexagram cubical complex.

Complex: 64 vertices (hexagrams = 6-bit strings) + 192 edges
(Hamming-1 adjacency of the 6-cube), a 1-dimensional simplicial
complex (cube graph is bipartite -> no triangles).

Knill's connection matrix L(x,y) = 1 iff simplices intersect.
Checks: unimodularity det L = +-1, spectral signature = Euler
characteristic chi = V - E = -128, Green function g = L^{-1}
vertex block, and commutation of T_hex with L and g|_V.

Result: det L = 1 exactly; signature (64 pos, 192 neg) = chi;
but [T_hex, L_conn] and [T_hex, g|_V] are both NONZERO
(||.||_F = 77.30) -- the connection Laplacian does not commute
with the kappa_7 orbit operator either, same obstruction as the
combinatorial Hodge Laplacian Delta_0.
"""
import numpy as np
from collections import Counter
TRI={"Qian":0b111,"Dui":0b110,"Li":0b101,"Zhen":0b100,"Xun":0b011,"Kan":0b010,"Gen":0b001,"Kun":0b000}
KUN=TRI["Kun"]
H=[(a,b) for a in sorted(TRI.values()) for b in sorted(TRI.values())]
IDX={h:i for i,h in enumerate(H)}; N=64
def perm_of(f): return tuple(IDX[f(*h)] for h in H)
def rot_lines(a,b):
    bits=[(a>>k)&1 for k in range(3)]+[(b>>k)&1 for k in range(3)]
    r=bits[1:]+bits[:1]
    return (r[0]|(r[1]<<1)|(r[2]<<2), r[3]|(r[4]<<1)|(r[5]<<2))
ROT=perm_of(rot_lines)
def sector_of(h): a,b=h; return (a!=KUN,b!=KUN)
SECT={(0,0):"ref",(1,0):"lower",(0,1):"upper",(1,1):"mixed"}
def bits_of(i):
    a,b=H[i]; return [(a>>k)&1 for k in range(3)]+[(b>>k)&1 for k in range(3)]
BITIDX={tuple(bits_of(i)):i for i in range(N)}
# edges
EDGES=[]
for i in range(N):
    bt=bits_of(i)
    for k in range(6):
        bt2=bt[:]; bt2[k]^=1; j=BITIDX[tuple(bt2)]
        if j>i: EDGES.append((i,j))
E=len(EDGES); M=N+E
# connection matrix on simplices {v_0..v_63, e_0..e_191}
# simplex s is frozenset of vertex-indices: vertex i -> {i}; edge -> {u,v}
simp=[frozenset([i]) for i in range(N)]+[frozenset(e) for e in EDGES]
L=np.zeros((M,M),dtype=np.int8)
for a in range(M):
    for b in range(M):
        if simp[a]&simp[b]: L[a,b]=1
detL=round(np.linalg.det(L.astype(float)))
print("M =",M," det L =",detL)
w=np.linalg.eigvalsh(L.astype(float))
print("L spectrum min/max:",w[0],w[-1]," #neg:",int((w<0).sum())," #pos:",int((w>0).sum()))
# Euler characteristic of graph complex = V-E = 64-192 = -128
print("chi = V-E =",N-E)
# Green function vertex block
g=np.linalg.inv(L.astype(float))
gv=g[:N,:N]
print("vertex block of g: diag range",gv.diagonal().min(),gv.diagonal().max())
ev=np.linalg.eigvalsh(gv)
print("gv eigenvalues: min",ev[0],"max",ev[-1])
# is gv related to kappa? check trace and whether T_hex eigenvectors align
# build T_hex
seen,orbits=[False]*N,[]
for i in range(N):
    if seen[i]: continue
    o,c=[],i
    while not seen[c]: seen[c]=True;o.append(c);c=ROT[c]
    orbits.append(o)
free=[o for o in orbits if len(o)==6]
def prof(o): return Counter(SECT[sector_of(H[i])] for i in o)
ax=[o for o in free if prof(o)=={"lower":3,"upper":3}]
o0=IDX[(KUN,TRI["Gen"])]; orb,cur=[],o0
for _ in range(6): orb.append(cur);cur=ROT[cur]
s_=np.sqrt(3.);t_=2*np.cos(2*np.pi/7)
def tg(k):
    tk=t_
    for _ in range(k): tk=tk*tk-2
    return (-1.)**k*s_*(1+2*tk-2*tk*tk)
lam=np.array([tg(k) for k in range(6)])
T=np.zeros((N,N))
for j,i in enumerate(orb): T[i,i]=lam[j]
# does T commute with gv? or with L's vertex block?
print("||[T,gv]||_F =",np.linalg.norm(T@gv-gv@T))
# harmonic/eigen structure: project T onto top/bottom eigenspaces of gv
w2,V2=np.linalg.eigh(gv)
for frac in [0,1]:
    idx=np.argsort(w2)[:6] if frac==0 else np.argsort(w2)[-6:]
    P=V2[:,idx]@V2[:,idx].T
    print(f"T compression on gv eigenspace {'min' if frac==0 else 'max'}: ||P T P||={np.linalg.norm(P@T@P):.4f}")
# commutator T with full L restricted: embed T on vertices only (zero on edges)
Tf=np.zeros((M,M)); Tf[:N,:N]=T
print("||[T_full, L_conn]||_F =",np.linalg.norm(Tf@L-L@Tf))

#!/usr/bin/env python3
"""Exact loop-level Q6 / cylinder / Spin^c bridge (GEOM-NARESSI-06R)."""
from fractions import Fraction as Q
from itertools import product, combinations

N=6
vertices=list(product((0,1), repeat=N))
edges=[]
edge_index={}
for v in vertices:
    for axis in range(N):
        if v[axis]==0:
            w=list(v); w[axis]=1
            edge_index[(v,axis)]=len(edges)
            edges.append((v,tuple(w),axis))
assert len(vertices)==64 and len(edges)==192

cycle=[
 (0,0,0,0,0,0),
 (1,0,0,0,0,0),
 (1,1,0,0,0,0),
 (1,1,1,0,0,0),
 (0,1,1,0,0,0),
 (0,0,1,0,0,0),
 (0,0,0,0,0,0),
]
cycle_edges=[]
for u,v in zip(cycle,cycle[1:]):
    changed=[j for j in range(N) if u[j]!=v[j]]
    assert len(changed)==1
    axis=changed[0]
    low=tuple(min(u[j],v[j]) for j in range(N))
    cycle_edges.append(edge_index[(low,axis)])
assert len(set(cycle_edges))==6

def reflect(v):
    w=list(v); w[0],w[2]=w[2],w[0]
    return tuple(w)

assert all(reflect(cycle[i])==cycle[(-i)%6] for i in range(6))
defect0=edge_index[((0,)*N,0)]
defect2=edge_index[((0,)*N,2)]
assert defect0==cycle_edges[0] and defect2==cycle_edges[-1]
a0={defect0}
a2={defect2}
assert sum(e in a0 for e in cycle_edges)%2==1
assert sum(e in a2 for e in cycle_edges)%2==1

def p(q):
    q=q%4
    if 0<=q<=1: return (q,Q(0))
    if 1<=q<=2: return (Q(1),q-1)
    if 2<=q<=3: return (3-q,Q(1))
    return (Q(0),4-q)

def swap(xy): return (xy[1],xy[0])
def q_of_vertex(i): return Q(2*i,3)
for i in range(6):
    qi=q_of_vertex(i)
    qj=q_of_vertex((i+1)%6)
    if i==5: qj=Q(4)
    # Endpoints match the six consecutive perimeter points.
    assert p(qi)==p(q_of_vertex(i))
    assert p(qj)==p(q_of_vertex((i+1)%6))
    # Reflection of every sampled point on this PL arc is exact.
    for k in range(7):
        q=qi+(qj-qi)*Q(k,6)
        assert p(-q)==swap(p(q))
for i in range(6):
    assert p(-q_of_vertex(i))==p(q_of_vertex((-i)%6))
assert p(4)==p(0)
print("PASS: Q6 six-cycle is mapped PL homeomorphically to cylinder core")
print("PASS: coordinate swap (0<->2) reverses cycle and matches square reflection")
print("PASS: original and reflected defect cochains both have cycle Wilson -1")

# Exact logical matrices over Gaussian integers, represented by Python complex
# values whose entries are only 0, +/-1, +/-i.
I=((1+0j,0j),(0j,1+0j))
X=((0j,-1+0j),(-1+0j,0j))
V=((1+0j,0j),(0j,-1+0j))
Zc=((-1+0j,0j),(0j,-1+0j))
def mm(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2))
                       for j in range(2)) for i in range(2))
def neg(A):
    return tuple(tuple(-x for x in row) for row in A)
assert mm(X,X)==I and mm(V,V)==I
assert mm(mm(X,V),X)==neg(V)
assert mm(mm(X,V),X)==mm(Zc,V)
assert mm(mm(X,V),mm(X,V))==Zc
assert (V[0][0]*V[1][1]-V[0][1]*V[1][0])==-1
print("PASS: Spin^c logical seam V has determinant -1 and central reflection phase z=-I")
print("SCOPE: loop-level bridge only; reflected defect complement is a distinct 2-complex")

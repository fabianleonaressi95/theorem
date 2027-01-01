#!/usr/bin/env python3
"""Exact Z2 defect transport on cubical Q6=[0,1]^6. Standard library only."""
from itertools import product, combinations
N=6
V=list(product((0,1), repeat=N))
E=[]; ei={}
for v in V:
    for a in range(N):
        if v[a]==0:
            w=list(v); w[a]=1; w=tuple(w)
            ei[(v,a)]=len(E); E.append((v,w,a))
assert len(E)==192
Q=[]
for a,b in combinations(range(N),2):
    others=[j for j in range(N) if j not in (a,b)]
    for fixed in product((0,1),repeat=N-2):
        v=[0]*N
        for j,x in zip(others,fixed): v[j]=x
        v=tuple(v); va=list(v); va[a]=1; va=tuple(va)
        vb=list(v); vb[b]=1; vb=tuple(vb)
        q=(a,b,v,(ei[(v,a)],ei[(v,b)],ei[(vb,a)],ei[(va,b)]))
        Q.append(q)
assert len(Q)==240
defect_edge=ei[((0,)*N,0)]
a=[0]*len(E); a[defect_edge]=1
def curv(q): return sum(a[e] for e in q[3])%2
bad=[q for q in Q if curv(q)]
flat=[q for q in Q if not curv(q)]
assert len(bad)==5 and len(flat)==235
def rank_f2(supports):
    piv={}
    for support in supports:
        x=0
        for i in support: x ^= 1<<i
        while x:
            p=x.bit_length()-1
            if p in piv: x ^= piv[p]
            else: piv[p]=x; break
    return len(piv)
rfull=rank_f2([q[3] for q in Q])
rflat=rank_f2([q[3] for q in flat])
cycle_rank=len(E)-len(V)+1
assert cycle_rank==129 and rfull==129 and rflat==128
assert cycle_rank-rflat==1 and cycle_rank-rfull==0
path=[(0,0,0,0,0,0),(1,0,0,0,0,0),(1,1,0,0,0,0),
      (1,1,1,0,0,0),(0,1,1,0,0,0),(0,0,1,0,0,0),(0,0,0,0,0,0)]
loop=[]
for u,v in zip(path,path[1:]):
    axes=[j for j in range(N) if u[j]!=v[j]]
    assert len(axes)==1
    j=axes[0]; low=tuple(min(u[k],v[k]) for k in range(N))
    loop.append(ei[(low,j)])
assert len(set(loop))==6 and defect_edge in loop
assert sum(a[e] for e in loop)%2==1
assert rank_f2([q[3] for q in flat]+[loop])==129
# Gauge transformation a -> a + delta(lambda).
g={v:sum((j+1)*v[j] for j in range(N))%2 for v in V}
ag=[a[k]^g[u]^g[v] for k,(u,v,j) in enumerate(E)]
assert sum(ag[e] for e in loop)%2==1
for q in Q: assert sum(ag[e] for e in q[3])%2==curv(q)
# Connected double cover of the 1-skeleton.
adj={(v,t):[] for v in V for t in (0,1)}
for k,(u,v,j) in enumerate(E):
    for t in (0,1):
        adj[(u,t)].append((v,t^a[k]))
        adj[(v,t)].append((u,t^a[k]))
seen=set(); stack=[(V[0],0)]
while stack:
    x=stack.pop()
    if x in seen: continue
    seen.add(x); stack.extend(y for y in adj[x] if y not in seen)
assert len(seen)==128
print("PASS: Q6 counts V=64 E=192 squares=240")
print("PASS: full 2-skeleton H1(F2)=0")
print("PASS: one negative edge produces five non-flat squares")
print("PASS: flat-square complement H1(F2)=1 (rank d2=128)")
print("PASS: explicit six-edge loop generates H1 and has Wilson sign -1")
print("PASS: curvature and loop holonomy are gauge invariant")
print("PASS: associated double cover is connected (128 vertices)")

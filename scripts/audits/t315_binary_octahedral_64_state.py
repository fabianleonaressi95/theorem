#!/usr/bin/env python3
"""T315: faithful 64-point action of the binary octahedral group."""
from __future__ import annotations
from itertools import product, combinations

Scalar = tuple[int, int]
Quaternion = tuple[Scalar, Scalar, Scalar, Scalar]
ZERO=(0,0); ONE=(2,0); NEG_ONE=(-2,0)

def qmul(x,y):
    a,b,c,d=x; e,f,g,h=y
    def raw(u,v):
        p,q=u; r,s=v
        return (p*r+2*q*s,p*s+q*r)
    def combine(terms):
        u=sum(t*raw(l,r)[0] for t,l,r in terms)
        v=sum(t*raw(l,r)[1] for t,l,r in terms)
        assert u%2==0 and v%2==0
        return (u//2,v//2)
    return (
      combine([(1,a,e),(-1,b,f),(-1,c,g),(-1,d,h)]),
      combine([(1,a,f),(1,b,e),(1,c,h),(-1,d,g)]),
      combine([(1,a,g),(-1,b,h),(1,c,e),(1,d,f)]),
      combine([(1,a,h),(1,b,g),(-1,c,f),(1,d,e)]))

def qconj(x):
    return (x[0],)+tuple((-u,-v) for u,v in x[1:])

def group_2o():
    out=set()
    for i in range(4):
        for s in (-1,1):
            q=[ZERO]*4; q[i]=(2*s,0); out.add(tuple(q))
    for signs in product((-1,1),repeat=4):
        out.add(tuple((s,0) for s in signs))
    for i,j in combinations(range(4),2):
        for si,sj in product((-1,1),repeat=2):
            q=[ZERO]*4; q[i]=(0,si); q[j]=(0,sj); out.add(tuple(q))
    return out

def cosets(group,subgroup):
    unseen=set(group); out=[]
    while unseen:
        a=min(unseen)
        c=frozenset(qmul(a,h) for h in subgroup)
        assert len(c)==len(subgroup) and c<=group
        out.append(c); unseen-=set(c)
    return out

def main():
    G=group_2o(); one=(ONE,ZERO,ZERO,ZERO); z=(NEG_ONE,ZERO,ZERO,ZERO)
    assert len(G)==48
    assert all(qmul(a,b) in G for a in G for b in G)
    assert all(qmul(q,qconj(q))==one for q in G)
    # q=(1+i+j+k)/2 has order six; h=q^2 has order three.
    q=tuple((1,0) for _ in range(4)); h=qmul(q,q)
    h2=qmul(h,h)
    assert h!=one and h2!=one and qmul(h2,h)==one
    H={one,h,h2}; assert len(H)==3
    assert all(qmul(a,b) in H for a in H for b in H)
    Q=cosets(G,H); assert len(Q)==16
    omega=[("g",g) for g in sorted(G)]
    omega += [("c",c) for c in sorted(Q,key=lambda x:repr(sorted(x)))]
    index={x:i for i,x in enumerate(omega)}
    assert len(omega)==64
    def act(g,item):
        kind,obj=item
        if kind=="g": return ("g",qmul(g,obj))
        return ("c",frozenset(qmul(g,a) for a in obj))
    for g in G:
        for x in omega: assert act(g,x) in index
    for g in G:
        for k in G:
            for x in omega: assert act(qmul(g,k),x)==act(g,act(k,x))
    perms={tuple(index[act(g,x)] for x in omega) for g in G}
    assert len(perms)==48
    zperm=tuple(index[act(z,x)] for x in omega)
    assert all(zperm[i]!=i and zperm[zperm[i]]==i for i in range(64))
    pairs=[]; seen=set()
    for i in range(64):
        if i not in seen:
            j=zperm[i]; pairs.append((i,j)); seen.update((i,j))
    assert len(pairs)==32 and len(seen)==64
    state={}
    for k,(i,j) in enumerate(pairs):
        state[i]=k; state[j]=63-k
    assert len(state)==64
    assert all(state[zperm[i]]==(state[i]^63) for i in range(64))
    gp=sum(1 for i,j in pairs if omega[i][0]=="g")
    cp=sum(1 for i,j in pairs if omega[i][0]=="c")
    assert (gp,cp)==(24,8)
    print("T315 binary-octahedral 64-state action: PASS")
    print("|2O|=48; |C3|=3; |2O/C3|=16; |Omega|=64")
    print("faithful action: 48 distinct permutations")
    print("central -1: 32 transpositions (24 regular, 8 coset)")
    print("labeling identifies -1 with v -> v xor 63")
    print("No Q6-edge preservation or PSU geometry is claimed.")

if __name__=="__main__": main()

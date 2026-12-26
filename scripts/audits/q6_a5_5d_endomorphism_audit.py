#!/usr/bin/env python3
"""Exact endomorphism/Hom audit for the two 5D quotients.

Builds Sym_2(F4)/<j> and its dual quotient, computes their commutant
spaces over F2, and checks all endomorphisms when the dimension is small.
No H^1 calculation is claimed here.
"""
from itertools import product

def m4(a,b):
    a0,a1=a&1,(a>>1)&1; b0,b1=b&1,(b>>1)&1
    return ((a0&b0)^(a1&b1)) | (((a0&b1)^(a1&b0)^(a1&b1))<<1)
def mm4(A,B):
    return tuple(tuple(m4(A[i][0],B[0][j])^m4(A[i][1],B[1][j]) for j in range(2)) for i in range(2))
def det4(A): return m4(A[0][0],A[1][1])^m4(A[0][1],A[1][0])
G=[((a,b),(c,d)) for a,b,c,d in product(range(4),repeat=4) if det4(((a,b),(c,d)))==1]
I4=((1,0),(0,1))
def p4(A,n):
    x=I4
    for _ in range(n): x=mm4(x,A)
    return x
def generated4(s,t):
    seen={I4}; todo=[I4]
    while todo:
        x=todo.pop()
        for g in (s,t):
            y=mm4(x,g)
            if y not in seen: seen.add(y); todo.append(y)
    return seen
pair=None
for s in G:
    if p4(s,2)!=I4: continue
    for t in G:
        if p4(t,3)==I4 and p4(mm4(s,t),5)==I4 and len(generated4(s,t))==60:
            pair=(s,t); break
    if pair: break
assert pair is not None
S,T=pair

def act_sym(g,x):
    a,b,c=((x>>(2*i))&3 for i in range(3))
    M=((a,b),(b,c)); gt=tuple(tuple(g[j][i] for j in range(2)) for i in range(2))
    N=mm4(mm4(g,M),gt)
    return N[0][0] | (N[0][1]<<2) | (N[1][1]<<4)
def cols_sym(g): return [act_sym(g,1<<i) for i in range(6)]
def apply(cols,x):
    y=0
    for i in range(6):
        if (x>>i)&1: y^=cols[i]
    return y
def invcols(cols):
    return [next(x for x in range(64) if apply(cols,x)==1<<i) for i in range(6)]
def dualcols(g):
    inv=invcols(cols_sym(g))
    return [sum(((inv[j]>>i)&1)<<j for j in range(6)) for i in range(6)]
def quotient(cols):
    keep=(0,1,3,4,5)  # quotient by invariant vector e_2
    images=[]
    for i in keep:
        z=apply(cols,1<<i)
        images.append(sum(((z>>k)&1)<<r for r,k in enumerate(keep)))
    return tuple(tuple((images[j]>>i)&1 for j in range(5)) for i in range(5))
E1=(quotient(cols_sym(S)),quotient(cols_sym(T)))
E2=(quotient(dualcols(S)),quotient(dualcols(T)))

def nullspace(rows,n):
    rows=rows[:]; piv=[]; r=0
    for c in range(n):
        p=next((i for i in range(r,len(rows)) if (rows[i]>>c)&1),None)
        if p is None: continue
        rows[r],rows[p]=rows[p],rows[r]
        for i in range(len(rows)):
            if i!=r and ((rows[i]>>c)&1): rows[i]^=rows[r]
        piv.append(c); r+=1
    free=[c for c in range(n) if c not in piv]
    out=[]
    for f in free:
        x=1<<f
        for ri,c in enumerate(piv):
            if (rows[ri]>>f)&1: x|=1<<c
        out.append(x)
    return out
def linear_hom_basis(P,Q):
    rows=[]
    for A,B in zip(P,Q):
        for i in range(5):
            for j in range(5):
                row=0
                for a in range(5):
                    for b in range(5):
                        k=5*a+b
                        coeff=((a==i and A[b][j]) ^ (B[i][a] and b==j))
                        if coeff: row|=1<<k
                rows.append(row)
    return nullspace(rows,25)
def decode(x):
    return tuple(tuple((x>>(5*i+j))&1 for j in range(5)) for i in range(5))
def mm(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(5))%2 for j in range(5)) for i in range(5))
def rank(A):
    rows=[sum(A[i][j]<<j for j in range(5)) for i in range(5)]; r=0
    for c in range(5):
        p=next((i for i in range(r,5) if (rows[i]>>c)&1),None)
        if p is None: continue
        rows[r],rows[p]=rows[p],rows[r]
        for i in range(5):
            if i!=r and ((rows[i]>>c)&1): rows[i]^=rows[r]
        r+=1
    return r
def enumerate_space(basis):
    assert len(basis)<=20, "Enumeration cap exceeded"
    for mask in range(1<<len(basis)):
        x=0
        for i,b in enumerate(basis):
            if (mask>>i)&1: x^=b
        yield decode(x)
I5=tuple(tuple(int(i==j) for j in range(5)) for i in range(5))
Z5=tuple(tuple(0 for _ in range(5)) for _ in range(5))
for name,P in (("E1",E1),("E2",E2)):
    eb=linear_hom_basis(P,P)
    assert len(eb)==1, (name,len(eb))
    endos=list(enumerate_space(eb))
    assert endos==[Z5,I5], (name,endos)
    print(name, "dim End_A5 =",len(eb),"; End={0,I}; indecomposable PASS")
hb=linear_hom_basis(E1,E2)
assert len(hb)==2, len(hb)
ranks=sorted(rank(X) for X in enumerate_space(hb))
assert ranks==[0,4,4,4], ranks
assert 5 not in ranks
print("dim Hom_A5(E1,E2) =",len(hb),"; ranks =",ranks)
print("E1 and E2 non-isomorphic: no invertible intertwiner PASS")
print("A5 generators: s^2=t^3=(st)^5=1 and generated order 60 PASS")
print("H^1(A5,E1*) and H^1(A5,E2*) remain OPEN.")

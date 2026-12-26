#!/usr/bin/env python3
"""Construct the two candidate 5D A5 quotients from AOV's 6D modules.

The 6D modules are Sym_2(F4) and its dual.  Their common fixed space
contains the invariant line j represented by the off-diagonal entry 1.
The quotient is formed by deleting that invariant coordinate.  This
script certifies the descended generator matrices and the A5 presentation;
it deliberately does NOT claim an H^1 computation or an identification
with AOV's two 5D indecomposables until indecomposability/isomorphism
checks have been completed.
"""
from itertools import product

def add(a,b): return a ^ b
def mul(a,b):
    a0,a1=a&1,(a>>1)&1; b0,b1=b&1,(b>>1)&1
    c0=(a0&b0)^(a1&b1)
    c1=(a0&b1)^(a1&b0)^(a1&b1)
    return c0|(c1<<1)
def mm2(A,B):
    return tuple(tuple(add(mul(A[i][0],B[0][j]),mul(A[i][1],B[1][j]))
                       for j in range(2)) for i in range(2))
def det(A): return add(mul(A[0][0],A[1][1]),mul(A[0][1],A[1][0]))
def tr(A): return tuple(tuple(A[j][i] for j in range(2)) for i in range(2))
def inv2(A):
    # determinant is 1, so adjugate (minus equals plus in characteristic 2)
    return ((A[1][1],A[0][1]),(A[1][0],A[0][0]))
G=[((a,b),(c,d)) for a,b,c,d in product(range(4),repeat=4)
   if det(((a,b),(c,d)))==1]
I2=((1,0),(0,1))
assert len(G)==60
def power2(A,n):
    X=I2
    for _ in range(n): X=mm2(X,A)
    return X
def gen_group2(s,t):
    seen={I2}; todo=[I2]
    while todo:
        x=todo.pop()
        for g in (s,t):
            y=mm2(x,g)
            if y not in seen: seen.add(y); todo.append(y)
    return seen
pairs=[]
for s in G:
    if power2(s,2)!=I2: continue
    for t in G:
        if power2(t,3)==I2 and power2(mm2(s,t),5)==I2:
            if len(gen_group2(s,t))==60:
                pairs.append((s,t)); break
    if pairs: break
assert pairs, "No (2,3,5) generating pair found"
S,T=pairs[0]

def encode(v): return sum(x << (2*i) for i,x in enumerate(v))
def decode(x): return tuple((x>>(2*i))&3 for i in range(3))
def act_sym(g,x):
    a,b,c=decode(x); M=((a,b),(b,c))
    N=mm2(mm2(g,M),tr(g))
    assert N[0][1]==N[1][0]
    return encode((N[0][0],N[0][1],N[1][1]))
def cols_sym(g): return [act_sym(g,1<<i) for i in range(6)]
def apply(cols,x):
    y=0
    for i in range(6):
        if (x>>i)&1: y ^= cols[i]
    return y
def transpose_cols(cols):
    rows=[sum(((cols[j]>>i)&1)<<j for j in range(6)) for i in range(6)]
    return [sum(((rows[i]>>j)&1)<<i for i in range(6)) for j in range(6)]
def inv_cols(cols):
    out=[]
    for i in range(6):
        sol=[x for x in range(64) if apply(cols,x)==1<<i]
        assert len(sol)==1
        out.append(sol[0])
    return out
def dual_cols(g):
    return transpose_cols(inv_cols(cols_sym(g)))
def quotient5(cols, fixed_coordinate=2):
    # The invariant vector j=e_2; quotient basis is the other five
    # standard vectors.  Descended columns are projected modulo <j>.
    keep=[i for i in range(6) if i!=fixed_coordinate]
    out=[]
    for i in keep:
        image=apply(cols,1<<i)
        out.append(sum(((image>>k)&1)<<r for r,k in enumerate(keep)))
    return tuple(tuple((out[j]>>i)&1 for j in range(5)) for i in range(5))
def mm(a,b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(len(b)))%2
                       for j in range(len(b[0]))) for i in range(len(a)))
def ident(n): return tuple(tuple(int(i==j) for j in range(n)) for i in range(n))
def powm(a,n):
    x=ident(len(a))
    for _ in range(n): x=mm(x,a)
    return x
def generated(a,b):
    I=ident(len(a)); seen={I}; todo=[I]
    while todo:
        x=todo.pop()
        for g in (a,b):
            y=mm(x,g)
            if y not in seen: seen.add(y); todo.append(y)
    return seen
def dual5(A):
    # Right-action dual matrix is inverse transpose.
    n=len(A); aug=[list(A[i])+[int(i==j) for j in range(n)] for i in range(n)]
    for j in range(n):
        p=next(i for i in range(j,n) if aug[i][j]); aug[j],aug[p]=aug[p],aug[j]
        for i in range(n):
            if i!=j and aug[i][j]:
                aug[i]=[x^y for x,y in zip(aug[i],aug[j])]
    inv=tuple(tuple(r[n:]) for r in aug)
    return tuple(tuple(inv[j][i] for j in range(n)) for i in range(n))

# Candidate E1 = Sym_2(F4)/<j>; E2 = Sym_2(F4)^*/<j*>.
# For the dual module, the fixed vector is the same coordinate e_2.
def pair_for(which):
    f=cols_sym if which=="Sym" else dual_cols
    return quotient5(f(S)), quotient5(f(T))
E1=pair_for("Sym")
E2=pair_for("Dual")
for name,(s,t) in (("E1",E1),("E2",E2)):
    assert powm(s,2)==ident(5)
    assert powm(t,3)==ident(5)
    assert powm(mm(s,t),5)==ident(5)
    assert len(generated(s,t))==60
    print(name, "A5 presentation PASS; generated order 60")
    print(name, "s =", s)
    print(name, "t =", t)
print("NOTE: H^1 and indecomposability/isomorphism certification remain OPEN.")

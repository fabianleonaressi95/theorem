#!/usr/bin/env python3
"""T319: exact S4-isotypic basis of H2 of the cubical Q6 2-skeleton.

Builds the 192x240 oriented square-boundary matrix, computes an exact
rational basis of ker(d2), constructs the induced S4 action on this 111D
space, and uses the five rational central idempotents of Q[S4] to produce
an explicit basis change into the five isotypic summands.

This is an S4-equivariant decomposition only. It is not a GL(3,2) action
on the cubical complex, nor a continuous 20-body kinematic construction.
Python standard library only.
"""
from fractions import Fraction as F
from itertools import combinations, permutations

PAIRS = tuple(combinations(range(4), 2))
AXIS = {p: i for i, p in enumerate(PAIRS)}
S4 = tuple(permutations(range(4)))
CLASSES = ((1,1,1,1), (2,1,1), (3,1), (2,2), (4,))
CHARS = {
    "trivial": (1,1,1,1,1),
    "sign": (1,-1,1,1,-1),
    "two_dimensional": (2,0,-1,2,0),
    "standard_3": (3,1,0,-1,-1),
    "sign_twist_3": (3,-1,0,-1,1),
}
CLASS_SIZES = (1,6,8,3,6)

def ctype(p):
    seen=set(); out=[]
    for i in range(4):
        if i not in seen:
            j=i; n=0
            while j not in seen:
                seen.add(j); n+=1; j=p[j]
            out.append(n)
    return tuple(sorted(out, reverse=True))

def axis_perm(g):
    return tuple(AXIS[tuple(sorted((g[a],g[b])))] for a,b in PAIRS)

def cells(nfree):
    for free in combinations(range(6), nfree):
        rest=[i for i in range(6) if i not in free]
        for bits in range(1 << len(rest)):
            fixed=[0]*6
            for k,a in enumerate(rest): fixed[a]=(bits>>k)&1
            yield tuple(free), tuple(fixed)

VERTICES=tuple(tuple((m>>i)&1 for i in range(6)) for m in range(64))
EDGES=tuple((a,b) for a,b in cells(1))
SQUARES=tuple((a,b) for a,b in cells(2))
EINDEX={x:i for i,x in enumerate(EDGES)}
SINDEX={x:i for i,x in enumerate(SQUARES)}

def edge_key(axis, fixed):
    return ((axis,), tuple(fixed))

def boundary():
    # d2 columns, with oriented square [i,j], i<j.
    rows=[[0]*len(SQUARES) for _ in EDGES]
    for col,(free,fixed) in enumerate(SQUARES):
        i,j=free
        for axis,fixed_axis,side,coef in (
            (j,i,1,1),(j,i,0,-1),(i,j,1,-1),(i,j,0,1)
        ):
            v=list(fixed); v[fixed_axis]=side
            rows[EINDEX[edge_key(axis,tuple(v))]][col]+=coef
    return rows

def rref_nullspace(matrix):
    a=[[F(x) for x in row] for row in matrix]
    m=len(a); n=len(a[0]); piv=[]; r=0
    for c in range(n):
        p=next((i for i in range(r,m) if a[i][c]),None)
        if p is None: continue
        a[r],a[p]=a[p],a[r]
        q=a[r][c]; a[r]=[x/q for x in a[r]]
        for i in range(m):
            if i!=r and a[i][c]:
                q=a[i][c]; a[i]=[x-q*y for x,y in zip(a[i],a[r])]
        piv.append(c); r+=1
        if r==m: break
    free=[c for c in range(n) if c not in piv]
    basis=[]
    for f in free:
        v=[F(0)]*n; v[f]=F(1)
        for i,p in enumerate(piv): v[p]=-a[i][f]
        basis.append(v)
    return basis, piv, free

def permute_fixed(fixed, ap):
    out=[0]*6
    for old,new in enumerate(ap): out[new]=fixed[old]
    return tuple(out)

def sign_reorder(seq):
    inv=sum(seq[i]>seq[j] for i in range(len(seq)) for j in range(i+1,len(seq)))
    return -1 if inv%2 else 1

def square_action(g):
    ap=axis_perm(g); out=[]
    for free,fixed in SQUARES:
        mapped=[ap[i] for i in free]
        newfree=tuple(sorted(mapped))
        order=[newfree.index(x) for x in mapped]
        sg=sign_reorder(order)
        newfixed=permute_fixed(fixed,ap)
        out.append((SINDEX[(newfree,newfixed)],sg))
    return out

def edge_action(g):
    ap=axis_perm(g); out=[]
    for free,fixed in EDGES:
        newfree=(ap[free[0]],)
        newfixed=permute_fixed(fixed,ap)
        out.append(EINDEX[(newfree,newfixed)])
    return out

def action_on_kernel(g, freecols, basis):
    # The nullspace basis is identity on free square coordinates.
    p=square_action(g); n=len(SQUARES); d=len(freecols)
    result=[[F(0) for _ in range(d)] for _ in range(d)]
    for j in range(d):
        image=[F(0)]*n
        for old,(new,sgn) in enumerate(p):
            if basis[j][old]: image[new]+=sgn*basis[j][old]
        for i,c in enumerate(freecols): result[i][j]=image[c]
    return result

def matmul(a,b):
    out=[[F(0) for _ in range(len(b[0]))] for _ in range(len(a))]
    for i,row in enumerate(a):
        for k,x in enumerate(row):
            if x:
                for j,y in enumerate(b[k]):
                    if y: out[i][j]+=x*y
    return out

def inverse(a):
    n=len(a)
    x=[[F(v) for v in row]+[F(int(i==j)) for j in range(n)]
       for i,row in enumerate(a)]
    for c in range(n):
        p=next((i for i in range(c,n) if x[i][c]),None)
        assert p is not None
        x[c],x[p]=x[p],x[c]; q=x[c][c]; x[c]=[v/q for v in x[c]]
        for i in range(n):
            if i!=c and x[i][c]:
                q=x[i][c]; x[i]=[u-q*v for u,v in zip(x[i],x[c])]
    return [row[n:] for row in x]

def rank(a):
    if not a: return 0
    x=[[F(v) for v in row] for row in a]; m=len(x); n=len(x[0]); r=0
    for c in range(n):
        p=next((i for i in range(r,m) if x[i][c]),None)
        if p is None: continue
        x[r],x[p]=x[p],x[r]; q=x[r][c]
        x[r]=[v/q for v in x[r]]
        for i in range(m):
            if i!=r and x[i][c]:
                q=x[i][c]; x[i]=[u-q*v for u,v in zip(x[i],x[r])]
        r+=1
        if r==m: break
    return r

def independent_columns(a):
    chosen=[]; r=0
    for j in range(len(a[0])):
        trial=chosen+[j]
        rr=rank([[row[k] for k in trial] for row in a])
        if rr>r: chosen.append(j); r=rr
    return [[row[j] for j in chosen] for row in a]

def class_index(g):
    return CLASSES.index(ctype(g))

def projector_image(actions, character, degree):
    # P_chi = degree/24 sum_g chi(g^-1) rho(g); all S4 characters real.
    d=len(actions[0]); p=[[F(0) for _ in range(d)] for _ in range(d)]
    for g,a in zip(S4,actions):
        w=F(degree*character[class_index(g)],24)
        if w:
            for i in range(d):
                for j in range(d): p[i][j]+=w*a[i][j]
    return independent_columns(p)

def solve_coordinates(basis, vector):
    # basis is d x d invertible; exact Gauss-Jordan on [basis|vector].
    n=len(basis); a=[[F(x) for x in basis[i]]+[F(vector[i])] for i in range(n)]
    for c in range(n):
        p=next((i for i in range(c,n) if a[i][c]),None)
        assert p is not None
        a[c],a[p]=a[p],a[c]; q=a[c][c]; a[c]=[x/q for x in a[c]]
        for i in range(n):
            if i!=c and a[i][c]:
                q=a[i][c]; a[i]=[x-q*y for x,y in zip(a[i],a[c])]
    return [row[-1] for row in a]

def main():
    assert tuple(sum(1 for g in S4 if ctype(g)==c) for c in CLASSES)==CLASS_SIZES
    b=boundary()
    ker,piv,free=rref_nullspace(b)
    assert len(EDGES)==192 and len(SQUARES)==240
    assert len(piv)==129 and len(ker)==111

    actions=[action_on_kernel(g,free,ker) for g in S4]
    # Check the signed square-permutation representation law on all 576 pairs.
    square_actions={g:square_action(g) for g in S4}
    for g in S4:
        for h in S4:
            gh=tuple(g[h[i]] for i in range(4))
            composed=[]
            for mid_g,sgn_g in square_actions[h]:
                target,sgn_h=square_actions[g][mid_g]
                composed.append((target,sgn_g*sgn_h))
            assert composed==square_actions[gh]

    specs=(("trivial",1),("sign",1),("two_dimensional",2),
           ("standard_3",3),("sign_twist_3",3))
    blocks=[]
    expected_dims=(1,7,10,36,57)
    for (name,degree),expected in zip(specs,expected_dims):
        cols=projector_image(actions,CHARS[name],degree)
        actual=len(cols[0]) if cols else 0
        print("projector rank",name,actual,"expected",expected)
        assert actual==expected
        blocks.append(cols)

    # Concatenate the five isotypic bases; this is the explicit basis-change T.
    d=111
    T=[[F(0) for _ in range(d)] for _ in range(d)]
    labels=[]; col=0
    for (name,_),block in zip(specs,blocks):
        width=len(block[0]) if block else 0
        for j in range(width):
            for i in range(d): T[i][col]=block[i][j]
            labels.append(name); col+=1
    assert col==111 and rank(T)==111

    # Verify each S4 matrix is block diagonal in this basis.
    sizes=[1,7,10,36,57]
    offsets=[]; x=0
    for s in sizes: offsets.append((x,x+s)); x+=s
    Tinv=inverse(T)
    for a in actions:
        D=matmul(Tinv,matmul(a,T))
        for i in range(d):
            for j in range(d):
                if not any(i0<=i<i1 and j0<=j<j1
                           for (i0,i1),(j0,j1) in zip(offsets,offsets)):
                    assert D[i][j]==0

    print("T319 exact S4-isotypic basis: PASS")
    print("chain dimensions C0/C1/C2:",64,192,240)
    print("rank(d2), dim ker(d2):",len(piv),len(ker))
    print("all 576 signed square-action representation-law checks: PASS")
    print("isotypic block dimensions:",dict(zip((x[0] for x in specs),sizes)))
    print("basis-change T: exact rational 111x111, rank 111")
    print("all 24 conjugated action matrices block diagonal: PASS")
    print("scope: S4 only; no GL(3,2) cubical symmetry; no 20-body kinematics")

if __name__=="__main__":
    main()

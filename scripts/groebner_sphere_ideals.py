"""Exact multivariate ideal geometry over Q via Buchberger's algorithm.
Sparse dictionaries map exponent tuples to Fraction coefficients; lex order.
"""
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations

def clean(p):
    return {m: Fraction(c) for m,c in p.items() if c}

def constant(c,n):
    c=Fraction(c)
    return {(0,)*n:c} if c else {}

def variable(i,n):
    if not 0 <= i < n: raise IndexError(i)
    e=[0]*n; e[i]=1
    return {tuple(e):Fraction(1)}

def add(a,b):
    o=dict(a)
    for m,c in b.items(): o[m]=o.get(m,Fraction(0))+c
    return clean(o)

def scale(a,c):
    c=Fraction(c)
    return clean({m:c*v for m,v in a.items()})

def subtract(a,b): return add(a,scale(b,-1))

def monomial_multiple(p,mon,c=1):
    c=Fraction(c)
    return clean({tuple(x+y for x,y in zip(m,mon)):c*v for m,v in p.items()})

def leading_term(p):
    if not p: raise ValueError("zero polynomial")
    m=max(p); return m,p[m]

def divides(a,b): return all(x<=y for x,y in zip(a,b))

def lcm_monomial(a,b): return tuple(max(x,y) for x,y in zip(a,b))

def reduce_polynomial(p,basis):
    p=dict(p); rem={}
    while p:
        mp,cp=leading_term(p); done=False
        for g in basis:
            if not g: continue
            mg,cg=leading_term(g)
            if divides(mg,mp):
                q=tuple(x-y for x,y in zip(mp,mg))
                p=subtract(p,monomial_multiple(g,q,cp/cg))
                done=True; break
        if not done:
            rem[mp]=cp; del p[mp]
    return clean(rem)

def monic(p):
    return scale(p,1/leading_term(p)[1]) if p else {}

def s_polynomial(f,g):
    mf,cf=leading_term(f); mg,cg=leading_term(g)
    lm=lcm_monomial(mf,mg)
    qf=tuple(x-y for x,y in zip(lm,mf)); qg=tuple(x-y for x,y in zip(lm,mg))
    return subtract(monomial_multiple(f,qf,1/cf),monomial_multiple(g,qg,1/cg))

def groebner_basis(generators):
    basis=[]
    for f in generators:
        r=reduce_polynomial(f,basis)
        if r: basis.append(monic(r))
    pairs=list(combinations(range(len(basis)),2)); cursor=0
    while cursor<len(pairs):
        i,j=pairs[cursor]; cursor+=1
        r=reduce_polynomial(s_polynomial(basis[i],basis[j]),basis)
        if r:
            k=len(basis); basis.append(monic(r))
            pairs.extend((h,k) for h in range(k))
    reduced=[]
    for i,f in enumerate(basis):
        r=reduce_polynomial(f,basis[:i]+basis[i+1:])
        if r: reduced.append(monic(r))
    unique={leading_term(f)[0]:f for f in reduced}
    return [unique[m] for m in sorted(unique,reverse=True)]

@dataclass(frozen=True)
class IdealQXYZ:
    nvars:int
    generators:tuple[dict,...]
    def __post_init__(self):
        if self.nvars<1: raise ValueError("nvars must be positive")
        if any(len(m)!=self.nvars for f in self.generators for m in f):
            raise ValueError("monomial arity mismatch")
    def groebner(self): return groebner_basis(list(self.generators))
    def sum(self,other):
        if self.nvars!=other.nvars: raise ValueError("different polynomial rings")
        return IdealQXYZ(self.nvars,self.generators+other.generators)
    def intersection_variety_basis(self,other):
        """Groebner basis of I+J; V(I+J)=V(I) intersect V(J)."""
        return self.sum(other).groebner()

def sphere_polynomial(center,radius):
    center=tuple(Fraction(c) for c in center); radius=Fraction(radius); n=len(center)
    if n<1 or radius<0: raise ValueError("invalid sphere data")
    out=constant(sum(c*c for c in center)-radius*radius,n)
    for i,c in enumerate(center):
        e1=[0]*n; e1[i]=1
        e2=[0]*n; e2[i]=2
        out=add(out,{tuple(e1):-2*c,tuple(e2):Fraction(1)})
    return clean(out)

def format_polynomial(p,variables=("x","y","z")):
    if not p: return "0"
    terms=[]
    for m in sorted(p,reverse=True):
        c=p[m]; factors=[variables[i] if e==1 else f"{variables[i]}^{e}" for i,e in enumerate(m) if e]
        terms.append(str(c) if not factors else f"{c}*{'*'.join(factors)}")
    return " + ".join(terms)

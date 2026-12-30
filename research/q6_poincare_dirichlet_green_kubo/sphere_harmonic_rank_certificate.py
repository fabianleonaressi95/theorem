#!/usr/bin/env python3
"""Rigorous interval certificate: rank 49 for the normalized Q6 sphere sample.

Dependencies: SymPy and mpmath.
SymPy constructs rational homogeneous harmonic polynomial bases.
All sample coordinates and polynomial evaluations are exact integers.
The determinant is enclosed using mpmath's outward-rounded interval arithmetic.
"""
from itertools import product
from math import lcm
import sympy as sp
import mpmath as mp

mp.iv.dps = 80
x, y, z = sp.symbols('x y z')
SIGNS = list(product((-1, 1), repeat=6))
COLS = ((1,-2,1),(-1,-2,-1),(-3,0,-3),(-2,1,1),(1,1,1),(-3,-1,3))
V = [tuple(sum(s[i]*COLS[i][j] for i in range(6)) for j in range(3)) for s in SIGNS]
assert len(V) == 64 and all(v != (0,0,0) for v in V)

def exponents(d):
    return [(a,b,d-a-b) for a in range(d+1) for b in range(d+1-a)]
def mon(e):
    return x**e[0]*y**e[1]*z**e[2]
def harmonic_basis(d):
    ms = exponents(d)
    if d < 2:
        return [mon(e) for e in ms]
    low = exponents(d-2)
    idx = {e:i for i,e in enumerate(low)}
    lap = sp.zeros(len(low), len(ms))
    for j,(a,b,c) in enumerate(ms):
        for k,n in enumerate((a,b,c)):
            if n >= 2:
                ee = [a,b,c]; ee[k] -= 2
                lap[idx[tuple(ee)],j] += n*(n-1)
    return [sp.expand(sum(vec[j]*mon(ms[j]) for j in range(len(ms))))
            for vec in lap.nullspace()]

BASIS=[]
for degree in range(7):
    ms=exponents(degree)
    hb=harmonic_basis(degree)
    assert len(hb)==2*degree+1
    for poly in hb:
        pp=sp.Poly(poly,x,y,z)
        coeff=[pp.coeff_monomial(mon(e)) for e in ms]
        den=1
        for c in coeff:
            den=lcm(den,int(c.q))
        coeff=[int(c*den) for c in coeff]
        BASIS.append((degree,ms,coeff))
assert len(BASIS)==49

def evaluate_homogeneous(item,v):
    degree,ms,coeff=item
    return sum(c*v[0]**a*v[1]**b*v[2]**c0
               for (a,b,c0),c in zip(ms,coeff))

def normalized_value(item,v):
    degree=item[0]
    q=sum(t*t for t in v)
    h=evaluate_homogeneous(item,v)
    qiv=mp.iv.mpf(q)
    if degree % 2:
        denom=(qiv ** (degree//2))*mp.iv.sqrt(qiv)
    else:
        denom=qiv ** (degree//2)
    return mp.iv.mpf(h)/denom

M=[[normalized_value(poly,v) for poly in BASIS] for v in V[:49]]

def interval_excludes_zero(a):
    return a.a > 0 or a.b < 0

def determinant_interval(matrix):
    a=[[entry for entry in row] for row in matrix]
    n=len(a)
    determinant=mp.iv.mpf(1)
    for j in range(n):
        pivot=next((i for i in range(j,n)
                    if interval_excludes_zero(a[i][j])),None)
        if pivot is None:
            raise ArithmeticError(f'No certified nonzero pivot in column {j}')
        if pivot != j:
            a[j],a[pivot]=a[pivot],a[j]
            determinant=-determinant
        p=a[j][j]
        determinant*=p
        for i in range(j+1,n):
            is_exact_zero = (a[i][j].a == 0 and a[i][j].b == 0)
            if not is_exact_zero:
                factor=a[i][j]/p
                for k in range(j+1,n):
                    a[i][k]=a[i][k]-factor*a[j][k]
            a[i][j]=mp.iv.mpf(0)
    return determinant

D=determinant_interval(M)
assert D.b < 0, f'Determinant interval is not certified negative: {D}'
print('PASS: 49 independent spherical harmonics through degree 6.')
print('PASS: first 49 lexicographic Q6 sample points give a nonsingular 49x49 evaluation minor.')
print('Certified determinant enclosure (80 decimal digits):')
print(D)
print('Conclusion: exact rank of the normalized 64x49 spherical-harmonic evaluation matrix is 49.')

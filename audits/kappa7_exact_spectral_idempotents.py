#!/usr/bin/env python3
"""Exact certificate for the kappa_7 spectral/Galois intertwiner."""
from __future__ import annotations
import sympy as sp

x = sp.symbols("x")
S = sp.Poly(x**6 - 249*x**4 + 171*x**2 - 27, x)
N = 6
F = {
    "id": x, "o2": -x,
    "o3a": sp.Rational(213,8)*x-sp.Rational(1367,12)*x**3+sp.Rational(11,24)*x**5,
    "o3b": -sp.Rational(213,8)*x+sp.Rational(1367,12)*x**3-sp.Rational(11,24)*x**5,
    "o6a": -sp.Rational(145,2)*x+sp.Rational(995,6)*x**3-sp.Rational(2,3)*x**5,
    "o6b": sp.Rational(145,2)*x-sp.Rational(995,6)*x**3+sp.Rational(2,3)*x**5,
}

def red(expr):
    return sp.rem(sp.Poly(sp.expand(expr), x), S).as_expr()

def automorphism_matrix(image):
    cols=[]
    for j in range(N):
        p=sp.Poly(red(image**j),x)
        cols.append(sp.Matrix([p.coeff_monomial(x**i) for i in range(N)]))
    return sp.Matrix.hstack(*cols)

def power_traces(max_power):
    coeff=[sp.Integer(1),0,-249,0,171,0,-27]
    p=[sp.Integer(6)]
    for k in range(1,max_power+1):
        if k<=N:
            value=sum(coeff[i]*p[k-i] for i in range(1,k))+k*coeff[k]
        else:
            value=sum(coeff[i]*p[k-i] for i in range(1,N+1))
        p.append(sp.expand(-value))
    return p

def main():
    matrices={}
    for name,image in F.items():
        assert red((x**6-249*x**4+171*x**2-27).subs(x,image))==0
        matrices[name]=automorphism_matrix(image)
    assert len({tuple(M) for M in matrices.values()})==6
    p=power_traces(2*N-2)
    G=sp.Matrix(N,N,lambda i,j:p[i+j])
    assert G==G.T and G.det()!=0
    for M in matrices.values():
        assert M.T*G*M==G
    T=matrices["o6a"]
    assert T**6==sp.eye(N)
    assert T**3==matrices["o2"]
    assert all(T**d!=sp.eye(N) for d in (1,2,3))
    z=sp.Symbol("z")
    assert sp.expand(T.charpoly(z).as_expr()-(z**6-1))==0
    traces=[sp.trace(T**j) for j in range(N)]
    assert traces==[6,0,0,0,0,0]
    assert matrices["o2"]**2==sp.eye(N)
    assert sp.trace(matrices["o2"])==0
    print("EXACT PASS: S(F_sigma(x)) = 0 mod S(x), all six automorphisms")
    print("EXACT PASS: all six automorphisms preserve Tr(xy)")
    print("EXACT PASS: regular C6 action; tau^3(kappa)=-kappa")
    print("Trace Gram determinant:",G.det())
    print("C6 character:",traces)
    print("C6 characteristic polynomial:",sp.factor(T.charpoly(z).as_expr()))

if __name__=="__main__":
    main()

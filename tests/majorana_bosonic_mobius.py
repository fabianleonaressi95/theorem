#!/usr/bin/env python3
"""Exact audit of so(6)=u(3) plus pair sectors and a Z2/Pin toy transport.
Requires sympy. Run: python tests/majorana_bosonic_mobius.py
This is not a physical model of a liquid-crystal möbiuson.
"""
import sympy as s
I=s.I; E=s.eye(2); Z=s.diag(1,-1); ANN=s.Matrix([[0,1],[0,0]]); ID=s.eye(8)
def kron(xs):
    out=s.Matrix([[1]])
    for x in xs: out=s.kronecker_product(out,x)
    return out
c=[kron([Z if j<a else ANN if j==a else E for j in range(3)]) for a in range(3)]
cd=[x.conjugate().T for x in c]
gamma=[]
for a in range(3): gamma += [c[a]+cd[a], -I*(c[a]-cd[a])]
def zero(M): return M.applyfunc(s.simplify)==s.zeros(M.rows,M.cols)
B=[I*gamma[i]*gamma[j] for i in range(6) for j in range(i+1,6)]
assert all(zero(x-x.conjugate().T) for x in B)
assert s.Matrix.hstack(*[x.reshape(64,1) for x in B]).rank()==15
lam=[
s.Matrix([[0,1,0],[1,0,0],[0,0,0]]),s.Matrix([[0,-I,0],[I,0,0],[0,0,0]]),
s.diag(1,-1,0),s.Matrix([[0,0,1],[0,0,0],[1,0,0]]),
s.Matrix([[0,0,-I],[0,0,0],[I,0,0]]),s.Matrix([[0,0,0],[0,0,1],[0,1,0]]),
s.Matrix([[0,0,0],[0,0,-I],[0,I,0]]),s.diag(1,1,-2)/s.sqrt(3)]
T=[]
for L in lam:
    X=s.zeros(8)
    for a in range(3):
        for b in range(3): X+=s.Rational(1,2)*L[a,b]*cd[a]*c[b]
    T.append(X.applyfunc(s.simplify))
N=sum((cd[a]*c[a] for a in range(3)),s.zeros(8)); U=N-s.Rational(3,2)*ID
Pdag=[]
for a in range(3):
    X=s.zeros(8)
    for b in range(3):
        for d in range(3): X+=s.Rational(1,2)*s.LeviCivita(a,b,d)*cd[b]*cd[d]
    Pdag.append(X.applyfunc(s.simplify))
Pann=[x.conjugate().T for x in Pdag]
sector=T+[U]+Pdag+Pann
assert len(sector)==15
assert s.Matrix.hstack(*[x.reshape(64,1) for x in sector]).rank()==15
assert s.Matrix.hstack(*[x.reshape(64,1) for x in B+sector]).rank()==15
Parity=s.diag(*[(-1)**sum((k>>(2-j))&1 for j in range(3)) for k in range(8)])
for X in Pdag+Pann: assert zero(Parity*X-X*Parity)
assert not zero(Pann[0]*Pdag[0]-Pdag[0]*Pann[0]-ID)
edges=[1,1,1,-1]; hol=s.prod(edges); assert hol==-1
g=[-1,1,-1,1]; gauged=[g[i]*edges[i]*g[(i+1)%4] for i in range(4)]
assert s.prod(gauged)==hol
G=gamma[0]; R=[-G*x*G for x in gamma]; signs=[]
for x,y in zip(R,gamma):
    if zero(x-y): signs.append(1)
    elif zero(x+y): signs.append(-1)
    else: raise AssertionError("Clifford reflection failed")
assert signs==[-1,1,1,1,1,1]
for i in range(6):
    for j in range(i+1,6):
        assert zero(G*(I*gamma[i]*gamma[j])*G-signs[i]*signs[j]*(I*gamma[i]*gamma[j]))
print("PASS: 15 independent Hermitian Clifford bivectors")
print("PASS: 8 su(3) + centred U(1) + 3 pair creation + 3 pair annihilation")
print("PASS: 15 operators span exactly the same so(6) bivector space")
print("PASS: pair operators are parity-even but not canonical bosons")
print("PASS: C4 Z2 cycle holonomy -1 is gauge invariant")
print("PASS: Pin twisted-adjoint reflection acts exactly on vectors and bivectors")
print("LIMIT: toy transport only; identification with physical möbiuson remains OPEN")

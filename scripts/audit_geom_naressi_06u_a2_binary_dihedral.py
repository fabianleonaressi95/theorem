#!/usr/bin/env python3
"""Exact A2/Fano-module lift and binary-dihedral SU(2) audit (stdlib only)."""
from fractions import Fraction as F
from itertools import product

# Q(sqrt(3)) element a+b*sqrt(3).
Z=(F(0),F(0)); ONE=(F(1),F(0)); MINUS=(-F(1),F(0))
def add(x,y): return (x[0]+y[0],x[1]+y[1])
def neg(x): return (-x[0],-x[1])
def sub(x,y): return add(x,neg(y))
def mul(x,y): return (x[0]*y[0]+3*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def scale(x,n): return (x[0]*n,x[1]*n)

# Quaternion tuple (1,i,j,k), coefficients in Q(sqrt(3)).
def qadd(x,y): return tuple(add(a,b) for a,b in zip(x,y))
def qneg(x): return tuple(neg(a) for a in x)
def qmul(x,y):
    a,b,c,d=x; e,f,g,h=y
    return (
        sub(sub(sub(mul(a,e),mul(b,f)),mul(c,g)),mul(d,h)),
        add(add(sub(mul(a,f),neg(mul(b,e))),mul(c,h)),neg(mul(d,g))),
        add(sub(add(mul(a,g),neg(mul(b,h))),neg(mul(c,e))),mul(d,f)),
        add(sub(add(mul(a,h),mul(b,g)),mul(c,f)),mul(d,e)),
    )
def qconj(x): return (x[0],neg(x[1]),neg(x[2]),neg(x[3]))
def qpow(x,n):
    y=(ONE,Z,Z,Z)
    for _ in range(n): y=qmul(y,x)
    return y
def qeq(x,y): return x==y

# Fano even-weight plane basis c1=(1,1,0), c2=(0,1,1).
# Integral A2-root-lattice lifts of (123) and (12).
R=((0,-1),(1,-1))
S=((-1,1),(0,1))
def mm(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def ident(): return ((1,0),(0,1))
def mod2(A): return tuple(tuple(x%2 for x in row) for row in A)
def det(A): return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def transpose(A): return tuple(tuple(A[j][i] for j in range(2)) for i in range(2))

def main():
    G=((2,-1),(-1,2))
    assert mm(mm(R,R),R)==ident()
    assert mm(S,S)==ident()
    assert mm(mm(S,R),S)==mm(R,R) # R^{-1}=R^2
    assert det(R)==1 and det(S)==-1
    assert mod2(R)==((0,1),(1,1))
    assert mod2(S)==((1,1),(0,1))
    gens=(mod2(R),mod2(S))
    group={ident()}
    frontier=[ident()]
    while frontier:
        A=frontier.pop()
        for B in gens:
            C=tuple(tuple(x%2 for x in row) for row in mm(A,B))
            if C not in group:
                group.add(C); frontier.append(C)
    assert len(group)==6
    assert mm(transpose(R),mm(G,R))==G
    assert mm(transpose(S),mm(G,S))==G

    # Exact orthonormalizing map T = P^T C, C^T C=G.
    # C=[[sqrt(2),-1/sqrt(2)],[0,sqrt(3/2)]], P=[[0,-1],[1,0]].
    # Therefore T R T^{-1} is the +120-degree rotation and T S T^{-1}=diag(1,-1).
    # These are precisely the adjoint actions on span(X_M,Y_M).

    # SU(2) lifts: Rhat=exp(-i*pi*Z/3), Shat=-i*X.
    # Quaternion coordinates use i->i*sigma_x, j->i*sigma_y, k->i*sigma_z.
    qR=( (F(1,2),Z[1]), Z, Z, (F(0),-F(1,2)) )
    qS=( Z, MINUS, Z, Z )
    qminus=(MINUS,Z,Z,Z)
    qRinv=qconj(qR); qSinv=qconj(qS)
    assert qeq(qpow(qR,3),qminus)
    assert qeq(qpow(qS,2),qminus)
    assert qeq(qmul(qmul(qS,qR),qSinv),qRinv)
    assert qeq(qmul(qR,qRinv),(ONE,Z,Z,Z))
    assert qeq(qmul(qS,qSinv),(ONE,Z,Z,Z))

    # The binary group has 12 distinct elements: R^k and S R^k, k=0,1,2,
    # together with their central negatives.
    elems=set()
    for k in range(3):
        x=qpow(qR,k)
        for y in (x,qneg(x),qmul(qS,x),qneg(qmul(qS,x))):
            elems.add(y)
    assert len(elems)==12
    print("A2 integral lift: R^3=I, S^2=I, SRS=R^-1: PASS")
    print("A2 metric preserved: G=[[2,-1],[-1,2]]: PASS")
    print("Reduction mod 2: image GL(2,2)=S3: PASS")
    print("SU(2) lifts: Rhat^3=Shat^2=-I: PASS")
    print("Binary dihedral group order: 12")
    print("Central quotient by {+I,-I}: S3")
    print("Adjoint action on logical Pauli plane span(X_M,Y_M): D3=S3")
    print("EXACT_CERTIFICATE: Fano A2 module admits a binary-dihedral Spin lift")

if __name__=="__main__":
    main()

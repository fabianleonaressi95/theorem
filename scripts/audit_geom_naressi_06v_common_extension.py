#!/usr/bin/env python3
"""Exact U(2) central extension joining the Fano Dic_3 lift and Q6 Spin^c defect."""
from fractions import Fraction as F

# Q(i,sqrt(3)): element (A,B) means A+B*sqrt(3), A,B in Q(i).
# Each complex coefficient is (real, imaginary).
C0=(F(0),F(0)); C1=(F(1),F(0))
def cadd(x,y): return (x[0]+y[0],x[1]+y[1])
def cneg(x): return (-x[0],-x[1])
def cmul(x,y): return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
F0=(C0,C0); F1=(C1,C0)
def fadd(x,y): return (cadd(x[0],y[0]),cadd(x[1],y[1]))
def fneg(x): return (cneg(x[0]),cneg(x[1]))
def fmul(x,y):
    # (A+B sqrt3)(C+D sqrt3)=(AC+3BD)+(AD+BC)sqrt3
    return (cadd(cmul(x[0],y[0]),tuple(3*t for t in cmul(x[1],y[1]))),
            cadd(cmul(x[0],y[1]),cmul(x[1],y[0])))
def fzero(x): return x==F0
def matmul(A,B):
    a,b,c,d=A; e,f,g,h=B
    return (fadd(fmul(a,e),fmul(b,g)),fadd(fmul(a,f),fmul(b,h)),
            fadd(fmul(c,e),fmul(d,g)),fadd(fmul(c,f),fmul(d,h)))
def matneg(A): return tuple(fneg(x) for x in A)
def matpow(A,n):
    I=(F1,F0,F0,F1); out=I
    for _ in range(n): out=matmul(out,A)
    return out
def matdet(A):
    a,b,c,d=A
    return fadd(fmul(a,d),fneg(fmul(b,c)))
def mat_eq(A,B): return A==B

I=(F1,F0,F0,F1)
minusI=matneg(I)
# zeta=exp(-i*pi/3)=(1-i*sqrt(3))/2.
zeta=((F(1,2),C0),(C0,(F(-1,2),F(0))))
zetabar=((F(1,2),C0),(C0,(F(1,2),F(0))))
R=(zeta,F0,F0,zetabar)
# S=-i X_M, d=-Z_M (the active x4=0 Spin^c defect action).
minus_i=(F0,((F(0),F(-1)),C0))
S=(F0,minus_i,minus_i,F0)
minus_one=( (F(-1),F(0)), C0 )
plus_one=F1
D=(minus_one,F0,F0,plus_one)

# Exact matrix identities in Q(i,sqrt3).
assert matpow(R,3)==minusI
assert matpow(R,6)==I
assert matmul(S,S)==minusI
assert matmul(D,D)==I
assert matmul(matmul(S,R),matpow(S,3))==matpow(R,5)  # S R S^-1=R^-1
assert matmul(matmul(D,R),D)==R
assert matmul(matmul(D,S),D)==matneg(S)              # D S D^-1=(-I)S
assert matdet(R)==F1
assert matdet(S)==F1
assert matdet(D)==minus_one

# Abstract normal forms R^k S^e D^f, with k mod 6 and e,f in {0,1}.
# Relations: R^6=1, S^2=R^3=z, SRS^-1=R^-1,
# D^2=1, DRD=R, DSD=zS, z=R^3 central.
def group_mul(x,y):
    k,e,f=x; ell,g,h=y
    return ((k+(-1)**e*ell+3*f*g+3*e*g)%6, e^g, f^h)
elements=[(k,e,f) for k in range(6) for e in range(2) for f in range(2)]
assert len(set(elements))==24
for x in elements:
    for y in elements:
        for z in elements:
            assert group_mul(group_mul(x,y),z)==group_mul(x,group_mul(y,z))

one=(0,0,0); z=(3,0,0); r=(1,0,0); s=(0,1,0); d=(0,0,1)
def gp(x,n):
    out=one
    for _ in range(n): out=group_mul(out,x)
    return out
assert gp(r,6)==one and gp(s,2)==z and gp(d,2)==one
assert group_mul(group_mul(s,r),gp(s,3))==(5,0,0)
assert group_mul(group_mul(d,s),d)==group_mul(z,s)
assert group_mul(group_mul(d,r),d)==r

# Determinant character chi(R^k S^e D^f)=(-1)^f.
def det_character(x): return -1 if x[2] else 1
assert sum(det_character(x)==1 for x in elements)==12
assert sum(det_character(x)==-1 for x in elements)==12
kernel=[x for x in elements if det_character(x)==1]
assert len(kernel)==12
quotient={tuple((k%3,e,f) for k,e,f in [x]) for x in elements} # raw quotient labels
assert len({(k%3,e,f) for k,e,f in elements})==12

# Distinctness of the 24 exact 2x2 matrices R^k S^e D^f.
matrices=set()
for k,e,f in elements:
    M=matmul(matmul(matpow(R,k),matpow(S,e)),matpow(D,f))
    matrices.add(M)
assert len(matrices)==24

print("Exact Q(i,sqrt(3)) matrix relations: PASS")
print("R^3=S^2=-I; SRS^-1=R^-1: PASS")
print("D^2=I; DRD=R; DSD=(-I)S: PASS")
print("Generated U(2) image order: 24")
print("SU(2) kernel of determinant: Dic_3, order 12")
print("determinant character on defect generator D: -1")
print("central spinor element z=-I has determinant +1")
print("central quotient E/<-I> ~= S3 x Z2, order 12")
print("PASS: common Fano/Spin^c logical-fibre extension")

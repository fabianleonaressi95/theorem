#!/usr/bin/env python3
"""T303p: seven line-local decompositions of the centered Fano module.

All projector arithmetic is exact over fractions.Fraction. The two Q6
channels are kept independent: their local line labels form a 7 x 7
transitive family under GL(3,2) x GL(3,2).
"""
from __future__ import annotations
from fractions import Fraction as F
import itertools
import json

BITS=(0,1)
POINTS=[x for x in itertools.product(BITS, repeat=3) if x!=(0,0,0)]
INDEX={x:i for i,x in enumerate(POINTS)}
BASE_LINE={(0,1,1),(1,0,1),(1,1,0)}
A_INT=[[2,2,-2],[2,-2,2],[0,0,0],[-2,2,2],[0,0,0],[0,0,0],[-2,-2,-2]]
W_BASE=[-3,-3,4,-3,4,4,-3]

def det_mod2(M):
    a=[list(r) for r in M]; rank=0
    for c in range(3):
        p=next((i for i in range(rank,3) if a[i][c]),None)
        if p is None: continue
        a[rank],a[p]=a[p],a[rank]
        for i in range(3):
            if i!=rank and a[i][c]:
                a[i]=[x^y for x,y in zip(a[i],a[rank])]
        rank+=1
    return rank==3

def all_gl():
    out=[]
    for z in itertools.product(BITS,repeat=9):
        M=tuple(tuple(z[3*i+j] for j in range(3)) for i in range(3))
        if det_mod2(M): out.append(M)
    return out

def apply(M,x):
    return tuple(sum(M[i][j]*x[j] for j in range(3))%2 for i in range(3))

def image_line(M,line):
    return frozenset(apply(M,x) for x in line)

def mm(A,B):
    return [[sum((A[i][k]*B[k][j] for k in range(len(B))),F(0))
             for j in range(len(B[0]))] for i in range(len(A))]
def tr(A): return [list(r) for r in zip(*A)]
def add(A,B): return [[A[i][j]+B[i][j] for j in range(len(A[0]))] for i in range(len(A))]
def sub(A,B): return [[A[i][j]-B[i][j] for j in range(len(A[0]))] for i in range(len(A))]
def scale(c,A): return [[c*x for x in r] for r in A]
def trace(A): return sum((A[i][i] for i in range(len(A))),F(0))
def zero(n,m): return [[F(0) for _ in range(m)] for _ in range(n)]
def eye(n): return [[F(int(i==j)) for j in range(n)] for i in range(n)]
def perm_matrix(M):
    P=[[F(0) for _ in range(7)] for _ in range(7)]
    for j,x in enumerate(POINTS): P[INDEX[apply(M,x)]][j]=F(1)
    return P

def audit():
    G=all_gl()
    assert len(G)==168
    lines=sorted({frozenset((x,y,tuple((x[i]^y[i]) for i in range(3))))
                  for x in POINTS for y in POINTS if x!=y})
    # Each line is a 3-point projective line; there are exactly seven.
    assert len(lines)==7 and all(len(L)==3 for L in lines)
    assert all(tuple(sorted(L))==tuple(sorted(image_line(g,BASE_LINE)))
               for g in [] )  # empty structural guard; orbit checked below
    orbit={image_line(g,BASE_LINE) for g in G}
    assert orbit==set(lines)

    A=[[F(x) for x in row] for row in A_INT]
    J=[[F(1) for _ in range(7)] for _ in range(7)]
    I=eye(7)
    base_w=[[F(x)] for x in W_BASE]
    local={}
    for L in lines:
        g=next(g for g in G if image_line(g,BASE_LINE)==L)
        P=perm_matrix(g)
        AL=mm(P,A)
        PL=scale(F(1,16),mm(AL,tr(AL)))
        w=mm(P,base_w)
        P1=scale(F(1,84),mm(w,tr(w)))
        Pres=sub(sub(I,scale(F(1,7),J)),PL)
        P2=sub(Pres,P1)
        # The local 2-plane is exactly the zero-sum plane supported on L.
        direct=zero(7,7)
        ids=[INDEX[x] for x in L]
        for i in ids:
            for j in ids:
                direct[i][j]=F(2,3) if i==j else F(-1,3)
        assert P2==direct
        assert mm(Pres,Pres)==Pres and mm(P1,P1)==P1 and mm(P2,P2)==P2
        assert mm(Pres,P1)==P1 and mm(P1,P2)==zero(7,7)
        assert [trace(PL),trace(Pres),trace(P1),trace(P2)]==[F(3),F(3),F(1),F(2)]
        assert mm(PL,P1)==zero(7,7) and mm(PL,P2)==zero(7,7)
        # The line stabilizer has 24 elements and preserves the full split.
        stab=[h for h in G if image_line(h,L)==L]
        assert len(stab)==24
        for h in stab:
            Q=perm_matrix(h); Qt=tr(Q)
            assert mm(mm(Q,PL),Qt)==PL
            assert mm(mm(Q,P1),Qt)==P1
            assert mm(mm(Q,P2),Qt)==P2
        local[L]={"representative":g,"panel":PL,"fixed":P1,"plane":P2,
                  "stabilizer_order":len(stab)}

    # Distinct local 2-planes meet trivially; their principal overlap is 4/9.
    pair_overlaps=[]
    for i,L in enumerate(lines):
        for M in lines[i+1:]:
            assert len(L & M)==1
            overlap=trace(mm(local[L]["plane"],local[M]["plane"]))
            assert overlap==F(4,9)
            pair_overlaps.append(str(overlap))
    assert len(pair_overlaps)==21

    # Seven choices in each independently framed channel: 49 ordered pairs.
    # GxG has order 168^2; stabilizer of a chosen pair of lines is 24^2.
    product_order=len(G)**2
    pair_stabilizer=24**2
    pair_orbit=product_order//pair_stabilizer
    assert pair_orbit==49
    return {
      "audit":"T303P_SEVEN_LOCAL_FANO_DECOMPOSITIONS","status":"PASS",
      "fano_geometry":{"points":7,"lines":len(lines),"points_per_line":3,
        "line_stabilizer_order":24,"line_orbit_size":len(G)//24},
      "local_decomposition":{
        "formula":"1_perp = V_panel(L)_3 orthogonal_sum R*w_L orthogonal_sum V_2(L)",
        "panel_projector":"P_panel(L)=A_L A_L^T/16, A_L=P(g_L)A",
        "fixed_vector":"w_L=P(g_L)w; entries +4 on L and -3 off L",
        "fixed_projector":"P_1(L)=w_L w_L^T/84",
        "residual_plane":"P_2(L) has entries 2/3 on line diagonal, -1/3 on distinct line points, 0 elsewhere",
        "certified_lines":len(local),"all_projector_identities_exact":True,
        "all_7_stabilizers_checked":True,"stabilizer_checks":7*24},
      "relations_between_local_planes":{
        "unordered_line_pairs":len(pair_overlaps),
        "intersection_dimension":0,
        "trace_of_projector_product":"4/9 for every distinct line pair",
        "interpretation":"seven distinct, non-orthogonal local 2-planes in the same centered 6-space"},
      "two_channel_product":{
        "group":"GL(3,2)_L x GL(3,2)_R","group_order":product_order,
        "local_line_pairs":pair_orbit,"pair_stabilizer_order":pair_stabilizer,
        "orbit_stabilizer":"28224/576=49",
        "interpretation":"49 ordered pairs (L_left,L_right); the two line choices are independent"},
      "epistemic":{
        "seven_local_splits":"EXACT_RATIONAL_PROJECTOR_CERTIFICATE",
        "pairwise_plane_relations":"EXACT_RATIONAL_CERTIFICATE",
        "49_two_channel_locality_choices":"EXACT_FINITE_ORBIT_STABILIZER",
        "continuous_Jitterbug_realization":"OPEN",
        "physical_spin_or_actuator_interpretation":"OPEN"}
    }

if __name__=="__main__": print(json.dumps(audit(),indent=2,sort_keys=True))

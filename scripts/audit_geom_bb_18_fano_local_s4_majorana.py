#!/usr/bin/env python3
"""Exact GEOM-BB-18 audit: S4 restriction, orientation twist, and Majorana J bundle."""
from __future__ import annotations
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts.audit_t306_fano_stabilizer_frame_cocycle import (
    E1, act, gl32, inverse_table, build_local_rotation_representation,
    local_s4_permutation,
)

I3R=tuple(tuple(F(int(i==j)) for j in range(3)) for i in range(3))
I6=tuple(tuple(F(int(i==j)) for j in range(6)) for i in range(6))

def sign_perm(p):
    n=sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))
    return -1 if n%2 else 1

def cycle_type(p):
    seen=set(); lengths=[]
    for i in range(4):
        if i not in seen:
            j,n=i,0
            while j not in seen:
                seen.add(j); j,n=p[j],n+1
            lengths.append(n)
    return tuple(sorted(lengths,reverse=True))

def char_two(p):
    return {(1,1,1,1):2,(2,1,1):0,(2,2):2,(3,1):-1,(4,):0}[cycle_type(p)]

def tr(a): return tuple(tuple(a[j][i] for j in range(len(a))) for i in range(len(a[0])))
def mm(a,b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(len(b))) for j in range(len(b[0]))) for i in range(len(a)))
def bd(a,b):
    n,m=len(a),len(b)
    return tuple(tuple(a[i][j] if i<n and j<n else b[i-n][j-n] if i>=n and j>=n else F(0)
                       for j in range(n+m)) for i in range(n+m))
def jq(q):
    qt=tr(q)
    return tuple(tuple(F(0) if i<3 and j<3 else -qt[i][j-3] if i<3 else
                       q[i-3][j] if j<3 else F(0) for j in range(6)) for i in range(6))

def audit():
    G=gl32(); assert len(G)==168
    inv=inverse_table(G)
    H,rho=build_local_rotation_representation(G,inv)
    assert len(H)==24
    points=((0,0,1),(0,1,0),(0,1,1),(1,0,0),(1,0,1),(1,1,0),(1,1,1))
    classes={}
    for h in H:
        p=local_s4_permutation(h,inv); typ=cycle_type(p); eps=sign_perm(p)
        chi_v=sum(act(h,u)==u for u in points)-1
        chi_std=sum(p[i]==i for i in range(4))-1
        chi_rho=sum(rho[h][i][i] for i in range(3))
        assert chi_v==1+char_two(p)+chi_std
        assert chi_rho==eps*chi_std
        classes[typ]=classes.get(typ,0)+1
    assert classes=={(1,1,1,1):1,(2,1,1):6,(2,2):3,(3,1):8,(4,):6}
    rotations=tuple(set(rho.values())); assert len(rotations)==24
    for r in rotations:
        assert mm(tr(r),r)==I3R
    minusI=tuple(tuple(F(-1 if i==j else 0) for j in range(6)) for i in range(6))
    for q in rotations:
        assert mm(jq(q),jq(q))==minusI
    covariance=0
    for rl in rotations:
        for rr in rotations:
            d=bd(rl,rr); dt=tr(d)
            for q in rotations:
                qp=mm(mm(rr,q),tr(rl))
                assert mm(mm(d,jq(q)),dt)==jq(qp)
                covariance+=1
        d=bd(rl,rl)
        assert mm(mm(d,jq(I3R)),tr(d))==jq(I3R)
    # Oriented swap S=(0 I;-I 0) has square -I and sends J_Q to J_(Q^-1).
    z=tuple(tuple(F(0) for _ in range(3)) for _ in range(3))
    s=tuple(tuple(F(1) if i<3 and j>=3 and i==j-3 else
                   F(-1) if i>=3 and j<3 and i-3==j else F(0)
                   for j in range(6)) for i in range(6))
    assert mm(s,s)==minusI
    for q in rotations:
        assert mm(mm(s,jq(q)),tr(s))==jq(tr(q))
    # Unsigned swap is involutive and sends J_Q to -J_(Q^-1).
    s0=tuple(tuple(F(1) if (i<3<=j and i==j-3) or (j<3<=i and i-3==j) else F(0)
                    for j in range(6)) for i in range(6))
    assert mm(s0,s0)==I6
    for q in rotations:
        assert mm(mm(s0,jq(q)),tr(s0))==tuple(tuple(-x for x in row) for row in jq(tr(q)))
    return {"status":"PASS","group_orders":{"GL3_2":168,"point_stabilizer_S4":24},
            "S4_class_counts":{str(k):v for k,v in classes.items()},
            "restriction":"V6|S4 = 1 + 2 + 3_std",
            "proper_rotation_twist":"rho = sign tensor 3_std",
            "distinct_local_SO3_rotations":len(rotations),
            "covariance_checks":covariance,
            "diagonal_fixed_complex_structure_checks":24,
            "oriented_swap":"S J_Q S^-1 = J_(Q^-1); S^2=-I",
            "unsigned_swap":"S0 J_Q S0^-1 = -J_(Q^-1); S0^2=I",
            "all_arithmetic_exact":True}

if __name__=="__main__":
    import json
    print(json.dumps(audit(),indent=2,sort_keys=True))

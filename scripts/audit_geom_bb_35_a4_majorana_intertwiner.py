#!/usr/bin/env python3
"""GEOM-BB-35: exact A4 intertwiner between the two Fano triplets."""
from fractions import Fraction as F
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import sympy as sp
from scripts.audit_geom_bb_33_explicit_fano_bivector_intertwiner import enumerate_gl32, LINES, w_rep
from scripts.audit_geom_bb_34_fano_s4_orthogonal_projectors import run as run34

def cycle_type(p):
    seen=set(); out=[]
    for i in range(len(p)):
        if i not in seen:
            j=i; n=0
            while j not in seen: seen.add(j); n+=1; j=p[j]
            out.append(n)
    return tuple(sorted(out,reverse=True))

def mat(a):
    return sp.Matrix([[sp.Rational(x.numerator,x.denominator) if isinstance(x,F) else sp.Rational(x) for x in row] for row in a])

def basis_of(P):
    return sp.Matrix.hstack(*mat(P).columnspace())

def rep_on_basis(g,B,GW):
    R=mat(w_rep(g)); gram=B.T*GW*B
    X=gram.inv()*B.T*GW*R*B
    assert B*X==R*B
    return X

def run():
    data=run34()
    P3=mat(data["source_projectors_exact_rational"]["3"])
    P3p=mat(data["source_projectors_exact_rational"]["3p"])
    GW=sp.zeros(14)
    for k in range(7):
        GW[2*k,2*k]=2; GW[2*k,2*k+1]=1
        GW[2*k+1,2*k]=1; GW[2*k+1,2*k+1]=2
    B3=basis_of(P3); B3p=basis_of(P3p)
    assert B3.shape==(14,3) and B3p.shape==(14,3)
    point=1; nonincident=[L for L in LINES if point not in L]
    A4=[]; s4=[]
    for g in enumerate_gl32():
        if g[point]!=point: continue
        p=tuple(nonincident.index(tuple(sorted(g[x] for x in L))) for L in nonincident)
        ct=cycle_type(p); s4.append((g,ct))
        if ct in ((1,1,1,1),(2,2),(3,1)): A4.append(g)
    assert len(s4)==24 and len(A4)==12
    reps=[(rep_on_basis(g,B3,GW),rep_on_basis(g,B3p,GW)) for g in A4]
    x=sp.symbols("x0:9"); Xvar=sp.Matrix(3,3,x); equations=[]
    for R,S in reps: equations.extend(list(S*Xvar-Xvar*R))
    coeff,_=sp.linear_eq_to_matrix(equations,x); null=coeff.nullspace()
    assert len(null)==1
    X=sp.Matrix(3,3,null[0]); assert X.det()!=0
    for R,S in reps: assert S*X==X*R
    transposition=next(g for g,ct in s4 if ct==(2,1,1))
    Rt=rep_on_basis(transposition,B3,GW); St=rep_on_basis(transposition,B3p,GW)
    assert St*X-X*Rt != sp.zeros(3)
    Gs=B3.T*GW*B3; Gt=B3p.T*GW*B3p; pulled=X.T*Gt*X
    c=None
    for i in range(3):
        for j in range(3):
            if Gs[i,j]!=0: c=sp.factor(pulled[i,j]/Gs[i,j]); break
        if c is not None: break
    assert c is not None and c>0 and pulled==c*Gs
    # Normalize the intertwiner and construct the actual order-four exchange.
    M=X/sp.sqrt(c); Minv=M.inv()
    Z=sp.zeros(3); I3=sp.eye(3)
    E=Z.row_join(Minv).col_join((-M).row_join(Z))
    G6sum=sp.diag(Gs,Gt)
    assert E*E == -sp.eye(6)
    assert E.T*G6sum*E == G6sum
    for R,S in reps:
        D=sp.diag(R,S)
        assert D*E == E*D
    eye_g=next(g for g,ct in s4 if ct==(2,2) and
      tuple(nonincident.index(tuple(sorted(g[x] for x in L))) for L in nonincident)==(2,3,0,1))
    Re3=rep_on_basis(eye_g,B3,GW); Re3p=rep_on_basis(eye_g,B3p,GW)
    assert Re3*X==X*Re3p and Re3**2==sp.eye(3) and Re3p**2==sp.eye(3)
    return {
      "A4_order":12,"A4_class_sizes":{"identity":1,"double_transpositions":3,"three_cycles":8},
      "A4_intertwiner_dimension":1,"intertwiner_coordinate_matrix":X,
      "intertwiner_determinant":sp.factor(X.det()),"metric_scale_c":c,
      "metric_conformality_exact":True,"A4_equivariance_checks":12,
      "full_S4_transposition_obstruction_nonzero":True,
      "eye_exchange_is_in_A4":True,"eye_exchange_intertwining_exact":True,
      "orthogonal_intertwiner_unique_up_to_sign":True,"exchange_block_square":"-I_6",
      "interpretation":"A4 removes the sign twist; the two S4 triplets become equivalent on the proper tetrahedral subgroup. The order-four channel exchange is constructible, unique up to sign after metric normalization."
    }

if __name__=="__main__":
    import json
    print(json.dumps(run(),indent=2,default=str,sort_keys=True))

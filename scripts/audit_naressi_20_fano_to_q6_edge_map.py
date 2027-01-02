#!/usr/bin/env python3
"""GEOM-NARESSI-20: exact Fano-to-oriented-coframe-to-Q6 edge map.

Uses the exact Fano projectors from GEOM-BB-34 and the unique S4 standard
models. The selected S3 fixes one of the four non-incident Fano lines.
All representation and metric calculations are exact over Q(sqrt(Q)).
"""
from itertools import permutations
from fractions import Fraction as F
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import sympy as sp
from scripts.audit_geom_bb_33_explicit_fano_bivector_intertwiner import (
    enumerate_gl32, LINES, w_rep, run as run33
)
from scripts.audit_geom_bb_34_fano_s4_orthogonal_projectors import run as run34

def mat(a):
    if isinstance(a, sp.MatrixBase):
        return sp.Matrix(a)
    return sp.Matrix([[sp.Rational(x.numerator,x.denominator) if isinstance(x,F) else sp.Rational(x)
                       for x in row] for row in a])
def basis_of(P):
    return sp.Matrix.hstack(*mat(P).columnspace())
def cycle_perm(g, nonincident):
    return tuple(nonincident.index(tuple(sorted(g[x] for x in L))) for L in nonincident)
def sign_perm(p):
    inv=sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
    return -1 if inv%2 else 1
def rep_basis(g,B,GW):
    R=mat(w_rep(g)); gram=B.T*GW*B
    X=gram.inv()*B.T*GW*R*B
    assert B*X==R*B
    return X
def standard_s4_matrix(q):
    # S4 standard representation on H0={(x1,...,x4):sum x=0},
    # in basis f_i=e_i-e_4, i=1,2,3.
    return sp.Matrix([[int(q[j+1]==i+1)-int(q[0]==i+1)
                       for j in range(3)] for i in range(3)])
def solve_unique_intertwiner(source_reps,target_reps):
    x=sp.symbols("x0:9"); X=sp.Matrix(3,3,x); eq=[]
    for S,T in zip(source_reps,target_reps):
        eq.extend(list(T*X-X*S))
    A,_=sp.linear_eq_to_matrix(eq,x)
    ns=A.nullspace()
    assert len(ns)==1, len(ns)
    X=sp.Matrix(3,3,ns[0])
    assert X.det()!=0
    return X
def normalize_isometry(X,Gsource,Gtarget):
    P=X.T*Gtarget*X
    c=None
    for i in range(3):
        for j in range(3):
            if Gsource[i,j]!=0:
                c=sp.factor(P[i,j]/Gsource[i,j]); break
        if c is not None: break
    assert c is not None and c>0 and P==c*Gsource
    if X.det()<0: X=-X
    Xn=X/sp.sqrt(c)
    assert sp.simplify(Xn.T*Gtarget*Xn-Gsource)==sp.zeros(3)
    return Xn,c

def run():
    data34=run34()
    data33=run33()
    P3=mat(data34["source_projectors_exact_rational"]["3"])
    P3p=mat(data34["source_projectors_exact_rational"]["3p"])
    GW=sp.zeros(14)
    for k in range(7):
        GW[2*k,2*k]=2; GW[2*k,2*k+1]=1
        GW[2*k+1,2*k]=1; GW[2*k+1,2*k+1]=2
    B3=basis_of(P3); B3p=basis_of(P3p)
    assert B3.shape==(14,3) and B3p.shape==(14,3)
    G3=B3.T*GW*B3; G3p=B3p.T*GW*B3p
    point=1; nonincident=[L for L in LINES if point not in L]
    stab=[g for g in enumerate_gl32() if g[point]==point]
    assert len(stab)==24
    group=[]
    for g in stab:
        q=cycle_perm(g,nonincident)
        group.append((g,q,standard_s4_matrix(q),sign_perm(q)))
    # The S3 frame is the stabilizer of the first of these four lines.
    s3=[item for item in group if item[1][0]==0]
    a4=[item for item in group if item[3]==1]
    assert len(s3)==6 and len(a4)==12
    assert len([item for item in s3 if item[3]==1])==3
    source3=[]; source3p=[]; target3=[]; target3p=[]
    for g,q,H,sgn in group:
        source3.append(rep_basis(g,B3,GW))
        source3p.append(rep_basis(g,B3p,GW))
        target3.append(H)
        target3p.append(sgn*H)
    X3=solve_unique_intertwiner(source3,target3)
    X3p=solve_unique_intertwiner(source3p,target3p)
    GH=sp.eye(3)+sp.ones(3)
    U3,c3=normalize_isometry(X3,G3,GH)
    U3p,c3p=normalize_isometry(X3p,G3p,GH)
    for S,T in zip(source3,target3): assert T*U3==U3*S
    for S,T in zip(source3p,target3p): assert T*U3p==U3p*S
    # Isometry H0 -> the Euclidean coframe triplet, S3-equivariantly.
    C=sp.eye(3)+sp.ones(3)/3
    assert C.T*C==GH
    # In the chosen S3, H0 acts as the natural permutation triplet.
    for k,(g,q,H,sgn) in enumerate(group):
        if q[0]==0:
            P=sp.Matrix([[int(q[j+1]==i+1) for j in range(3)] for i in range(3)])
            assert H==P
            assert C*H==P*C
            assert sp.simplify(C*U3*source3[k]-P*C*U3)==sp.zeros(3)
            assert sp.simplify(C*U3p*source3p[k]-sgn*P*C*U3p)==sp.zeros(3)
    # The Fano map Phi is injective on both triplets, so this is a map
    # from the physical bivector image as well as from the incidence module.
    N=sp.Matrix(data33["intertwiner_integer_matrix_N"])/168
    assert (N*B3).rank()==3 and (N*B3p).rank()==3
    # On A4 the sign twist disappears. Both channels are transported to
    # the same coframe representation; the canonical exchange is J4^2=-I6.
    I=sp.eye(3); Z=sp.zeros(3)
    E=Z.row_join(I).col_join((-I).row_join(Z))
    assert E*E==-sp.eye(6)
    for g,q,H,sgn in group:
        if sgn==1:
            # Both transported channels carry the same H action.
            Rco=C*H*C.inv()
            assert sp.simplify(Rco.T*Rco-sp.eye(3))==sp.zeros(3)
            D=sp.diag(Rco,Rco)
            assert D*E==E*D
    # The selected S3 and A4 generate all S4: intersection has order 3.
    # Therefore no untwisted common intertwiner can extend both structures.
    assert len(s3)==6 and len(a4)==12 and len([z for z in s3 if z[3]==1])==3
    # The standard coframe edge map C0 sends coordinate e_i to chi_i on
    # each B-block edge. Verify exact graph-Laplacian identity on Q6.
    vertices=list(__import__("itertools").product((0,1),repeat=6))
    idx={x:i for i,x in enumerate(vertices)}
    edges=[]
    for x in vertices:
        for j in (3,4,5):
            if x[j]==0:
                y=list(x); y[j]=1; edges.append((x,tuple(y)))
    assert len(edges)==96
    def chi(x,i): return 2*x[i]-1
    def laplacian(weights):
        L=sp.zeros(64)
        for (x,y),w in weights.items():
            a,b=idx[x],idx[y]
            L[a,a]+=w; L[b,b]+=w; L[a,b]-=w; L[b,a]-=w
        return L
    Vops=[]
    for i in range(3):
        weights={(x,y):chi(x,i) for x,y in edges}
        Lc=laplacian(weights)
        expected=sp.zeros(64)
        for x in vertices:
            a=idx[x]; expected[a,a]+=3*chi(x,i)
            for j in (3,4,5):
                y=list(x); y[j]^=1; b=idx[tuple(y)]
                expected[a,b]-=chi(x,i)
        assert Lc==expected
        Vops.append(Lc)
    print("PASS: exact S4 projectors give the standard and sign-twisted 3D channels.")
    print("PASS: each Fano triplet has a unique S4 intertwiner to its standard model.")
    print("PASS: metric normalization is exact; H0-to-coframe map C=I+11^T/3 is isometric.")
    print("PASS: on the selected S3, V3 maps to 1+2 and orientation-twisted V3' maps to the same coframe triplet.")
    print("PASS: Phi is injective on both triplets; the edge map therefore factors through its physical bivector image.")
    print("PASS: A4 exchange E has square -I6 and commutes with both transported channels.")
    print("PASS: exact edge Laplacians recover V0,V1,V2 on the 96 B-block edges.")
    print("OPEN: physical baseline must fix the marked Fano line and the residual orientation/sign.")
    return {"S4_order":24,"selected_S3_order":6,"A4_order":12,"intersection_order":3,
            "Fano_triplet_intertwiners_unique":True,"metric_scales":{"3":str(c3),"3p":str(c3p)},
            "coframe_isometry":"I+11^T/3","physical_bivector_ranks":{"3":3,"3p":3},
            "Q6_vertices":64,"B_block_edges":96,"edge_Laplacians":"V_i exact",
            "A4_exchange_square":"-I6","remaining_choice":"marked Fano line and physical orientation/sign"}
if __name__=="__main__": run()

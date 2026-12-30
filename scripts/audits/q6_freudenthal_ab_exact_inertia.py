#!/usr/bin/env python3
"""Exact rational LDL inertia for Q6 A/B endpoint pencils.

A successful run certifies inertia(K - mu G) over Q.  It does not by itself
certify uniqueness of the crossing between endpoints.
"""
from __future__ import annotations
import json
from pathlib import Path
import sympy as sp
import q6_freudenthal_ab_exact_audit as exact

EPS = [sp.Rational(27579,40000), sp.Rational(13791,20000)]
MU = [sp.Rational(7047,100000), sp.Rational(704601,10000000)]
S = sp.diag(1,-1,0,0)

def block_diag(blocks):
    return sp.diag(*blocks)

def metric_blocks(vectors, bases, eps):
    H = sp.eye(4) + eps*S
    return [ [B.T*H*B for B in level] for level in bases ]

def gram_matrix(blocks):
    return block_diag([x for x in blocks])

def build_pencil(vectors, eps, mu):
    levels = exact.SIMPLICES
    bases = [[exact.local_basis(vectors, exact.support(s)) for s in level]
             for level in levels]
    dims = [sum(B.cols for B in level) for level in bases]
    offsets=[] 
    for level in bases:
        off=[]; n=0
        for B in level: off.append(n); n += B.cols
        offsets.append(off)
    cache={}; deltas=[]
    indices=[{s:i for i,s in enumerate(level)} for level in levels]
    for degree in (1,2):
        entries={}
        for ci, coface in enumerate(levels[degree]):
            ro=offsets[degree][ci]; Ico=exact.support(coface)
            for omitted in range(degree+1):
                face=coface[:omitted]+coface[omitted+1:]
                fi=indices[degree-1][face]; co=offsets[degree-1][fi]
                key=(exact.support(face),Ico)
                if key not in cache:
                    cache[key]=exact.inclusion(vectors,key[0],key[1],cache)
                X=cache[key]; sign=(-1)**omitted
                for i in range(X.rows):
                    for j in range(X.cols):
                        z=sign*X[i,j]
                        if z: entries[(ro+i,co+j)]=entries.get((ro+i,co+j),0)+z
        deltas.append(sp.SparseMatrix(dims[degree],dims[degree-1],
                                      {k:v for k,v in entries.items() if v}))
    gb=metric_blocks(vectors,bases,eps)
    G0,G1,G2=[gram_matrix(x) for x in gb[:3]]
    G0i=gram_matrix([x.inv() for x in gb[0]])
    D0=sp.SparseMatrix(dims[1],dims[0],{})
    # Build delta_0 too: it is needed by the degree-1 stiffness matrix.
    # Rebuild all three coboundaries with the same canonical inclusions.
    deltas_all=[]
    for degree in (1,2):
        deltas_all.append(deltas[degree-1])
    # delta_0 is assembled from vertices to edges.
    entries={}
    for ci,coface in enumerate(levels[1]):
        ro=offsets[1][ci]; Ico=exact.support(coface)
        for omitted in range(2):
            face=coface[:omitted]+coface[omitted+1:]
            fi=indices[0][face]; co=offsets[0][fi]
            key=(exact.support(face),Ico)
            if key not in cache: cache[key]=exact.inclusion(vectors,key[0],key[1],cache)
            X=cache[key]; sign=(-1)**omitted
            for i in range(X.rows):
                for j in range(X.cols):
                    z=sign*X[i,j]
                    if z: entries[(ro+i,co+j)]=entries.get((ro+i,co+j),0)+z
    D0=sp.SparseMatrix(dims[1],dims[0],{k:v for k,v in entries.items() if v})
    D1=deltas_all[1]
    # Degree-1 stiffness matrix in the cochain inner product.
    K=G1*D0*G0i*D0.T*G1 + D1.T*G2*D1
    A=K-mu*G1
    return A, dims[1]

def exact_sparse_inertia(M):
    """Fraction-free symmetric Bareiss elimination; exact integer pivots.

    A single positive common denominator clears all rational entries.  The
    signs of successive Bareiss pivot ratios are the exact LDL inertia signs.
    This avoids repeated rational Schur-complement divisions and denominator
    explosion.  A nonzero off-diagonal block with zero diagonal pivots is
    rejected rather than silently mis-certified.
    """
    n,m=M.shape
    if n!=m: raise ValueError("matrix is not square")
    entries={}; den=sp.Integer(1)
    for (i,j),v in M.todok().items():
        q=sp.Rational(v)
        if q: den=sp.ilcm(den,q.q)
    for (i,j),v in M.todok().items():
        q=sp.Rational(v)
        z=int(q*den)
        if z: entries[(i,j)]=z
    rows=[{} for _ in range(n)]
    for (i,j),v in entries.items(): rows[i][j]=v
    active=set(range(n)); positive=negative=0
    prev=1; pivots=[]
    for step in range(n):
        candidates=[i for i in active if rows[i].get(i,0)!=0]
        if not candidates:
            remaining=list(active)
            offdiag=any(rows[i].get(j,0)!=0 for i in remaining
                        for j in rows[i] if j in active and j!=i)
            if offdiag:
                raise ArithmeticError("singular 1x1 pivot block; exact 2x2 pivot required")
            zero=len(active)
            break
        p=min(candidates,key=lambda i: sum(1 for j in rows[i]
                                           if j in active and j!=i and rows[i][j]))
        d=rows[p][p]
        ratio_sign=1 if d*prev>0 else -1
        if ratio_sign>0: positive+=1
        else: negative+=1
        pivots.append({"pivot":str(d),"previous_pivot":str(prev),
                       "sign":ratio_sign})
        nbr=[j for j in rows[p] if j in active and j!=p and rows[p][j]!=0]
        vals={j:rows[p][j] for j in nbr}
        for ii,i in enumerate(nbr):
            ri=rows[i]
            for j in nbr[ii:]:
                numerator=d*ri.get(j,0)-vals[i]*vals[j]
                q,r=divmod(numerator,prev)
                if r:
                    raise ArithmeticError("Bareiss exact-division invariant failed")
                if q: ri[j]=q; rows[j][i]=q
                else: ri.pop(j,None); rows[j].pop(i,None)
        for i in nbr: rows[i].pop(p,None)
        rows[p].clear(); active.remove(p); prev=d
        if step and step%100==0:
            print(f"Bareiss pivots {step}/{n}; active={len(active)}",flush=True)
    else:
        zero=0
    return {"positive":positive,"negative":negative,"zero":zero,
            "pivot_count":len(pivots),"pivot_signs":[x["sign"] for x in pivots],
            "method":"fraction-free symmetric Bareiss",
            "common_denominator":str(den)}

def main():
    result={"status":"EXACT_CERTIFICATE","method":"fraction-free symmetric Bareiss inertia over a positive integer scaling",
            "degree":1,"endpoints":{}}
    for label,vectors in (("A",exact.A),("B",exact.B)):
        result["endpoints"][label]=[]
        for eps,mu in zip(EPS,MU):
            print(f"ASSEMBLE {label} epsilon={eps} mu={mu}",flush=True)
            M,n=build_pencil(vectors,eps,mu)
            print(f"INERTIA {label} dimension={n}",flush=True)
            inertia=exact_sparse_inertia(M)
            result["endpoints"][label].append({"epsilon":str(eps),"mu":str(mu),
                "matrix_dimension":n,"inertia":inertia})
    # For a degree-1 harmonic nullity of six, exactly six negative eigenvalues
    # of K-mu G means lambda_1 < mu; exactly seven means lambda_1 > mu.
    def neg(label,k): return result["endpoints"][label][k]["inertia"]["negative"]
    result["certified_comparisons"]={
      "A_left_below_mu":neg("A",0)==7,
      "B_left_above_mu":neg("B",0)==6,
      "A_right_above_mu":neg("A",1)==6,
      "B_right_below_mu":neg("B",1)==7}
    assert all(result["certified_comparisons"].values()), result["certified_comparisons"]
    result["crossing_existence"]="EXACT_BY_CONTINUITY_IF_METRIC_PENCIL_IS_CONTINUOUS_AND_POSITIVE_DEFINITE"
    result["uniqueness"]="OPEN: endpoint inertia does not prove a unique crossing"
    Path("audits/Q6_FREUDENTHAL_AB_EXACT_INERTIA.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))

if __name__=="__main__": main()

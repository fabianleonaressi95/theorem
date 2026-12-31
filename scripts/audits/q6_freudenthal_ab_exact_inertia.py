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
    """Exact sparse symmetric-indefinite block LDL^T with reconstruction."""
    from q6_exact_block_ldlt import exact_block_ldlt_inertia
    return exact_block_ldlt_inertia(M, progress_interval=50)

def main():
    result={"status":"RUNNING","method":"exact sparse symmetric block LDL^T over QQ",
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
    assert all(x["inertia"]["factorization_identity_verified_exactly"] for group in result["endpoints"].values() for x in group)
    assert all(x["inertia"]["zero"] == 0 for group in result["endpoints"].values() for x in group)
    result["status"]="EXACT_CERTIFICATE"
    result["crossing_existence"]="EXACT_BY_CONTINUITY_IF_METRIC_PENCIL_IS_CONTINUOUS_AND_POSITIVE_DEFINITE"
    result["uniqueness"]="OPEN: endpoint inertia does not prove a unique crossing"
    Path("audits/Q6_FREUDENTHAL_AB_EXACT_INERTIA.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))

if __name__=="__main__": main()

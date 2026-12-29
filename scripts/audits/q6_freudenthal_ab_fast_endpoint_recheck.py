#!/usr/bin/env python3
"""Fast targeted endpoint recomputation for the Q6 A/B degree-1 crossing.

This is explicitly NUMERIC: it independently rebuilds the two rationally
specified endpoint metrics, assembles the sparse generalized symmetric
Laplacian, and computes eigenpairs near the proposed separating thresholds.
It is a fast reproducibility check, not an exact inertia certificate.
"""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
import scipy.sparse as sps
import scipy.sparse.linalg as spla
import sympy as sp
import q6_freudenthal_ab_exact_audit as exact
import q6_freudenthal_ab_spectral_audit as spectral

EPS = [sp.Rational(27579,40000), sp.Rational(13791,20000)]
MU = [sp.Rational(7047,100000), sp.Rational(704601,10000000)]
S = np.diag([1.0,-1.0,0.0,0.0])

def endpoint(label, vectors, eps, mu):
    bases, dimensions, deltas = spectral.build_deltas(vectors)
    H = np.eye(4) + float(eps)*S
    grams=[]; inverses=[]
    for level in bases:
        gb=[]; ib=[]
        for B in level:
            Bn=np.asarray(B.tolist(),dtype=float)
            g=Bn.T@H@Bn
            gb.append(sps.csr_matrix(g))
            ib.append(sps.csr_matrix(np.linalg.inv(g)))
        grams.append(sps.block_diag(gb,format="csc"))
        inverses.append(sps.block_diag(ib,format="csc"))
    D0=spectral.sparse_from_sympy(deltas[0])
    D1=spectral.sparse_from_sympy(deltas[1])
    G=grams[1]
    K=(G@D0@inverses[0]@D0.T@G + D1.T@grams[2]@D1).tocsr()
    K=((K+K.T)*0.5).tocsr()
    vals, vecs=spla.eigsh(K,k=8,M=G,sigma=float(mu),which="LM",
                          tol=2e-10,maxiter=30000,return_eigenvectors=True)
    order=np.argsort(vals); vals=vals[order]; vecs=vecs[:,order]
    residuals=[]
    for i,lam in enumerate(vals):
        v=vecs[:,i]
        r=K@v-lam*(G@v)
        denom=np.linalg.norm(K@v)+abs(lam)*np.linalg.norm(G@v)+1e-300
        residuals.append(float(np.linalg.norm(r)/denom))
    return {
      "dimension":int(G.shape[0]),"epsilon":str(eps),"mu":str(mu),
      "eigenvalues_near_mu":[float(x) for x in vals],
      "residuals_relative":residuals,
      "count_computed_below_mu":int(np.sum(vals<float(mu))),
      "nearest_below_mu":float(vals[vals<float(mu)][-1]) if np.any(vals<float(mu)) else None,
      "nearest_above_mu":float(vals[vals>float(mu)][0]) if np.any(vals>float(mu)) else None,
      "min_metric_eigenvalue":float(min(np.linalg.eigvalsh((np.eye(4)+float(eps)*S)[np.ix_([0,1,2,3],[0,1,2,3])]))),
      "solver":"scipy eigsh generalized symmetric shift-invert"
    }

def main():
    out={"status":"NUMERIC","purpose":"fast independent endpoint recomputation; not an exact inertia proof",
         "degree":1,"configurations":{}}
    for label,vectors in (("A",exact.A),("B",exact.B)):
        out["configurations"][label]=[]
        for eps,mu in zip(EPS,MU):
            print(f"START {label} eps={eps}",flush=True)
            result=endpoint(label,vectors,eps,mu)
            out["configurations"][label].append(result)
            print(f"RESULT {label} eps={eps} eigenvalues={result['eigenvalues_near_mu']}",flush=True)
    # Expected spectral ordering is inferred only from the computed eigenpairs.
    aL=out["configurations"]["A"][0]["nearest_below_mu"]
    bL=out["configurations"]["B"][0]["nearest_below_mu"]
    aR=out["configurations"]["A"][1]["nearest_below_mu"]
    bR=out["configurations"]["B"][1]["nearest_below_mu"]
    out["observed_ordering"]={"left_endpoint":"A below B" if aL is not None and bL is not None and aL>bL else "see eigenvalue lists",
                              "right_endpoint":"B below A" if aR is not None and bR is not None and bR>aR else "see eigenvalue lists"}
    Path("audits/Q6_FREUDENTHAL_AB_FAST_ENDPOINT_RECHECK.json").write_text(json.dumps(out,indent=2)+"\n")
    print(json.dumps(out,indent=2))

if __name__=="__main__": main()

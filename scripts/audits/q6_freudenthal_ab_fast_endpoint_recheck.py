#!/usr/bin/env python3
"""Fast numerical endpoint recheck for the Q6 A/B degree-1 crossing."""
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
HARMONIC_NULLITY_DEGREE_1 = 6

def endpoint(vectors, eps, mu):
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
    vals, vecs=spla.eigsh(K,k=9,M=G,sigma=1e-5,which="LM",
                          tol=2e-10,maxiter=30000,return_eigenvectors=True)
    order=np.argsort(vals); vals=vals[order]; vecs=vecs[:,order]
    positive=vals[HARMONIC_NULLITY_DEGREE_1:]
    if len(positive)==0 or positive[0] <= 0:
        raise AssertionError(f"failed to isolate first positive eigenvalue: {vals}")
    residuals=[]
    for i,lam in enumerate(vals):
        v=vecs[:,i]
        r=K@v-lam*(G@v)
        denom=np.linalg.norm(K@v)+abs(lam)*np.linalg.norm(G@v)+1e-300
        residuals.append(float(np.linalg.norm(r)/denom))
    return {
      "dimension":int(G.shape[0]),"epsilon":str(eps),"mu":str(mu),
      "harmonic_nullity_from_exact_cohomology":HARMONIC_NULLITY_DEGREE_1,
      "computed_eigenvalues_near_zero":[float(x) for x in vals],
      "first_positive_eigenvalue":float(positive[0]),
      "first_positive_below_mu":bool(positive[0] < float(mu)),
      "positive_eigenvalues_computed":[float(x) for x in positive],
      "positive_mode_relative_residuals":residuals[HARMONIC_NULLITY_DEGREE_1:],
      "min_ambient_metric_eigenvalue":float(np.min(np.linalg.eigvalsh(H))),
      "solver":"scipy eigsh generalized symmetric shift-invert near zero"
    }

def main():
    out={"status":"NUMERIC","purpose":"bounded independent endpoint recheck; not an exact inertia proof",
         "degree":1,"configurations":{}}
    for label,vectors in (("A",exact.A),("B",exact.B)):
        out["configurations"][label]=[]
        for eps,mu in zip(EPS,MU):
            print(f"START {label} epsilon={eps}",flush=True)
            result=endpoint(vectors,eps,mu)
            out["configurations"][label].append(result)
            print(f"RESULT {label} epsilon={eps} first_positive={result['first_positive_eigenvalue']}",flush=True)
    aL=out["configurations"]["A"][0]["first_positive_below_mu"]
    bL=out["configurations"]["B"][0]["first_positive_below_mu"]
    aR=out["configurations"]["A"][1]["first_positive_below_mu"]
    bR=out["configurations"]["B"][1]["first_positive_below_mu"]
    out["observed_ordering"]={
      "left_endpoint_A_below_B":bool(aL and not bL),
      "right_endpoint_B_below_A":bool(bR and not aR)
    }
    out["crossing_existence_status"]="NUMERIC_ENDPOINT_ORDERING_ONLY"
    assert out["observed_ordering"]["left_endpoint_A_below_B"]
    assert out["observed_ordering"]["right_endpoint_B_below_A"]
    assert all(max(x["positive_mode_relative_residuals"]) < 1e-8 for group in out["configurations"].values() for x in group)
    Path("audits/Q6_FREUDENTHAL_AB_FAST_ENDPOINT_RECHECK.json").write_text(json.dumps(out,indent=2)+"\n")
    print(json.dumps(out,indent=2))

if __name__=="__main__": main()

#!/usr/bin/env python3
"""T386.19: exchange covariance between opposite BGN torsion backgrounds."""
import importlib.util, json
from pathlib import Path
import numpy as np
from scipy.sparse import bmat, csr_matrix
ROOT=Path(__file__).resolve().parents[2]
def load(name,path):
    spec=importlib.util.spec_from_file_location(name,path)
    mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod
base=load("t38614",ROOT/"scripts/audits/q6_bgn_global_covariant_dirac.py")
lift=load("t38618",ROOT/"scripts/audits/q6_bgn_global_dirac_exchange_kernel_corrected.py")
def maxabs(A):
    A=A.tocsr(); A.eliminate_zeros()
    return float(np.max(np.abs(A.data))) if A.nnz else 0.0
def build_dirac(W):
    I=csr_matrix(np.eye(64)); ei={e:n for n,e in enumerate(base.edges)}
    rows=[]
    for x,k in base.edges:
        row=[None]*64; row[x]=-I; row[x|(1<<k)]=W[k]; rows.append(row)
    D0=bmat(rows,format="csr")
    rows=[]
    for x,i,j in base.faces:
        row=[None]*192
        row[ei[(x,i)]]=I; row[ei[(x|(1<<i),j)]]=W[i]
        row[ei[(x|(1<<j),i)]]=-W[j]; row[ei[(x,j)]]=-I
        rows.append(row)
    D1=bmat(rows,format="csr")
    z00=csr_matrix((4096,4096)); z01=csr_matrix((4096,12288))
    z02=csr_matrix((4096,15360)); z11=csr_matrix((12288,12288))
    z12=csr_matrix((12288,15360)); z22=csr_matrix((15360,15360))
    return bmat([[z00,D0.T,z02],[D0,z11,D1.T],[z02.T,D1,z22]],format="csr")
def get_W(tau):
    original=base.edge_coframe
    def changed(x,k):
        b=original(x,k)
        if tau==1: return b
        return [2*int(a==k)-b[a] for a in range(6)]
    base.edge_coframe=changed
    try: W,_=base.fibre_data()
    finally: base.edge_coframe=original
    return [base.sp_to_csr(w) for w in W]
def audit():
    Wp=get_W(1); Wm=get_W(-1); S=lift.exterior_swap_basis_order()
    transport_errors=[maxabs(S@Wp[k]@S.T-Wm[lift.PERM[k]]) for k in range(6)]
    Dp=build_dirac(Wp); Dm=build_dirac(Wm); J=lift.global_exchange(S)
    e_cov=maxabs(J@Dp@J.T-Dm); e_reverse=maxabs(J@Dm@J.T-Dp)
    return {"stage":"T386.19","global_dimension":31744,
      "local_transport_covariance_max_errors":transport_errors,
      "local_transport_covariance":bool(max(transport_errors,default=0)<=1e-10),
      "global_plus_to_minus_dirac_max_error":e_cov,
      "global_minus_to_plus_dirac_max_error":e_reverse,
      "global_background_exchange_equivariance":bool(max(e_cov,e_reverse)<=1e-10),
      "fixed_background_symmetry_claimed":False,
      "interpretation":"Tests exchange covariance between opposite torsion backgrounds; not invariance at fixed tau.",
      "status":"TWO_BACKGROUND_EXCHANGE_COVARIANCE_AUDIT"}
if __name__=="__main__": print(json.dumps(audit(),indent=2,sort_keys=True))

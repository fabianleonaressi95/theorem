#!/usr/bin/env python3
"""T386.20: quadratic Dirac covariance and curvature-defect block audit."""
import importlib.util, json
from pathlib import Path
import numpy as np
from scipy.sparse import bmat, csr_matrix

ROOT=Path(__file__).resolve().parents[2]
def load(name, path):
    spec=importlib.util.spec_from_file_location(name,path)
    mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod
cov=load("t38619",ROOT/"scripts/audits/q6_bgn_global_dirac_exchange_covariance.py")
lift=cov.lift
N0,N1,N2=4096,12288,15360
CUT0,CUT1=N0,N0+N1
def maxabs(A):
    A=A.tocsr(); A.eliminate_zeros()
    return float(np.max(np.abs(A.data))) if A.nnz else 0.0
def quadratic_blocks(D):
    D0=D[N0:CUT1,:N0].tocsr()
    D1=D[CUT1:,N0:CUT1].tocsr()
    A00=(D0.T@D0).tocsr()
    A11=(D0@D0.T + D1.T@D1).tocsr()
    A22=(D1@D1.T).tocsr()
    C=(D1@D0).tocsr()
    Z01=csr_matrix((N0,N1)); Z12=csr_matrix((N1,N2))
    Z02=csr_matrix((N0,N2))
    D2=bmat([[A00,Z01,C.T],[Z01.T,A11,Z12],[C,Z12.T,A22]],format="csr")
    return D2,(A00,A11,A22,C)
def audit():
    Wp=cov.get_W(1); Wm=cov.get_W(-1)
    Dp=cov.build_dirac(Wp); Dm=cov.build_dirac(Wm)
    Qp,Bp=quadratic_blocks(Dp); Qm,Bm=quadratic_blocks(Dm)
    S=lift.exterior_swap_basis_order()
    J=lift.global_exchange(S)
    e_square=maxabs(J@Qp@J.T-Qm)
    e_reverse=maxabs(J@Qm@J.T-Qp)
    sizes=(0,N0,CUT1,N0+N1+N2)
    J0=J[sizes[0]:sizes[1],sizes[0]:sizes[1]]
    J1=J[sizes[1]:sizes[2],sizes[1]:sizes[2]]
    J2=J[sizes[2]:sizes[3],sizes[2]:sizes[3]]
    e00=maxabs(J0@Bp[0]@J0.T-Bm[0])
    e11=maxabs(J1@Bp[1]@J1.T-Bm[1])
    e22=maxabs(J2@Bp[2]@J2.T-Bm[2])
    eC=maxabs(J2@Bp[3]@J0.T-Bm[3])
    eCT=maxabs(J0@Bp[3].T@J2.T-Bm[3].T)
    return {
      "stage":"T386.20","global_dimension":N0+N1+N2,
      "quadratic_exchange_plus_to_minus_max_error":e_square,
      "quadratic_exchange_minus_to_plus_max_error":e_reverse,
      "quadratic_covariance":bool(max(e_square,e_reverse)<=1e-10),
      "diagonal_laplacian_block_exchange_errors":{"degree0":e00,"degree1":e11,"degree2":e22},
      "curvature_defect_block_exchange_errors":{"C20":eC,"C02":eCT},
      "plus_background_curvature_defect":{"nnz":int(Bp[3].nnz),"max_abs_entry":maxabs(Bp[3])},
      "minus_background_curvature_defect":{"nnz":int(Bm[3].nnz),"max_abs_entry":maxabs(Bm[3])},
      "quadratic_block_decomposition":"D^2 has diagonal blocks d0* d0, d0 d0* + d1* d1, d1 d1* and off-diagonal blocks (d1 d0)*, d1 d0.",
      "interpretation":"The off-diagonal C=d1^nabla d0^nabla blocks are retained as curvature/composition defect; they are not set to zero and do not define cohomology.",
      "status":"EXACT_SPARSE_MATRIX_COVARIANCE_AUDIT"
    }
if __name__=="__main__":
    result=audit()
    print(json.dumps(result,indent=2,sort_keys=True))
    assert result["quadratic_covariance"]
    assert max(result["diagonal_laplacian_block_exchange_errors"].values())<=1e-10
    assert max(result["curvature_defect_block_exchange_errors"].values())<=1e-10

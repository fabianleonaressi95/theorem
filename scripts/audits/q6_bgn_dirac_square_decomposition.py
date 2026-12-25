#!/usr/bin/env python3
"""T386.23: explicit square decomposition for the global BGN Dirac operator.

The audit separates the diagonal covariant Laplacian blocks from the
off-diagonal incidence-composition defect C=d1^nabla d0^nabla, and adds
the square of the graded local torsion operator. It does not identify C
with the infinitesimal Lie-algebra curvature lift.
"""
import importlib.util, json
from pathlib import Path
import sympy as sp
import numpy as np
from scipy.sparse import bmat, csr_matrix, block_diag, eye, kron

ROOT=Path(__file__).resolve().parents[2]
def load(name,path):
    spec=importlib.util.spec_from_file_location(name,path)
    mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod
base=load("t38614",ROOT/"scripts/audits/q6_bgn_global_covariant_dirac.py")
N0,N1,N2=4096,12288,15360
CUT0,CUT1=N0,N0+N1
DIM=N0+N1+N2

def maxabs(A):
    A=A.tocsr(); A.eliminate_zeros()
    return float(np.max(np.abs(A.data))) if A.nnz else 0.0

def blocks(D):
    d0=D[CUT0:CUT1,:N0].tocsr()
    d1=D[CUT1:,CUT0:CUT1].tocsr()
    A00=(d0.T@d0).tocsr()
    A11=(d0@d0.T+d1.T@d1).tocsr()
    A22=(d1@d1.T).tocsr()
    C=(d1@d0).tocsr()
    Z01=csr_matrix((N0,N1)); Z12=csr_matrix((N1,N2))
    Z02=csr_matrix((N0,N2))
    Delta=bmat([[A00,Z01,Z02],[Z01.T,A11,Z12],[Z02.T,Z12.T,A22]],format="csr")
    R=bmat([[csr_matrix((N0,N0)),Z01,C.T],
            [Z01.T,csr_matrix((N1,N1)),Z12],
            [C,Z12.T,csr_matrix((N2,N2))]],format="csr")
    return Delta,R,C

def audit():
    D,G=base.audit(return_operators=True)
    Delta,R,C=blocks(D)
    D2=(D@D).tocsr()
    # Exact local algebra: K^2 has eigenvalues 0,1,2 with multiplicities 36,24,4.
    _,Ks=base.fibre_data()
    K2=Ks*Ks
    I=sp.eye(64)
    poly=K2*(K2-I)*(K2-2*I)
    eig=K2.eigenvals()
    multiplicities={str(k):int(v) for k,v in eig.items()}
    assert poly==sp.zeros(64)
    assert multiplicities=={"0":36,"1":24,"2":4}
    assert int(K2.rank())==28 and int(sp.trace(K2))==32
    # Global graded torsion square loses the degree sign.
    K2s=csr_matrix(np.array(K2.tolist(),dtype=float))
    G2=(G@G).tocsr()
    expectedG2=block_diag([
        kron(eye(64,format="csr"),K2s),
        kron(eye(192,format="csr"),K2s),
        kron(eye(240,format="csr"),K2s),
    ],format="csr")
    torsion_square_error=maxabs(G2-expectedG2)
    cross=(D@G+G@D).tocsr()
    # Verify (D+mu G)^2 = Delta + R + mu^2 G^2 for two nonzero mu.
    checks={}
    for mu in (0.5,1.0):
        Dmu=(D+mu*G).tocsr()
        lhs=(Dmu@Dmu).tocsr()
        rhs=(Delta+R+(mu*mu)*G2).tocsr()
        checks[str(mu)]=maxabs(lhs-rhs)
    result={
      "stage":"T386.23",
      "global_dimension":DIM,
      "diagonal_covariant_laplacian_blocks":[
        "d0^* d0",
        "d0 d0^* + d1^* d1",
        "d1 d1^*"
      ],
      "incidence_curvature_block":"R_inc=[[0,0,C^*],[0,0,0],[C,0,0]], C=d1^nabla d0^nabla",
      "C_nonzero_entries":int(C.nnz),
      "C_max_abs_entry":maxabs(C),
      "K_T_squared_local_eigenvalue_multiplicities":multiplicities,
      "K_T_squared_local_rank":int(K2.rank()),
      "K_T_squared_local_trace":int(sp.trace(K2)),
      "K_T_squared_minimal_polynomial":"x(x-1)(x-2)",
      "graded_torsion_square_error":torsion_square_error,
      "graded_torsion_anticommutator_max_error":maxabs(cross),
      "full_square_decomposition_errors_by_mu":checks,
      "incidence_defect_retained":bool(C.nnz>0),
      "interpretation":"Exact algebraic block split of the assembled sparse matrix. R_inc is the cellular composition defect, not the infinitesimal Cartan curvature endomorphism; T386.22 treats the latter separately.",
      "status":"SPARSE_MATRIX_IDENTITY_WITH_EXACT_LOCAL_FIBRE_CERTIFICATE"
    }
    assert C.nnz>0
    assert torsion_square_error==0 and maxabs(cross)==0
    assert max(checks.values())<=1e-10
    return result

if __name__=="__main__":
    print(json.dumps(audit(),indent=2,sort_keys=True))

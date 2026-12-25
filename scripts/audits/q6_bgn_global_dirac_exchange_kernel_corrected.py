#!/usr/bin/env python3
"""T386.18: corrected global exchange lift with a single exterior basis order."""
import importlib.util, json
from itertools import combinations
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix, block_diag, csr_matrix, kron
from scipy.sparse.linalg import eigsh, ArpackNoConvergence

ROOT=Path(__file__).resolve().parents[2]
SOURCE=ROOT/"scripts/audits/q6_bgn_global_covariant_dirac.py"
spec=importlib.util.spec_from_file_location("t38614",SOURCE)
t38614=importlib.util.module_from_spec(spec); spec.loader.exec_module(t38614)
PERM=(3,4,5,0,1,2)
BASIS=[c for r in range(7) for c in combinations(range(6),r)]
BASIS_INDEX={s:i for i,s in enumerate(BASIS)}

def swap_vertex(x):
    y=0
    for i,j in enumerate(PERM):
        if (x>>i)&1: y|=1<<j
    return y

def inversion_sign(seq):
    inv=sum(seq[a]>seq[b] for a in range(len(seq)) for b in range(a+1,len(seq)))
    return -1.0 if inv%2 else 1.0

def exterior_swap_basis_order():
    rows=[]; cols=[]; data=[]
    for col,source in enumerate(BASIS):
        mapped=[PERM[i] for i in source]
        target=tuple(sorted(mapped))
        rows.append(BASIS_INDEX[target]); cols.append(col)
        data.append(inversion_sign(mapped))
    return coo_matrix((data,(rows,cols)),shape=(64,64)).tocsr()

def global_exchange(S):
    vertices=list(range(64))
    edges=[(x,k) for x in vertices for k in range(6) if not ((x>>k)&1)]
    faces=[(x,i,j) for x in vertices for i,j in combinations(range(6),2)
           if not (((x>>i)&1) or ((x>>j)&1))]
    ei={e:n for n,e in enumerate(edges)}; fi={f:n for n,f in enumerate(faces)}
    blocks=[]
    for kind,cells in enumerate((vertices,edges,faces)):
        rows=[]; cols=[]; data=[]
        for n,cell in enumerate(cells):
            sign=1.0
            if kind==0: target=swap_vertex(cell)
            elif kind==1:
                x,k=cell; target=ei[(swap_vertex(x),PERM[k])]
            else:
                x,i,j=cell; pi,pj=PERM[i],PERM[j]
                if pi>pj: pi,pj,sign=pj,pi,-1.0
                target=fi[(swap_vertex(x),pi,pj)]
            rows.append(target); cols.append(n); data.append(sign)
        C=coo_matrix((data,(rows,cols)),shape=(len(cells),len(cells))).tocsr()
        blocks.append(kron(C,S,format="csr"))
    return block_diag(blocks,format="csr")

def maxabs(A):
    A=A.tocsr(); A.eliminate_zeros()
    return float(np.max(np.abs(A.data))) if A.nnz else 0.0

def ritz(A,label,seed):
    k,ncv=8,120
    rng=np.random.default_rng(seed); v0=rng.standard_normal(A.shape[0]); v0/=np.linalg.norm(v0)
    try:
        vals,vecs=eigsh(A,k=k,which="SM",tol=1e-9,maxiter=20000,ncv=ncv,v0=v0)
        complete=True
    except ArpackNoConvergence as exc:
        vals,vecs=exc.eigenvalues,exc.eigenvectors; complete=False
        if vals is None or vecs is None: vals,vecs=np.array([]),np.empty((A.shape[0],0))
    if len(vals):
        order=np.argsort(np.abs(vals)); vals,vecs=vals[order],vecs[:,order]
    residuals=[float(np.linalg.norm(A@vecs[:,j]-vals[j]*vecs[:,j])) for j in range(len(vals))]
    return {"operator":label,"converged":bool(complete and len(vals)==k),
            "returned":int(len(vals)),"ritz_values":[float(v) for v in vals],
            "max_residual":max(residuals,default=0.0),
            "residuals_acceptable":max(residuals,default=0.0)<=1e-6}

def audit():
    D,G=t38614.audit(return_operators=True)
    S=exterior_swap_basis_order()
    _,Ksym=t38614.fibre_data()
    K=csr_matrix(np.array(Ksym.tolist(),dtype=float))
    e_local=maxabs(S@K@S.T+K)
    assert e_local<=1e-12
    J=global_exchange(S); I=csr_matrix(np.eye(J.shape[0]))
    eJ=maxabs(J@J-I); eO=maxabs(J.T@J-I)
    eG=maxabs(J@G@J.T+G); eD=maxabs(J@D@J.T-D)
    return {
      "stage":"T386.18","global_dimension":31744,
      "basis_order":"degree-grouped combinations order, shared by K, W and exchange lift",
      "local_fibre_exchange_odd_error":e_local,
      "J_squared_identity_max_error":eJ,"J_orthogonality_max_error":eO,
      "J_G_Jt_plus_G_max_error":eG,"J_D_Jt_minus_D_max_error":eD,
      "fixed_background_exchange_symmetry":bool(eD<=1e-10),
      "interpretation":"T386.17 mixed bitmask indexing with degree-grouped subset indexing. This audit aligns all fibre matrices before testing the global exchange. Nonzero D commutator, if any, is a separate connection/cell covariance issue.",
      "ritz_diagnostics":[ritz(D,"D_mu, mu=0",386180),ritz(D+G,"D_mu, mu=1",386181)],
      "exact_kernel_dimension":"OPEN","exact_kernel_parity":"OPEN",
      "full_spectrum":"OPEN","status":"CORRECTED_BASIS_ORDER_GLOBAL_EXCHANGE_AUDIT"
    }

if __name__=="__main__": print(json.dumps(audit(),indent=2,sort_keys=True))

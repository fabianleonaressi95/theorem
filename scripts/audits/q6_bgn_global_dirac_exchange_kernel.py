#!/usr/bin/env python3
"""T386.17: global exchange-lift and low-energy kernel diagnostics."""
import importlib.util, json
from itertools import combinations
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix, block_diag, csr_matrix
from scipy.sparse.linalg import eigsh, ArpackNoConvergence

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "scripts/audits/q6_bgn_global_covariant_dirac.py"
spec = importlib.util.spec_from_file_location("t38614", SOURCE)
t38614 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(t38614)
PERM = (3, 4, 5, 0, 1, 2)

def swap_vertex(x):
    y = 0
    for i, j in enumerate(PERM):
        if (x >> i) & 1: y |= 1 << j
    return y

def exterior_swap():
    rows, cols, data = [], [], []
    for mask in range(64):
        mapped = [PERM[i] for i in range(6) if (mask >> i) & 1]
        target = sum(1 << i for i in mapped)
        inv = sum(mapped[a] > mapped[b] for a in range(len(mapped))
                  for b in range(a + 1, len(mapped)))
        rows.append(target); cols.append(mask); data.append(-1.0 if inv % 2 else 1.0)
    return coo_matrix((data, (rows, cols)), shape=(64, 64)).tocsr()

def global_exchange():
    vertices = list(range(64))
    edges = [(x,k) for x in vertices for k in range(6) if not ((x >> k)&1)]
    faces = [(x,i,j) for x in vertices for i,j in combinations(range(6),2)
             if not (((x >> i)&1) or ((x >> j)&1))]
    ei = {e:n for n,e in enumerate(edges)}
    fi = {f:n for n,f in enumerate(faces)}
    S = exterior_swap()
    blocks = []
    for kind, cells in enumerate((vertices, edges, faces)):
        rows, cols, data = [], [], []
        for n, cell in enumerate(cells):
            sign = 1.0
            if kind == 0:
                target = swap_vertex(cell)
            elif kind == 1:
                x,k = cell
                target = ei[(swap_vertex(x), PERM[k])]
            else:
                x,i,j = cell
                pi,pj = PERM[i],PERM[j]
                if pi > pj: pi,pj,sign = pj,pi,-1.0
                target = fi[(swap_vertex(x),pi,pj)]
            rows.append(target); cols.append(n); data.append(sign)
        C = coo_matrix((data,(rows,cols)),shape=(len(cells),len(cells))).tocsr()
        blocks.append(csr_matrix(np.kron(C.toarray(),S.toarray())))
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
    J=global_exchange(); I=csr_matrix(np.eye(J.shape[0]))
    assert J.shape==(31744,31744)
    eJ=maxabs(J@J-I); eO=maxabs(J.T@J-I); eG=maxabs(J@G@J.T+G)
    eD=maxabs(J@D@J.T-D)
    return {
      "stage":"T386.17","global_dimension":31744,
      "exchange_lift":"coordinate block swap, induced cell permutation, signed exterior fibre lift",
      "J_squared_identity_max_error":eJ,"J_orthogonality_max_error":eO,
      "J_G_Jt_plus_G_max_error":eG,"J_D_Jt_minus_D_max_error":eD,
      "fixed_background_exchange_symmetry":bool(eD<=1e-10),
      "interpretation":"If the Dirac commutator is nonzero, J-even/J-odd are not invariant sectors of the fixed +tau operator; exchange relates opposite torsion backgrounds.",
      "ritz_diagnostics":[ritz(D,"D_mu, mu=0",386170),ritz(D+G,"D_mu, mu=1",386171)],
      "exact_kernel_dimension":"OPEN","exact_kernel_parity":"OPEN",
      "full_spectrum":"OPEN","status":"GLOBAL_EXCHANGE_AND_NUMERIC_KERNEL_DIAGNOSTICS"
    }

if __name__=="__main__": print(json.dumps(audit(),indent=2,sort_keys=True))

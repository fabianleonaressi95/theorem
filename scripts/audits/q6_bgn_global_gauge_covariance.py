#!/usr/bin/env python3
"""T386.28: vertex-dependent signed-orthogonal gauge covariance."""
import importlib.util
from itertools import combinations
from pathlib import Path
import numpy as np
from scipy.sparse import block_diag, csr_matrix, diags, eye

ROOT=Path(__file__).resolve().parents[2]
spec=importlib.util.spec_from_file_location("t38614", ROOT/"scripts/audits/q6_bgn_global_covariant_dirac.py")
base=importlib.util.module_from_spec(spec); spec.loader.exec_module(base)

def gauge_at_vertex(x):
    return diags([-1.0 if ((x ^ (a*37)).bit_count() & 1) else 1.0
                  for a in range(64)],format="csr")

def audit():
    D,_=base.audit(return_operators=True)
    D0=D[4096:16384,:4096].tocsr()
    D1=D[16384:,4096:16384].tocsr()
    W_exact,_=base.fibre_data()
    W=[csr_matrix(np.asarray(m.tolist(),dtype=float)) for m in W_exact]
    Winv=[csr_matrix(np.asarray(m.inv().tolist(),dtype=float)) for m in W_exact]
    G={x:gauge_at_vertex(x) for x in range(64)}
    Gv=block_diag([G[x] for x in range(64)],format="csr")
    Ge=block_diag([G[x] for x,k in base.edges],format="csr")
    Gf=block_diag([G[x] for x,i,j in base.faces],format="csr")
    assert (Gv@Gv-eye(4096,format="csr")).nnz==0
    assert (Ge@Ge-eye(12288,format="csr")).nnz==0
    assert (Gf@Gf-eye(15360,format="csr")).nnz==0
    D0g=(Ge@D0@Gv).tocsr()
    D1g=(Gf@D1@Ge).tocsr()
    Cg=(D1g@D0g).tocsr()
    Cbase=(D1@D0).tocsr()
    faces=[(x,i,j) for x in range(64) for i,j in combinations(range(6),2)
           if not ((x>>i)&1 or (x>>j)&1)]
    assert len(faces)==240
    checked=nonflat=flat=0
    max_factor_error=max_outside=max_covariance_error=0.0
    I=eye(64,format="csr")
    for q,(x,i,j) in enumerate(faces):
        xi=x|(1<<i); xj=x|(1<<j); target=xi|(1<<j)
        Wix=(G[x]@W[i]@G[xi]).tocsr()
        Wj_xi=(G[xi]@W[j]@G[target]).tocsr()
        Wjx=(G[x]@W[j]@G[xj]).tocsr()
        Wi_xj=(G[xj]@W[i]@G[target]).tocsr()
        A=(Wix@Wj_xi).tocsr()
        B=(Wjx@Wi_xj).tocsr()
        Binv=(G[target]@Winv[i]@Winv[j]@G[x]).tocsr()
        H=(A@Binv).tocsr()
        factor=((H-I)@B).tocsr()
        Cface=Cg[q*64:(q+1)*64,target*64:(target+1)*64].tocsr()
        residual=Cface-factor; residual.eliminate_zeros()
        err=float(np.max(np.abs(residual.data))) if residual.nnz else 0.0
        max_factor_error=max(max_factor_error,err); assert err<1e-11
        face=Cg[q*64:(q+1)*64,:].tocsr()
        outside=face.copy(); outside[:,target*64:(target+1)*64]=0; outside.eliminate_zeros()
        out_err=float(np.max(np.abs(outside.data))) if outside.nnz else 0.0
        max_outside=max(max_outside,out_err); assert out_err<1e-11
        base_block=Cbase[q*64:(q+1)*64,target*64:(target+1)*64]
        cov=(G[x]@base_block@G[target]).tocsr()
        cov_res=Cface-cov; cov_res.eliminate_zeros()
        cov_err=float(np.max(np.abs(cov_res.data))) if cov_res.nnz else 0.0
        max_covariance_error=max(max_covariance_error,cov_err); assert cov_err<1e-11
        factor.eliminate_zeros()
        factor_norm=float(np.max(np.abs(factor.data))) if factor.nnz else 0.0
        if i//3==j//3:
            assert factor_norm>1e-11; nonflat+=1
        else:
            # Exact flatness can leave roundoff-sized entries after floating
            # products; classify by norm, not sparse storage nnz.
            assert factor_norm<1e-11; flat+=1
        checked+=1
    assert (checked,nonflat,flat)==(240,96,144)
    return {"stage":"T386.28","global_dimension":31744,
      "gauge":"vertex-dependent diagonal signed-orthogonal gauges on 64D fibres",
      "gauge_is_nonconstant":True,"global_face_blocks_checked":checked,
      "same_block_nonflat_faces":nonflat,"mixed_block_flat_faces":flat,
      "global_gauge_covariance":True,"facewise_finite_holonomy_factorization":True,
      "support_only_at_opposite_vertex":True,
      "max_abs_factor_residual":max_factor_error,
      "max_abs_outside_support":max_outside,
      "max_abs_gauge_covariance_residual":max_covariance_error,
      "classification":"NUMERIC_GLOBAL_SPARSE_GAUGE_COVARIANCE with exact local rational transport input",
      "status":"GLOBAL_LOCAL_GAUGE_COVARIANCE_VERIFIED"}

if __name__=="__main__":
    import json
    print(json.dumps(audit(),indent=2,sort_keys=True))

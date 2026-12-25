#!/usr/bin/env python3
"""T386.27: global sparse face blocks factor through finite exterior holonomy.

For every square face, compare the corresponding block of the assembled
global cellular composition d1^nabla d0^nabla with the exact local factor
(H_ij-I) W_j W_i, where H_ij=W_i W_j W_i^{-1} W_j^{-1}.
Local matrices are exact SymPy rationals; the global sparse assembly is
floating-point and is compared with an explicit tolerance.
"""
import importlib.util
from itertools import combinations
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix

ROOT=Path(__file__).resolve().parents[2]
spec=importlib.util.spec_from_file_location(
    "t38614", ROOT/"scripts/audits/q6_bgn_global_covariant_dirac.py")
base=importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)

def audit():
    D,_=base.audit(return_operators=True)
    D0=D[4096:16384,:4096].tocsr()
    D1=D[16384:,4096:16384].tocsr()
    Cglobal=(D1@D0).tocsr()

    W_exact,_=base.fibre_data()
    I_exact=__import__("sympy").eye(64)
    W_float=[csr_matrix(np.asarray(m.tolist(),dtype=float)) for m in W_exact]

    # One exact fibre factorization per coordinate pair.
    factors={}
    active_pairs=flat_pairs=0
    for i,j in combinations(range(6),2):
        Wi,Wj=W_exact[i],W_exact[j]
        H=Wi*Wj*Wi.inv()*Wj.inv()
        C=Wi*Wj-Wj*Wi
        F=(H-I_exact)*Wj*Wi
        assert C==F
        assert (Wj*Wi*Wj.inv()*Wi.inv())==H.inv()
        factors[(i,j)]=csr_matrix(np.asarray(F.tolist(),dtype=float))
        if C==__import__("sympy").zeros(64):
            assert H==I_exact
            flat_pairs+=1
        else:
            assert H!=I_exact
            active_pairs+=1
    assert (active_pairs,flat_pairs)==(6,9)

    faces=[(x,i,j) for x in range(64)
           for i,j in combinations(range(6),2)
           if not ((x>>i)&1 or (x>>j)&1)]
    assert len(faces)==240
    checked=nonflat=flat=0
    max_error=0.0
    max_outside=0.0
    for q,(x,i,j) in enumerate(faces):
        face=Cglobal[q*64:(q+1)*64,:].tocsr()
        target=x|(1<<i)|(1<<j)
        expected=factors[(i,j)]
        block=face[:,target*64:(target+1)*64].tocsr()
        residual=block-expected
        residual.eliminate_zeros()
        err=float(np.max(np.abs(residual.data))) if residual.nnz else 0.0
        max_error=max(max_error,err)
        assert err<1e-12
        outside=face.copy()
        outside[:,target*64:(target+1)*64]=0
        outside.eliminate_zeros()
        out_err=float(np.max(np.abs(outside.data))) if outside.nnz else 0.0
        max_outside=max(max_outside,out_err)
        assert out_err<1e-12
        if i//3==j//3:
            assert expected.nnz>0
            nonflat+=1
        else:
            assert expected.nnz==0
            flat+=1
        checked+=1
    assert (checked,nonflat,flat)==(240,96,144)
    return {
      "stage":"T386.27",
      "global_dimension":31744,
      "coordinate_pair_factorizations_exact":15,
      "global_face_blocks_checked":checked,
      "same_block_nonflat_faces":nonflat,
      "mixed_block_flat_faces":flat,
      "global_block_equals_finite_holonomy_factor":True,
      "support_only_at_opposite_vertex":True,
      "max_abs_factorization_residual":max_error,
      "max_abs_outside_support":max_outside,
      "local_factorization":"C_ij=(H_ij^Lambda-I) W_j W_i",
      "classification":"EXACT_RATIONAL_LOCAL_FACTOR + NUMERIC_GLOBAL_SPARSE_MATCH",
      "status":"GLOBAL_FACEWISE_FINITE_HOLONOMY_FACTOR_MATCH"
    }

if __name__=="__main__":
    import json
    print(json.dumps(audit(),indent=2,sort_keys=True))

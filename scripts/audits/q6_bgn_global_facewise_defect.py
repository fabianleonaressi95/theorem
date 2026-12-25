#!/usr/bin/env python3
"""T386.26: compare all global D1*D0 face blocks with local holonomy defects.

The global sparse assembly is imported from T386.14. For each of the 240
oriented squares, verify that its 64x64 composition block is supported only
at the opposite vertex x+e_i+e_j and equals W_i W_j-W_j W_i exactly up to
the sparse assembly's float conversion tolerance.
"""
import importlib.util
from itertools import combinations
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix

ROOT=Path(__file__).resolve().parents[2]
spec=importlib.util.spec_from_file_location(
    "t38614", ROOT/"scripts/audits/q6_bgn_global_covariant_dirac.py")
base=importlib.util.module_from_spec(spec); spec.loader.exec_module(base)

def audit():
    D,_=base.audit(return_operators=True)
    D0=D[4096:16384,:4096].tocsr()
    D1=D[16384:,4096:16384].tocsr()
    Cglobal=(D1@D0).tocsr()
    W,_=base.fibre_data()
    W=[csr_matrix(np.asarray(m.tolist(),dtype=float)) for m in W]
    faces=[(x,i,j) for x in range(64) for i,j in combinations(range(6),2)
           if not ((x>>i)&1 or (x>>j)&1)]
    assert len(faces)==240
    checked=nonflat=flat=0
    max_error=0.0
    for q,(x,i,j) in enumerate(faces):
        face=Cglobal[q*64:(q+1)*64,:].tocsr()
        target=x|(1<<i)|(1<<j)
        expected=(W[i]@W[j]-W[j]@W[i]).tocsr()
        target_block=face[:,target*64:(target+1)*64]
        residual=target_block-expected
        residual.eliminate_zeros()
        err=float(np.max(np.abs(residual.data))) if residual.nnz else 0.0
        max_error=max(max_error,err)
        assert err<1e-12
        # No other vertex fibre may occur in this face's composition row.
        outside=face.copy()
        outside[:,target*64:(target+1)*64]=0
        outside.eliminate_zeros()
        assert outside.nnz==0
        if i//3==j//3:
            assert expected.nnz>0
            nonflat+=1
        else:
            assert expected.nnz==0
            flat+=1
        checked+=1
    assert (checked,nonflat,flat)==(240,96,144)
    return {
      "stage":"T386.26",
      "global_face_blocks_checked":checked,
      "same_block_nonflat":nonflat,
      "mixed_block_flat":flat,
      "support_only_at_opposite_vertex":True,
      "local_commutator_matches_global_block":True,
      "max_abs_residual":max_error,
      "status":"SPARSE_GLOBAL_FACEWISE_MATCH"
    }

if __name__=="__main__":
    print(audit())

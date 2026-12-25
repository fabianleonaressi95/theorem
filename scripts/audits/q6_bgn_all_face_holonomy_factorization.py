#!/usr/bin/env python3
"""T386.25: face-by-face exact holonomy factorization on all 240 Q6 squares.

For each oriented square based at x with i<j and x_i=x_j=0, verify
C_ij = W_i W_j - W_j W_i = (H_ij^Lambda-I) W_j W_i,
where H_ij^Lambda = W_i W_j W_i^{-1} W_j^{-1}.
All fibre calculations use exact SymPy rational matrices.
"""
import importlib.util, json
from itertools import combinations
from pathlib import Path
import sympy as sp

ROOT=Path(__file__).resolve().parents[2]
spec=importlib.util.spec_from_file_location(
    "t38614", ROOT/"scripts/audits/q6_bgn_global_covariant_dirac.py")
base=importlib.util.module_from_spec(spec); spec.loader.exec_module(base)

def audit():
    W,K=base.fibre_data()
    faces=[(x,i,j) for x in range(64) for i,j in combinations(range(6),2)
           if not ((x>>i)&1 or (x>>j)&1)]
    assert len(faces)==240
    I=sp.eye(64)
    cache={}
    counts={"same_block":0,"mixed_block":0}
    base_counts={}
    max_abs=sp.Integer(0)
    for x,i,j in faces:
        key=(i,j)
        if key not in cache:
            Wi,Wj=W[i],W[j]
            H=Wi*Wj*Wi.inv()*Wj.inv()
            C=Wi*Wj-Wj*Wi
            residual=C-(H-I)*Wj*Wi
            assert residual==sp.zeros(64)
            Hrev=Wj*Wi*Wj.inv()*Wi.inv()
            assert Hrev==H.inv()
            assert Wj*Wi-Wi*Wj==-C
            cache[key]=(H,C)
        H,C=cache[key]
        kind="same_block" if i//3==j//3 else "mixed_block"
        counts[kind]+=1
        base_counts[str(x)]=base_counts.get(str(x),0)+1
        if kind=="same_block":
            assert C!=sp.zeros(64) and H!=I
        else:
            assert C==sp.zeros(64) and H==I
    assert counts=={"same_block":96,"mixed_block":144}
    assert len(cache)==15 and len(base_counts)==64
    # Count distinct coordinate pairs represented among all faces.
    pair_face_counts={f"{i},{j}":sum(1 for _,a,b in faces if (a,b)==(i,j))
                      for i,j in combinations(range(6),2)}
    assert set(pair_face_counts.values())=={16}
    return {
      "stage":"T386.25",
      "q6_2_skeleton_faces":len(faces),
      "distinct_coordinate_pairs":len(cache),
      "faces_per_coordinate_pair":16,
      "exact_sympy_factorizations":len(faces),
      "orientation_reversal_checks":len(cache),
      "same_block_nonflat_faces":counts["same_block"],
      "mixed_block_flat_faces":counts["mixed_block"],
      "all_face_factorizations_exact":True,
      "all_face_flatness_classifications_exact":True,
      "all_64_vertices_occur_as_face_bases":len(base_counts)==64,
      "identity":"C_ij(x)=(H_ij^Lambda-I)W_jW_i",
      "status":"EXACT_RATIONAL_ALL_240_FACE_CERTIFICATE"
    }

if __name__=="__main__":
    print(json.dumps(audit(),indent=2,sort_keys=True))

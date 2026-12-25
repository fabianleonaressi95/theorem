#!/usr/bin/env python3
"""T386.25: exact finite-holonomy factorization over all 240 Q6 squares.

Faces are (x;i,j), i<j, x_i=x_j=0. Since the fibre transports W_i
are position-independent in this model, the exact 64x64 rational identity
is checked once for each of the 15 coordinate pairs and then its face
incidence/classification is enumerated over all 240 based squares.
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
    W, _ = base.fibre_data()
    faces=[(x,i,j) for x in range(64) for i,j in combinations(range(6),2)
           if not ((x>>i)&1 or (x>>j)&1)]
    assert len(faces)==240
    I=sp.eye(64)
    cache={}
    counts={"same_block":0,"mixed_block":0}
    base_counts={}
    for x,i,j in faces:
        key=(i,j)
        if key not in cache:
            Wi,Wj=W[i],W[j]
            H=Wi*Wj*Wi.inv()*Wj.inv()
            C=Wi*Wj-Wj*Wi
            assert C-(H-I)*Wj*Wi == sp.zeros(64)
            Hrev=Wj*Wi*Wj.inv()*Wi.inv()
            assert Hrev==H.inv()
            assert Wj*Wi-Wi*Wj == -C
            cache[key]=(H,C)
        H,C=cache[key]
        kind="same_block" if i//3==j//3 else "mixed_block"
        counts[kind]+=1
        base_counts[x]=base_counts.get(x,0)+1
        if kind=="same_block":
            assert C!=sp.zeros(64) and H!=I
        else:
            assert C==sp.zeros(64) and H==I

    assert counts=={"same_block":96,"mixed_block":144}
    assert len(cache)==15
    # A vertex is a face base iff it has at least two zero coordinates.
    assert len(base_counts)==sum(sp.binomial(6,k) for k in range(2,7))==57
    pair_face_counts={f"{i},{j}":sum(1 for _,a,b in faces if (a,b)==(i,j))
                      for i,j in combinations(range(6),2)}
    assert set(pair_face_counts.values())=={16}
    return {
      "stage":"T386.25",
      "q6_2_skeleton_faces":len(faces),
      "distinct_coordinate_pairs":len(cache),
      "faces_per_coordinate_pair":16,
      "unique_exact_rational_pair_factorizations":len(cache),
      "face_incidence_classifications":len(faces),
      "orientation_reversal_checks":len(cache),
      "same_block_nonflat_faces":counts["same_block"],
      "mixed_block_flat_faces":counts["mixed_block"],
      "all_face_factorizations_exact":True,
      "all_face_flatness_classifications_exact":True,
      "admissible_face_base_vertices":len(base_counts),
      "identity":"C_ij=(H_ij^Lambda-I)W_jW_i",
      "status":"EXACT_RATIONAL_15_PAIR_AND_240_FACE_CERTIFICATE"
    }

if __name__=="__main__":
    print(json.dumps(audit(),indent=2,sort_keys=True))

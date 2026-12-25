#!/usr/bin/env python3
"""T386.24: exact factorization of the cellular defect by finite holonomy.

For each coordinate pair, in the exterior representation,
W_i W_j - W_j W_i = (H_ij - I) W_j W_i,
where H_ij = W_i W_j W_i^{-1} W_j^{-1}.
This is a finite-step identity; it is not the infinitesimal curvature
Taylor expansion and does not identify the defect with rho_*(F_ij).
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
    I=sp.eye(64)
    active=[]; flat=[]; max_entry=0
    orientation_checks=0
    for i,j in combinations(range(6),2):
        Wi,Wj=W[i],W[j]
        # Exterior representation is invertible because each Wi is.
        H=(Wi*Wj*Wi.inv()*Wj.inv())
        C=Wi*Wj-Wj*Wi
        factor=(H-I)*Wj*Wi
        err=C-factor
        assert err==sp.zeros(64)
        max_entry=max(max_entry,max((abs(v) for v in C),default=0))
        if C==sp.zeros(64):
            flat.append([i,j])
            assert H==I
        else:
            active.append([i,j])
            assert H!=I
        # Reverse orientation: H_ji = H_ij^{-1}, and C_ji=-C_ij.
        Hrev=(Wj*Wi*Wj.inv()*Wi.inv())
        assert Hrev==H.inv()
        assert (Wj*Wi-Wi*Wj)==-C
        orientation_checks+=1
    assert len(active)==6 and len(flat)==9
    return {
      "stage":"T386.24",
      "representation":"64-dimensional exterior lift of the local Cayley transports",
      "identity":"W_i W_j - W_j W_i = (H_ij - I) W_j W_i",
      "finite_holonomy":"H_ij = W_i W_j W_i^{-1} W_j^{-1}",
      "coordinate_pairs_checked":15,
      "active_same_block_pairs":active,
      "flat_mixed_pairs":flat,
      "exact_symbolic_factorization_checks":15,
      "orientation_reversal_checks":orientation_checks,
      "all_factorizations_exact":True,
      "all_reverse_holonomies_are_inverses":True,
      "interpretation":"The cellular composition defect is exactly the finite exterior holonomy defect multiplied by the ordered transport W_j W_i. It is not itself the infinitesimal curvature lift; T386.22 gives the separate quadratic Taylor coefficient.",
      "status":"EXACT_RATIONAL_FINITE_HOLONOMY_FACTORISATION"
    }

if __name__=="__main__":
    print(json.dumps(audit(),indent=2,sort_keys=True))

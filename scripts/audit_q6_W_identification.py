#!/usr/bin/env python3
"""Identification of W* = ker(d1^U d0^U) for generic U.

RESULT: W* is the COORDINATE subspace spanned by the 7 vertex
deltas at Hamming weight >= 5  (the polar cap around vertex
63 = 111111: six weight-5 vertices + the weight-6 vertex).
Equivalently the closed unit Hamming ball around the
antipode of the origin -- the two poles of Q6 are exchanged
by sigma: cap(<=>) ball(<1).

Certificate: F(U) e_v = 0 to ~1e-16 for exactly these 7
vertices across independent random seeds, while |F e_v| ~ 5
for all other vertices.  Since entries of F are Laurent
monomials in the link phases, vanishing on an open set of U
implies the polynomial identity F(U) W* = 0.

Corollaries:
- dim W = 7 = C(6,5)+C(6,6): combinatorial, not spectral.
- Exact Hamming isotropy is TRIVIAL for coordinate subspaces
  (each delta has weight dim_k/64 on every Walsh sector).
- E7 = d0(W*) = gradients of polar-cap deltas: the rigid
  sector of the antipodal obstruction lives at the poles.
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.audit_q6_hodge_dirac import Setup
from scripts.audit_q6_hodge_dirac import build_index as bi
from scripts.audit_q6_dirac_index import rand_config, covariant_d0, covariant_d1


def main():
    S = Setup()
    bi(S)
    vidx2int = {v: i for i, v in S.int2vidx.items()}
    cap = [i for i in range(64)
           if bin(vidx2int[i]).count("1") >= 5]
    assert len(cap) == 7
    cap_ints = sorted(vidx2int[i] for i in cap)

    out = {"cap_vertex_ints": cap_ints,
           "cap_description": "Hamming weight >= 5 (polar cap "
                              "around vertex 63)"}
    for seed in (5, 17, 99, 12345, 777):
        rng = np.random.default_rng(seed)
        ph = rand_config(rng, S) * S.edge_mask()
        F = covariant_d1(S, ph) @ covariant_d0(S, ph)
        res_cap = max(float(np.linalg.norm(F[:, i])) for i in cap)
        others = [i for i in range(64) if i not in cap]
        res_oth = min(float(np.linalg.norm(F[:, i])) for i in others)
        # rank of F
        rk = int(np.linalg.matrix_rank(F, tol=1e-9))
        out[f"seed_{seed}"] = {
            "max_Fe_v_on_cap": res_cap,
            "min_Fe_v_off_cap": res_oth,
            "rank_F": rk,
        }
    Path("audits/Q6_W_IDENTIFICATION.json").write_text(
        json.dumps(out, indent=2) + "\n")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()

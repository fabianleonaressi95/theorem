#!/usr/bin/env python3
"""T208 correction: prove the same-primal-carrier star cannot be involutive.

The obstruction is a rank bound, not a numerical tolerance issue.
A valid geometric star must target dual cells indexed by primal cells.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import scripts.audit_q6_cell_hodge as CH


def run():
    faces = CH.faces_by_dim(6)
    dims = [len(faces[k]) for k in range(7)]
    rows = {}
    for k in range(7):
        a, b = dims[k], dims[6-k]
        rank_bound = min(a, b)
        rows[str(k)] = {
            "dim_primal_Ck": a,
            "dim_primal_C6_minus_k": b,
            "composition_rank_upper_bound": rank_bound,
            "identity_dimension": a,
            "identity_possible_on_same_primal_carrier": rank_bound == a,
            "rank_defect_lower_bound": a-rank_bound,
        }
    # For a same-primal-carrier star, k=0,1,2 cannot compose to +/-I.
    impossible = [k for k in (0, 1, 2)
                  if not rows[str(k)]["identity_possible_on_same_primal_carrier"]]
    assert dims == [64, 192, 240, 160, 60, 12, 1], dims
    assert impossible == [0, 1, 2], impossible
    out = {
        "audit": "T208_same_primal_star_rank_obstruction",
        "cell_counts": dims,
        "degrees": rows,
        "impossible_degrees": impossible,
        "conclusion": (
            "A star_k:C^k(K)->C^(6-k)(K) on the same primal cubical "
            "carrier cannot satisfy star_(6-k) star_k = +/-I in "
            "degrees 0,1,2. A dual block carrier indexed by primal "
            "cells is required; boundary absolute/relative complexes "
            "must be specified."
        ),
        "status": "PASS_EXACT_DIMENSIONAL_OBSTRUCTION",
    }
    outpath = ROOT / "audits/Q6_T208_DUAL_CARRIER.json"
    outpath.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    run()

"""T295: exact A5 leakage of the two degree-five DH kernels.

For every nonidentity A5 element, compute rank(B rho(g) K) and
dim(K intersect rho(g)^(-1) K). No representation on K is assumed.
"""
from __future__ import annotations
import json
from collections import Counter
import sympy as sp

from audits.t279bis_dh5_cartan_restriction import (
    exact_h3_group, sylow5_representation, audit as t279bis_audit
)


def audit():
    elements, _index, _generators = exact_h3_group()
    _sylow, _perms, rho5 = sylow5_representation(elements)

    # The A5 component is the five-coordinate permutation; discard the
    # central sign bit and retain one matrix for each of the 60 A5 elements.
    rho_by_p = {}
    for (p, bit), rho in zip(elements, rho5):
        if p in rho_by_p and rho_by_p[p] != sp.Matrix(rho):
            raise AssertionError("A5 representation depends on central bit")
        rho_by_p[p] = sp.Matrix(rho)
    if len(rho_by_p) != 60:
        raise AssertionError(f"Expected 60 A5 elements, got {len(rho_by_p)}")

    source = t279bis_audit()
    blocks = {
        row["C2_sign"]: sp.Matrix(row["DH_block_raw_integer_matrix"])
        for row in source["fourier_blocks"]
    }

    results = []
    for sign in ("+", "-"):
        B = blocks[sign]
        K = sp.Matrix.hstack(*B.nullspace())
        kdim = K.cols
        if B.rank() + kdim != 5:
            raise AssertionError("Exact rank-nullity failure")

        rows = []
        for p, rho in sorted(rho_by_p.items()):
            if p == tuple(range(5)):
                continue
            leakage = B * rho * K
            leakage_rank = int(leakage.rank())
            intersection_dim = kdim - leakage_rank
            rows.append({
                "permutation": list(p),
                "leakage_rank": leakage_rank,
                "intersection_dimension": intersection_dim,
            })

        if len(rows) != 59:
            raise AssertionError("A5 nonidentity element count is not 59")
        rank_hist = dict(sorted(Counter(x["leakage_rank"] for x in rows).items()))
        intersection_hist = dict(sorted(Counter(
            x["intersection_dimension"] for x in rows
        ).items()))
        results.append({
            "C2_sign": sign,
            "ambient_dimension": 5,
            "kernel_dimension": kdim,
            "nonidentity_A5_elements": len(rows),
            "leakage_rank_histogram": {str(k): v for k, v in rank_hist.items()},
            "intersection_dimension_histogram": {
                str(k): v for k, v in intersection_hist.items()
            },
            "all_nonidentity_elements_move_kernel": all(
                x["leakage_rank"] > 0 for x in rows
            ),
            "all_elementwise_intersections": rows,
        })

    if results[0]["all_elementwise_intersections"] != results[1]["all_elementwise_intersections"]:
        # Matrices can differ by sector; only compare the group indexing below.
        if [x["permutation"] for x in results[0]["all_elementwise_intersections"]] != [
            x["permutation"] for x in results[1]["all_elementwise_intersections"]
        ]:
            raise AssertionError("A5 element indexing differs between sectors")

    if not all(x["all_nonidentity_elements_move_kernel"] for x in results):
        raise AssertionError("A nonidentity A5 element unexpectedly preserves a kernel")

    return {
        "task": "T295_EXACT_A5_DH5_KERNEL_LEAKAGE",
        "ambient_A5_order": 60,
        "nonidentity_A5_elements_checked": 59,
        "method": "exact rational nullspaces and exact matrix ranks",
        "intersection_convention": "K intersect rho(g)^(-1) K",
        "blocks": results,
        "interpretation": (
            "Neither DH kernel is an A5-invariant subrepresentation. "
            "Elementwise leakage and intersection dimensions are exact; "
            "no Cartan or Mobius geometric identification is asserted."
        ),
        "epistemic_status": {
            "A5_noninvariance": "EXACT_CERTIFICATE",
            "elementwise_intersections": "EXACT_CERTIFICATE",
            "common_geometric_residual": "OPEN",
            "D5_IV_identification": "OPEN",
        },
        "status": "PASS_T295_EXACT_A5_KERNEL_LEAKAGE",
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))

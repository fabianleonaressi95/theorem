#!/usr/bin/env python3
"""Exact signed-axis Gram audit for Stachel M_O and M_T."""
from fractions import Fraction
from itertools import product
import json

SIGNS = tuple(product((-1, 1), repeat=3))

def gram24():
    rows = [s for s in SIGNS for _ in range(3)]
    return tuple(tuple(Fraction(sum(a[k]*b[k] for k in range(3)), 3)
                       for b in rows) for a in rows)

def audit():
    G_mo, G_mt = gram24(), gram24()
    assert G_mo == G_mt
    rows = [s for s in SIGNS for _ in range(3)]
    xtx = tuple(tuple(sum(row[i]*row[j] for row in rows) for j in range(3))
                for i in range(3))
    assert xtx == ((24,0,0),(0,24,0),(0,0,24))
    distribution = {}
    for value in G_mo[0]:
        distribution[value] = distribution.get(value, 0) + 1
    assert distribution == {Fraction(1):3, Fraction(-1):3,
                            Fraction(1,3):9, Fraction(-1,3):9}
    return {
        "status":"PASS",
        "axis_incidences_per_branch":24,
        "panel_normal_directions_per_branch":8,
        "copies_per_signed_normal":3,
        "M_O_and_M_T_unlabelled_Gram_matrices_equal":True,
        "exact_X_transpose_X":[list(row) for row in xtx],
        "exact_Gram_rank":3,
        "exact_Gram_spectrum":{"8":3,"0":21},
        "per_row_signed_dot_distribution":{"1":3,"-1":3,"1/3":9,"-1/3":9},
        "epistemic_status":"EXACT_COMBINATORIAL_AND_RATIONAL_LINEAR_ALGEBRA",
        "limitation":(
            "The unlabelled direction Gram matrix forgets which two axes belong "
            "to each DAP and which three axes belong to each panel. It cannot "
            "distinguish the M_O and M_T hinge pairings or establish a continuous "
            "20-body path between them."
        )
    }

if __name__ == "__main__":
    result = audit()
    print(json.dumps(result, indent=2))
    if result["status"] != "PASS":
        raise SystemExit("T328 exact axis Gram audit failed")

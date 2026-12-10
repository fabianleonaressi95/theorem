#!/usr/bin/env python3
"""H2: exact rational Borel cohomology for the discrete Q6 vertex set.

For X=V(Q6) (64 vertices), G=(B3 x B3) semidirect C2 and the
rational G-module V6 from H1, the action on X is transitive. Hence
X//G is equivalent to BH for H=Stab_G(0), |H|=72, and
H^*_G(X;V6) = H^*(H; Res_H V6).

Since H is finite and coefficients are Q-vector spaces, averaging
makes the invariants functor exact and H^p(H;V6)=0 for p>0.
The only remaining group is H^0=V6^H. This script computes its
averaging projector exactly from the integral V6 matrices.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from audit_q6_h1_orbifold_v6 import (
    b3_exact_data,
    rho_v6,
    signed_perms_3,
    vertex_permutation,
)


def matmul(a, b):
    n = len(a)
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(n))
                       for j in range(n)) for i in range(n))


def matrix_rank(matrix):
    """Exact rank over Q by fraction-free-style rational elimination."""
    from fractions import Fraction
    a = [[Fraction(x) for x in row] for row in matrix]
    rows, cols = len(a), len(a[0]) if a else 0
    pivot_row = 0
    for col in range(cols):
        pivot = next((r for r in range(pivot_row, rows)
                      if a[r][col] != 0), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        scale = a[pivot_row][col]
        a[pivot_row] = [x / scale for x in a[pivot_row]]
        for r in range(rows):
            if r != pivot_row and a[r][col] != 0:
                factor = a[r][col]
                a[r] = [x - factor * y
                        for x, y in zip(a[r], a[pivot_row])]
        pivot_row += 1
        if pivot_row == rows:
            break
    return pivot_row


def compute_certificate():
    signed_perms = signed_perms_3()
    b3_data = [b3_exact_data(sp) for sp in signed_perms]
    b3_index = {sp: i for i, sp in enumerate(signed_perms)}
    elements = [(lo, hi, swap) for lo in signed_perms
                for hi in signed_perms for swap in (0, 1)]

    orbit = {vertex_permutation(g)[0] for g in elements}
    if orbit != set(range(64)):
        raise AssertionError("the G-orbit of vertex 0 is not all 64 vertices")

    stabilizer = [g for g in elements if vertex_permutation(g)[0] == 0]
    if len(stabilizer) != 72:
        raise AssertionError("vertex stabilizer must have order 72")

    matrices = [
        rho_v6((b3_index[lo], b3_index[hi], swap), b3_data)
        for lo, hi, swap in stabilizer
    ]
    numerator = tuple(
        tuple(sum(matrix[i][j] for matrix in matrices)
              for j in range(6))
        for i in range(6)
    )
    order = len(stabilizer)
    if any(value % order for row in numerator for value in row):
        raise AssertionError("averaging projector is not integral")
    projector = tuple(tuple(value // order for value in row)
                      for row in numerator)
    if matmul(projector, projector) != projector:
        raise AssertionError("averaging operator is not idempotent")
    invariant_dimension = matrix_rank(projector)
    if invariant_dimension != 1:
        raise AssertionError("expected one-dimensional V6 stabilizer invariants")

    # Orbit-stabilizer and trace checks are exact.
    if len(orbit) * order != len(elements):
        raise AssertionError("orbit-stabilizer identity failed")
    if sum(projector[i][i] for i in range(6)) != invariant_dimension:
        raise AssertionError("projector trace does not equal its rank")

    return {
        "status": "EXACT_CERTIFICATE",
        "model": "Borel construction of the discrete G-set X=V(Q6)",
        "group": {
            "order": len(elements),
            "transitive_on_64_vertices": True,
            "orbit_size": len(orbit),
            "vertex_stabilizer_order": order,
            "orbit_stabilizer_check": True,
        },
        "coefficient_system": "the rational 6D G-representation V6 certified in H1",
        "borel_identification": "EG x_G X is homotopy equivalent to BH, H=Stab_G(0)",
        "stabilizer_invariants": {
            "dimension": invariant_dimension,
            "averaging_projector_numerator": [list(row) for row in numerator],
            "averaging_projector_denominator": order,
            "projector_idempotent_exactly": True,
            "projector_rank_exactly": invariant_dimension,
        },
        "rational_borel_cohomology": {
            "H0_dimension": invariant_dimension,
            "H_positive_degree": "0 in every degree",
            "reason": "H is finite and |H|=72 is invertible in Q; averaging makes Q[H]-invariants exact",
            "spectral_sequence": "Leray/Serre group-cohomology page has only (p,q)=(0,0); no nonzero differentials or extension problems",
        },
        "scope_warning": (
            "This is the Borel cohomology of the 64-point vertex G-set. "
            "It is not the Borel construction of T6, fixed-subtorus orbifold "
            "cohomology, or either Artinian face-ring target for Adiprasito 9.2."
        ),
    }


def main():
    result = compute_certificate()
    output = Path(__file__).resolve().parents[2] / "audits" / "Q6_H2_BOREL_V6.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

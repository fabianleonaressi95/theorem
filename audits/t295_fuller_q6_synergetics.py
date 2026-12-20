#!/usr/bin/env python3
"""T295 Fuller–Q6 audit: exact Gram obstruction and testable research map.

The six selected cube face-diagonal axes live in R^3. The six coordinate
axes of Q6 are an orthonormal basis of R^6. Their Gram ranks differ, so no
linear Gram-preserving map can identify these two six-vector systems.
This is a precise obstruction to a naive IVM = Q6-axis identification.
"""
from __future__ import annotations

import json


def dot(a: tuple[int, ...], b: tuple[int, ...]) -> int:
    return sum(x * y for x, y in zip(a, b))


def gram(vectors: list[tuple[int, ...]]) -> list[list[int]]:
    return [[dot(a, b) for b in vectors] for a in vectors]


def rank_over_rationals(matrix: list[list[int]]) -> int:
    """Exact Gaussian elimination; all pivots remain rational via fractions."""
    from fractions import Fraction

    a = [[Fraction(x) for x in row] for row in matrix]
    rows = len(a)
    cols = len(a[0]) if rows else 0
    pivot_row = 0
    for col in range(cols):
        pivot = next((r for r in range(pivot_row, rows) if a[r][col] != 0), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        scale = a[pivot_row][col]
        a[pivot_row] = [x / scale for x in a[pivot_row]]
        for r in range(rows):
            if r != pivot_row and a[r][col] != 0:
                factor = a[r][col]
                a[r] = [a[r][j] - factor * a[pivot_row][j] for j in range(cols)]
        pivot_row += 1
        if pivot_row == rows:
            break
    return pivot_row


def fuller_q6_audit() -> dict:
    # One representative from each antipodal pair of cube face diagonals.
    ivm_axes = [
        (1, 1, 0), (1, -1, 0),
        (1, 0, 1), (1, 0, -1),
        (0, 1, 1), (0, 1, -1),
    ]
    ivm_gram = gram(ivm_axes)
    q6_axes = [
        tuple(int(i == j) for i in range(6))
        for j in range(6)
    ]
    q6_gram = gram(q6_axes)
    ivm_rank = rank_over_rationals(ivm_gram)
    q6_rank = rank_over_rationals(q6_gram)
    return {
        "audit": "T295-FULLER-Q6",
        "ivm_candidate": {
            "description": "six antipodal axes represented by the six cube face-diagonal directions in R^3",
            "vectors": [list(v) for v in ivm_axes],
            "gram_matrix": ivm_gram,
            "gram_rank_over_Q": ivm_rank,
            "ambient_dimension": 3,
        },
        "q6_coordinate_axes": {
            "description": "six orthonormal coordinate axes of R^6",
            "gram_matrix": q6_gram,
            "gram_rank_over_Q": q6_rank,
            "ambient_dimension": 6,
        },
        "comparison": {
            "gram_preserving_linear_identification_exists": ivm_rank == q6_rank,
            "exact_obstruction": "rank(Gram_IVM)=3 while rank(Gram_Q6)=6",
            "conclusion": "No linear isometry can identify these six Q6 coordinate axes with the six selected 3D cube face-diagonal axes.",
            "scope_warning": "This rules out only the naive six-vector Gram identification. It does not rule out embeddings into a larger space, nonlinear maps, quotient constructions, or a different Fuller vector selection.",
        },
        "research_map": {
            "synergy": {
                "q6_object": "coupled operator H(theta)=L_Q6+(gamma0/theta)L_Fano from T295",
                "test": "compare coupled and uncoupled spectral observables",
                "status": "MODEL_DEPENDENT; matrix family and monotonicity audited separately",
            },
            "tensegrity": {
                "q6_object": "bar-and-cable framework with rigidity matrix and signed member stresses",
                "test": "solve nodal equilibrium R(p)^T sigma=0 with cable/strut sign constraints",
                "status": "OPEN; no geometry, constitutive law, or nonzero equilibrium stress fixed",
            },
            "isotropic_vector_matrix": {
                "q6_object": "six Q6 coordinate axes versus six selected 3D cube face-diagonal axes",
                "test": "exact Gram-rank comparison",
                "status": "EXACT_OBSTRUCTION for the naive linear Gram-preserving identification",
            },
            "jitterbug": {
                "q6_object": "continuous family of embeddings with tracked edge lengths and symmetry changes",
                "test": "construct a parameterized realization and audit its endpoint polyhedra",
                "status": "OPEN; no Q6 realization path supplied",
            },
            "concentric_hierarchy": {
                "q6_object": "nested subsets or subcomplexes compared with sectors 1+7+7+49",
                "test": "define inclusions and compute induced homology/spectra",
                "status": "ANALOGY_ONLY; sector sizes alone do not prove a nested polyhedral hierarchy",
            },
            "ephemeralization": {
                "q6_object": "resource-cost functional for a specified implementation",
                "test": "compare performance per edge, degree of freedom, material, or energy",
                "status": "OPEN; no physical cost model specified",
            },
            "syntropy": {
                "q6_object": "candidate concentration or entropy-production functional on a defined dynamics",
                "test": "derive the functional from a stated stochastic/thermodynamic model",
                "status": "OPEN; not treated as an established physical anti-entropy law",
            },
        },
        "epistemic_status": {
            "EXACT_CERTIFICATE": [
                "the selected six 3D face-diagonal axes have Gram rank 3",
                "the six Q6 coordinate axes have Gram rank 6",
                "the naive Gram-preserving linear identification is impossible",
            ],
            "MODEL_DEPENDENT": [
                "synergy represented by the T295 coupled graph operator",
            ],
            "OPEN": [
                "a tensegrity realization on Q6",
                "a jitterbug path compatible with Q6",
                "a nested-polyhedra realization of the Q6 sector partition",
                "an ephemeralization cost functional",
                "a thermodynamically grounded syntropy functional",
            ],
        },
    }


if __name__ == "__main__":
    result = fuller_q6_audit()
    assert result["ivm_candidate"]["gram_rank_over_Q"] == 3
    assert result["q6_coordinate_axes"]["gram_rank_over_Q"] == 6
    assert not result["comparison"]["gram_preserving_linear_identification_exists"]
    print(json.dumps(result, indent=2, sort_keys=True))

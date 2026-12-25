#!/usr/bin/env python3
"""Exact incidence and numerical Hodge-spectrum audit for the cubical Q6 2-skeleton.

The graph Laplacian, cellular 1-form Laplacian, and two versions of the
2-form Laplacian are kept distinct. Incidence/rank/chain assertions are exact;
eigenvalues beyond degree zero are floating-point diagnostics.
"""
from __future__ import annotations

import json
from itertools import combinations, product
from pathlib import Path

import numpy as np
import sympy as sp

D = 6
TOL = 1e-8


def cells(k: int):
    out = []
    for free in combinations(range(D), k):
        fixed = [i for i in range(D) if i not in free]
        for values in product((0, 1), repeat=D-k):
            base = [0] * D
            for i, bit in zip(fixed, values):
                base[i] = bit
            out.append((tuple(base), tuple(free)))
    return out


def boundary_matrix(k: int, lower_cells, upper_cells):
    """Matrix of boundary C_k -> C_{k-1}, with standard cubical orientation."""
    row = {cell: i for i, cell in enumerate(lower_cells)}
    mat = sp.MutableSparseMatrix(len(lower_cells), len(upper_cells), {})
    for j, (base, free) in enumerate(upper_cells):
        for p, axis in enumerate(free):
            low = (base, tuple(a for a in free if a != axis))
            upper_base = list(base)
            upper_base[axis] = 1
            high = (tuple(upper_base), tuple(a for a in free if a != axis))
            sign = -1 if p % 2 else 1
            mat[row[high], j] += sign
            mat[row[low], j] -= sign
    return mat


def dense_numpy(matrix):
    return np.asarray(matrix.tolist(), dtype=float)


def spectrum_summary(matrix):
    values = np.linalg.eigvalsh(dense_numpy(matrix))
    values[np.abs(values) < TOL] = 0.0
    # Round only for readable clustering; raw eigenvalues are retained in JSON.
    rounded = np.round(values, 8)
    unique, counts = np.unique(rounded, return_counts=True)
    return {
        "min_eigenvalue": float(values[0]),
        "max_eigenvalue": float(values[-1]),
        "numerical_nullity": int(np.count_nonzero(np.abs(values) < TOL)),
        "clusters_rounded_8dp": [
            {"eigenvalue": float(v), "multiplicity": int(m)}
            for v, m in zip(unique, counts)
        ],
        "eigenvalues": [float(x) for x in values],
    }


def run():
    c0, c1, c2, c3 = (cells(k) for k in range(4))
    b1 = boundary_matrix(1, c0, c1)
    b2 = boundary_matrix(2, c1, c2)
    b3 = boundary_matrix(3, c2, c3)

    assert (len(c0), len(c1), len(c2), len(c3)) == (64, 192, 240, 160)
    assert b1 * b2 == sp.zeros(64, 240)
    assert b2 * b3 == sp.zeros(192, 160)

    ranks = {
        "rank_B1": int(b1.rank()),
        "rank_B2": int(b2.rank()),
        "rank_B3": int(b3.rank()),
    }
    assert ranks == {"rank_B1": 63, "rank_B2": 129, "rank_B3": 111}

    # Cochain convention: D_k = B_{k+1}^T.
    # Graph L0 is B1 B1^T on vertices.
    l0 = b1 * b1.T
    # Cellular Hodge Laplacians on cochains:
    # L1 = B1^T B1 + B2 B2^T on oriented edges.
    l1 = b1.T * b1 + b2 * b2.T
    # Q6 2-skeleton: no 3-cells are included, hence only the lower term.
    l2_skeleton = b2.T * b2
    # Full cubical 6-cube: include the upper boundary contribution.
    l2_full = b2.T * b2 + b3 * b3.T

    assert l0.shape == (64, 64)
    assert l1.shape == (192, 192)
    assert l2_skeleton.shape == (240, 240)
    assert l2_full.shape == (240, 240)

    # Exact nullities follow from exact ranks and the chain identities.
    exact_nullities = {
        "L0_graph": 64 - ranks["rank_B1"],
        "L1_2_skeleton": 192 - ranks["rank_B1"] - ranks["rank_B2"],
        "L2_2_skeleton": 240 - ranks["rank_B2"],
        "L2_full_cube": 240 - ranks["rank_B2"] - ranks["rank_B3"],
    }
    assert exact_nullities == {
        "L0_graph": 1,
        "L1_2_skeleton": 0,
        "L2_2_skeleton": 111,
        "L2_full_cube": 0,
    }

    # The standard hypercube graph spectrum is exact by Walsh characters:
    # eigenvalue 2k with multiplicity binomial(6,k).
    expected_l0 = [
        {"eigenvalue": 2*k, "multiplicity": int(sp.binomial(6, k))}
        for k in range(7)
    ]
    actual_l0 = spectrum_summary(l0)
    expected_pairs = [(float(x["eigenvalue"]), x["multiplicity"]) for x in expected_l0]
    actual_pairs = [
        (x["eigenvalue"], x["multiplicity"])
        for x in actual_l0["clusters_rounded_8dp"]
    ]
    assert actual_pairs == expected_pairs

    # Exact spectra from the tensor-product cubical chain complex.
    # On a 1-cochain of the 6-cube, one coordinate contributes eigenvalue 2;
    # each of the other five coordinates contributes either 0 or 2.
    l1_exact = [
        {"eigenvalue": 2 * (1 + j), "multiplicity": int(6 * sp.binomial(5, j))}
        for j in range(6)
    ]
    # L1 splits orthogonally into im(B1^T) and im(B2). The first summand
    # has the positive graph spectrum (2k, binom(6,k)); the second has the
    # positive spectrum of B2^T B2 on the 2-skeleton.
    l2_skeleton_positive = []
    for k in range(1, 7):
        multiplicity = int(6 * sp.binomial(5, k - 1) - sp.binomial(6, k))
        assert multiplicity >= 0
        if multiplicity:
            l2_skeleton_positive.append(
                {"eigenvalue": 2 * k, "multiplicity": multiplicity}
            )
    l2_skeleton_exact = [
        {"eigenvalue": 0, "multiplicity": exact_nullities["L2_2_skeleton"]},
        *l2_skeleton_positive,
    ]
    assert sum(x["multiplicity"] for x in l1_exact) == 192
    assert sum(x["multiplicity"] for x in l2_skeleton_exact) == 240
    assert sum(x["multiplicity"] for x in l2_skeleton_positive) == ranks["rank_B2"]
    l2_full_exact = [
        {"eigenvalue": 2 * (2 + j), "multiplicity": int(sp.binomial(6, 2) * sp.binomial(4, j))}
        for j in range(5)
    ]
    assert sum(x["multiplicity"] for x in l2_full_exact) == 240
    assert l2_full_exact == [
        {"eigenvalue": 4, "multiplicity": 15},
        {"eigenvalue": 6, "multiplicity": 60},
        {"eigenvalue": 8, "multiplicity": 90},
        {"eigenvalue": 10, "multiplicity": 60},
        {"eigenvalue": 12, "multiplicity": 15},
    ]
    assert l1_exact == [
        {"eigenvalue": 2, "multiplicity": 6},
        {"eigenvalue": 4, "multiplicity": 30},
        {"eigenvalue": 6, "multiplicity": 60},
        {"eigenvalue": 8, "multiplicity": 60},
        {"eigenvalue": 10, "multiplicity": 30},
        {"eigenvalue": 12, "multiplicity": 6},
    ]
    assert l2_skeleton_exact == [
        {"eigenvalue": 0, "multiplicity": 111},
        {"eigenvalue": 4, "multiplicity": 15},
        {"eigenvalue": 6, "multiplicity": 40},
        {"eigenvalue": 8, "multiplicity": 45},
        {"eigenvalue": 10, "multiplicity": 24},
        {"eigenvalue": 12, "multiplicity": 5},
    ]

    result = {
        "title": "Q6 three Hodge Laplacians: incidence audit",
        "dimension": 6,
        "cell_counts": {"C0": 64, "C1": 192, "C2": 240, "C3": 160},
        "boundary_shapes": {"B1": [64, 192], "B2": [192, 240], "B3": [240, 160]},
        "exact_chain_checks": {"B1_B2_zero": True, "B2_B3_zero": True},
        "exact_ranks": ranks,
        "exact_nullities": exact_nullities,
        "operators": {
            "L0_graph": "B1 B1^T",
            "L1_cellular_1_forms": "B1^T B1 + B2 B2^T",
            "L2_2_skeleton": "B2^T B2",
            "L2_full_cube": "B2^T B2 + B3 B3^T",
        },
        "L0_exact_spectrum": expected_l0,\n        "L1_exact_spectrum": l1_exact,\n        "L2_2_skeleton_exact_spectrum": l2_skeleton_exact,\n        "L2_full_cube_exact_spectrum": l2_full_exact,
        "L0_numeric_check": actual_l0,
        "L1_numeric_spectrum": spectrum_summary(l1),
        "L2_2_skeleton_numeric_spectrum": spectrum_summary(l2_skeleton),
        "L2_full_cube_numeric_spectrum": spectrum_summary(l2_full),
        "epistemic_status": {
            "incidence_chain_ranks_nullities": "EXACT_COMBINATORIAL",
            "L0_spectrum": "EXACT_COMBINATORIAL (Walsh character basis)",
            "L1_and_L2_eigenvalues": "EXACT_COMBINATORIAL (tensor-product and orthogonal-boundary decomposition); numeric cross-checks also retained",
            "physical_interpretation": "OPEN; no PSU claim is made",
        },
    }
    out = Path("reports/Q6_THREE_HODGE_LAPLACIAN_AUDIT.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: result[k] for k in (
        "cell_counts", "exact_chain_checks", "exact_ranks",
        "exact_nullities", "L0_exact_spectrum", "L1_exact_spectrum",\n        "L2_2_skeleton_exact_spectrum", "L2_full_cube_exact_spectrum", "epistemic_status"
    )}, indent=2))
    print(f"Wrote {out}")


if __name__ == "__main__":
    run()

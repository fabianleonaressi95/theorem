#!/usr/bin/env python3
"""Exact integral gluing of antipodal parity H2 lattices in Q6."""
import argparse
import json
from pathlib import Path
import numpy as np
import sympy as sp
from sympy import ZZ
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.normalforms import smith_normal_decomp
from sympy.matrices.normalforms import smith_normal_form
from q6_antipodal_deck_parity_audit import load_bundle, build_complex, parity_basis

def as_domain_matrix(matrix):
    arr = np.asarray(matrix, dtype=int)
    return DomainMatrix([[ZZ(int(x)) for x in row] for row in arr.tolist()],
                        (arr.shape[0], arr.shape[1]), ZZ)

def integer_kernel_basis(matrix):
    """Saturated integer kernel basis from unimodular Smith transformations."""
    smith, left, right = smith_normal_decomp(as_domain_matrix(matrix))
    smith, right = smith.to_Matrix(), right.to_Matrix()
    rank = sum(1 for i in range(min(smith.shape)) if smith[i, i] != 0)
    return right[:, rank:], rank

def sector_cycle_basis(B1, B2, P0, P1, P2, parity):
    A0, r0 = parity_basis(P0, parity)
    A1, r1 = parity_basis(P1, parity)
    A2, r2 = parity_basis(P2, parity)
    d1_full, d2_full = B1 @ A1, B2 @ A2
    d1, d2 = d1_full[r0, :], d2_full[r1, :]
    if not np.array_equal(d1_full, A0 @ d1):
        raise AssertionError("sector d1 does not intertwine")
    if not np.array_equal(d2_full, A1 @ d2):
        raise AssertionError("sector d2 does not intertwine")
    cycles, rank = integer_kernel_basis(d2)
    if not np.array_equal(d2 @ np.asarray(cycles.tolist(), dtype=object),
                          np.zeros((d2.shape[0], cycles.shape[1]), dtype=object)):
        raise AssertionError("sector cycle basis is not in the kernel")
    return sp.Matrix(A2.tolist()) * cycles, rank, cycles.shape[1]

def compute_gluing(bundle):
    X, edges = load_bundle(bundle)
    _, B1, B2, P0, P1, P2 = build_complex(X, edges)
    plus_cycles, plus_rank, plus_b2 = sector_cycle_basis(B1, B2, P0, P1, P2, +1)
    minus_cycles, minus_rank, minus_b2 = sector_cycle_basis(B1, B2, P0, P1, P2, -1)
    full_cycles, full_rank = integer_kernel_basis(B2)
    if (plus_b2, minus_b2, full_cycles.shape[1]) != (55, 56, 111):
        raise AssertionError("unexpected H2 ranks")
    if not np.array_equal(B2 @ np.asarray(full_cycles.tolist(), dtype=object),
                          np.zeros((B2.shape[0], full_cycles.shape[1]), dtype=object)):
        raise AssertionError("full cycle basis is not in the kernel")

    sector_generators = sp.Matrix.hstack(plus_cycles, minus_cycles)
    pivot_rows = list(full_cycles.T.rref()[1])
    square_minor = full_cycles[pivot_rows, :]
    if square_minor.det() == 0:
        raise AssertionError("failed to select an invertible kernel minor")
    inclusion = square_minor.inv() * sector_generators[pivot_rows, :]
    if any(sp.denom(value) != 1 for value in inclusion):
        raise AssertionError("sector cycle has nonintegral full-lattice coordinates")
    if full_cycles * inclusion != sector_generators:
        raise AssertionError("sector cycles do not match their full-lattice coordinates")

    inclusion_snf = smith_normal_form(inclusion, domain=ZZ)
    factors = [abs(int(inclusion_snf[i, i]))
               for i in range(min(inclusion_snf.shape))
               if inclusion_snf[i, i] != 0]
    summary = {}
    for factor in factors:
        summary[str(factor)] = summary.get(str(factor), 0) + 1
    index = 1
    for factor in factors:
        index *= factor

    rows = [[int(inclusion[i, j]) % 2 for j in range(inclusion.cols)]
            for i in range(inclusion.rows)]
    rank_mod2 = 0
    for col in range(inclusion.cols):
        pivot = next((r for r in range(rank_mod2, len(rows)) if rows[r][col]), None)
        if pivot is None:
            continue
        rows[rank_mod2], rows[pivot] = rows[pivot], rows[rank_mod2]
        for r in range(len(rows)):
            if r != rank_mod2 and rows[r][col]:
                rows[r] = [a ^ b for a, b in zip(rows[r], rows[rank_mod2])]
        rank_mod2 += 1

    checks = {
        "plus_H2_rank_55": plus_b2 == 55,
        "minus_H2_rank_56": minus_b2 == 56,
        "full_H2_rank_111": full_cycles.shape[1] == 111,
        "inclusion_matrix_integral_full_rank": inclusion.shape == (111, 111) and len(factors) == 111,
        "smith_factors_are_56_ones_55_twos": summary == {"1": 56, "2": 55},
        "index_is_2_power_55": index == 2**55,
        "mod2_rank_is_56": rank_mod2 == 56,
    }
    report = {
        "status": "EXACT_INTEGER_H2_LATTICE_GLUING_CERTIFICATE",
        "construction": "geometric antipode from archived immersion; saturated integer kernels obtained from unimodular Smith transformations",
        "ranks": {"rank_d2_plus": plus_rank, "rank_d2_minus": minus_rank,
                  "rank_d2_full": full_rank, "rank_H2_plus": plus_b2,
                  "rank_H2_minus": minus_b2, "rank_H2_full": full_cycles.shape[1]},
        "inclusion": {"map": "H2_plus_lattice direct_sum H2_minus_lattice -> H2_full_lattice",
                      "matrix_shape": [111, 111], "smith_invariant_factors": summary,
                      "index": str(index), "quotient": "(Z/2Z)^55",
                      "rank_mod_2": rank_mod2},
        "interpretation": {
            "over_Q": "H2(Q6;Q) is the direct sum of the 55-dimensional even and 56-dimensional odd eigenspaces",
            "over_Z": "the sum of the integral parity cycle lattices is a proper sublattice of H2(Q6;Z), of index 2^55",
            "gluing": "55 independent order-two gluing classes are required to recover the full H2 lattice from the direct sum of the two eigenlattices",
            "caution": "the quotient measures failure of the parity cycle lattices to span the full integral H2 lattice; it is not torsion in H2(Q6;Z), which is free of rank 111"},
        "checks": checks,
    }
    if not all(checks.values()):
        raise AssertionError(f"gluing audit failed: {checks}")
    return report

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--bundle", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    report = compute_gluing(args.bundle)
    args.out.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))

if __name__ == "__main__":
    main()

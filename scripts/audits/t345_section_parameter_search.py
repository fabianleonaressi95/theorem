#!/usr/bin/env python3
"""T345: bounded exact search over rational right-inverse sections.

For P: Z^15 -> Z^9, all rational right inverses form an affine space
R0 + ker(P)^9. This audit enumerates, independently for each of the nine
columns, the 3^6 integer parameter vectors in [-1,1]^6 in the free
Gauss-Jordan coordinates. It minimizes each column's denominator within
that finite search box, combines the nine selected columns, and computes
the resulting overlattice index exactly by HNF.

This is a finite-search certificate only, not a proof of global minimality
over Q, nor of geometric/functorial canonicity.
"""
from itertools import product
from math import lcm
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "audits"))

from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form
import t343_unimodular_overlattice as t343


def common_denominator(vector):
    d = 1
    for x in vector:
        d = lcm(d, int(x.q))
    return d


def overlattice_index(P, R):
    generators = Matrix.hstack(Matrix.eye(P.cols), R)
    denominator = common_denominator(list(generators))
    H = hermite_normal_form((generators * denominator).applyfunc(int))
    assert H.shape == (P.cols, P.cols) and H.det() != 0
    basis = H / denominator
    inclusion = basis.inv()
    assert all(x.q == 1 for x in inclusion)
    return abs(int(inclusion.det())), denominator


def audit():
    P = t343.integral_pairing_matrix()
    solution, params = P.gauss_jordan_solve(Matrix.eye(P.rows))
    assert len(params) == 54

    # Determine the six free parameters affecting each output column,
    # rather than assuming SymPy's internal parameter ordering.
    groups = []
    for j in range(P.rows):
        used = [p for p in params if any(solution[i, j].has(p) for i in range(P.cols))]
        assert len(used) == 6, (j, used)
        groups.append(used)

    baseline = solution.subs({p: 0 for p in params})
    baseline_denominators = [
        common_denominator(baseline[:, j]) for j in range(P.rows)
    ]
    baseline_index, baseline_common_den = overlattice_index(P, baseline)

    choices = list(product((-1, 0, 1), repeat=6))
    selected_columns = []
    per_column = []
    for j, group in enumerate(groups):
        candidates = []
        for values in choices:
            candidate = solution[:, j].subs(dict(zip(group, values)))
            d = common_denominator(candidate)
            # Deterministic tie-break: lexicographically smallest parameter tuple.
            candidates.append((d, values, candidate))
        best_d = min(item[0] for item in candidates)
        best = min((item for item in candidates if item[0] == best_d),
                   key=lambda item: item[1])
        selected_columns.append(best[2])
        per_column.append({
            "column": j,
            "baseline_denominator": baseline_denominators[j],
            "minimum_denominator_in_box": best_d,
            "minimizers_in_box": sum(1 for item in candidates if item[0] == best_d),
            "selected_parameters": best[1],
        })

    R_search = Matrix.hstack(*selected_columns)
    assert P * R_search == Matrix.eye(P.rows)
    search_index, search_common_den = overlattice_index(P, R_search)

    # Also test the common-parameter diagonal subfamily at -1, 0, +1.
    diagonal = []
    for value in (-1, 0, 1):
        diagonal_solution = solution.subs({p: value for p in params})
        idx, den = overlattice_index(P, diagonal_solution)
        diagonal.append({"all_parameters": value, "common_denominator": den,
                         "overlattice_index": idx})

    assert baseline_index > 0 and search_index > 0
    return {
        "pairing_shape": P.shape,
        "parameter_dimension": len(params),
        "search_box_per_column": "[-1,1]^6 over integers",
        "candidates_per_column": len(choices),
        "columns_searched": len(groups),
        "baseline_common_denominator": baseline_common_den,
        "baseline_overlattice_index": baseline_index,
        "optimized_column_common_denominator": search_common_den,
        "optimized_overlattice_index": search_index,
        "optimized_index_over_baseline_index": search_index / baseline_index,
        "per_column_results": per_column,
        "diagonal_subfamily": diagonal,
        "right_inverse_identity": "P*R_search = I_9 (exact)",
        "classification": "EXACT_CERTIFICATE for finite search; not global minimum",
        "global_minimality": "OPEN",
        "geometric_canonicity": "OPEN",
    }


def main():
    result = audit()
    print("T345 RATIONAL SECTION PARAMETER SEARCH")
    for key, value in result.items():
        print(f"{key}={value}")
    print("PASS")


if __name__ == "__main__":
    main()

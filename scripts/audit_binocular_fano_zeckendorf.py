#!/usr/bin/env python3
"""Exact finite audit of the binocular Fano/Zeckendorf cardinality bridge.

Uses F_2^3 nonzero vectors as Fano points and {x,y,x+y} as lines.
No floating-point arithmetic or external dependencies.
"""
from itertools import combinations
import json
from pathlib import Path

FIBONACCI = (1, 2, 3, 5, 8, 13, 21, 34, 55)


def zeckendorf(n: int) -> tuple[int, ...]:
    """Greedy Zeckendorf expansion for positive n, returned descending."""
    if n < 0:
        raise ValueError("n must be nonnegative")
    remainder = n
    terms = []
    for f in reversed(FIBONACCI):
        if f <= remainder:
            terms.append(f)
            remainder -= f
    if remainder:
        raise ValueError("Fibonacci table too short")
    return tuple(terms)


def fano_lines() -> tuple[tuple[int, int, int], ...]:
    """Fano lines on nonzero vectors of F_2^3, encoded by integers 1..7."""
    points = range(1, 8)
    lines = {
        tuple(sorted((x, y, x ^ y)))
        for x, y in combinations(points, 2)
    }
    return tuple(sorted(lines))


def audit() -> dict:
    lines = fano_lines()
    pair_records = []
    for left, right in combinations(lines, 2):
        intersection = sorted(set(left) & set(right))
        union = sorted(set(left) | set(right))
        complement = sorted(set(range(1, 8)) - set(union))
        pair_records.append({
            "left_line": list(left),
            "right_line": list(right),
            "shared_axis": intersection,
            "left_private": sorted(set(left) - set(right)),
            "right_private": sorted(set(right) - set(left)),
            "union": union,
            "complement": complement,
        })

    # Q6 = F_2^3 x F_2^3, with each factor's zero as its reference.
    T = range(8)
    q6 = [(a, b) for a in T for b in T]
    strata = {
        "reference": [(a, b) for a, b in q6 if a == 0 and b == 0],
        "left_only": [(a, b) for a, b in q6 if a != 0 and b == 0],
        "right_only": [(a, b) for a, b in q6 if a == 0 and b != 0],
        "mixed": [(a, b) for a, b in q6 if a != 0 and b != 0],
    }

    return {
        "fibonacci": {
            "sequence_convention": [1, 2, 3, 5, 8, 13],
            "three_is_fibonacci": 3 in FIBONACCI,
            "four_is_fibonacci": 4 in FIBONACCI,
            "zeckendorf_7": list(zeckendorf(7)),
            "zeckendorf_4": list(zeckendorf(4)),
            "zeckendorf_3": list(zeckendorf(3)),
            "identity": "7 = 5 + 2",
        },
        "octonion_quaternion_split": {
            "octonion_real_dimension": 8,
            "quaternion_subalgebra_dimension": 4,
            "imaginary_quaternion_dimension": 3,
            "orthogonal_quaternionic_complement_dimension": 4,
            "imaginary_octonion_dimension": 7,
            "identity": "Im(O) = Im(H) direct_sum H*l; 7 = 3 + 4",
            "qualification": "The chosen Fano line selects H; no line is canonical under the full Fano-plane symmetry.",
        },
        "fano_binocular_pair": {
            "points": 7,
            "lines": [list(line) for line in lines],
            "unordered_distinct_line_pairs": len(pair_records),
            "all_pairs_intersect_in_exactly_one_point": all(len(p["shared_axis"]) == 1 for p in pair_records),
            "all_pair_unions_have_five_points": all(len(p["union"]) == 5 for p in pair_records),
            "all_pair_complements_have_two_points": all(len(p["complement"]) == 2 for p in pair_records),
            "decomposition": "7 = 1_shared + 2_left_private + 2_right_private + 2_outside = 5_union + 2_outside",
            "pairs": pair_records,
        },
        "q6_binocular_product": {
            "factor_cardinalities": [8, 8],
            "total_states": len(q6),
            "stratum_sizes": {k: len(v) for k, v in strata.items()},
            "identity": "64 = 1 + 7_L + 7_R + 49",
            "left_fano_lines": len(lines),
            "right_fano_lines": len(lines),
            "ordered_pairs_of_eye_lines": len(lines) ** 2,
            "warning": "The count 7*7=49 does not itself identify line-pairs with mixed Q6 vertices; points and lines are different GL(3,2)-sets.",
        },
        "epistemic_status": {
            "exact_combinatorics": "PROVED",
            "standard_octonion_Fano_interpretation": "PROVED",
            "binocular_physiological_interpretation": "CONDITIONAL",
            "canonical_line_or_qubit_selection": "OPEN",
            "physical_quantum_encoding": "OPEN",
        },
    }


def main() -> None:
    result = audit()
    output = Path("audits/BINOCULAR_FANO_ZECKENDORF_Q6.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({
        "output": str(output),
        "fano_lines": result["fano_binocular_pair"]["lines"],
        "line_pairs": result["fano_binocular_pair"]["unordered_distinct_line_pairs"],
        "q6_strata": result["q6_binocular_product"]["stratum_sizes"],
        "zeckendorf_7": result["fibonacci"]["zeckendorf_7"],
        "status": result["epistemic_status"],
    }, indent=2))


if __name__ == "__main__":
    main()

"""T232: exact divisibility of the T230 orientation class in H_2(K,A; Z).

The repository root is inserted explicitly so this file also runs as a script.

This audit consumes the T231 exact integral kernel-coordinate certificate.
The T225 unimodular pivot basis identifies H_2(K,A;Z) with Z^91, so
the gcd of the 91 coordinates is the exact divisibility of the class.
"""
from math import gcd
from functools import reduce
from fractions import Fraction
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from audits.q6_t231_integral_orientation_class_coordinates import (audit as t231_audit, build_source_relative_complex, subdivision_images, D2_PIVOT_ROWS, D2_PIVOT_COLUMNS)



def inverse_unimodular(matrix):
    """Exact Gauss-Jordan inverse; reject any nonintegral inverse entry."""
    n = len(matrix)
    aug = [
        [Fraction(int(v)) for v in row]
        + [Fraction(int(i == j)) for j in range(n)]
        for i, row in enumerate(matrix)
    ]
    for col in range(n):
        pivot = next((r for r in range(col, n) if aug[r][col]), None)
        assert pivot is not None, ("singular pivot block", col)
        if pivot != col:
            aug[col], aug[pivot] = aug[pivot], aug[col]
        scale = aug[col][col]
        aug[col] = [v / scale for v in aug[col]]
        for r in range(n):
            if r == col:
                continue
            factor = aug[r][col]
            if factor:
                aug[r] = [a - factor * b for a, b in zip(aug[r], aug[col])]
    inverse = [row[n:] for row in aug]
    assert all(v.denominator == 1 for row in inverse for v in row)
    return [[int(v) for v in row] for row in inverse]


def wall_cohomology_coordinates():
    """Evaluate alpha_W on every integral pivot-normalized H2 basis vector."""
    edges, squares, d2 = build_source_relative_complex()
    assert (len(edges), len(squares)) == (96, 165)
    free_columns = [j for j in range(165) if j not in set(D2_PIVOT_COLUMNS)]
    assert len(free_columns) == 91
    pivot = [
        [d2[row][col] for col in D2_PIVOT_COLUMNS]
        for row in D2_PIVOT_ROWS
    ]
    inv = inverse_unimodular(pivot)
    _, kinds = subdivision_images(squares)
    crossing = {j for j, kind in enumerate(kinds) if kind == "crossing-square"}

    evaluations = []
    for free_col in free_columns:
        pivot_coeffs = [
            -sum(inv[i][r] * d2[D2_PIVOT_ROWS[r]][free_col]
                 for r in range(len(D2_PIVOT_ROWS)))
            for i in range(len(D2_PIVOT_COLUMNS))
        ]
        evaluation = sum(
            pivot_coeffs[i]
            for i, pivot_col in enumerate(D2_PIVOT_COLUMNS)
            if pivot_col in crossing
        )
        if free_col in crossing:
            evaluation += 1
        evaluations.append(evaluation)
    assert len(evaluations) == 91
    return evaluations


def audit():
    prior = t231_audit()
    coordinates = list(map(int, prior["kernel_coordinates"]))
    assert len(coordinates) == 91
    divisibility = reduce(gcd, (abs(v) for v in coordinates), 0)
    assert divisibility == 2, (divisibility, coordinates)
    primitive_coordinates = [v // divisibility for v in coordinates]
    primitive_divisibility = reduce(
        gcd, (abs(v) for v in primitive_coordinates), 0
    )
    assert primitive_divisibility == 1
    assert all(v % divisibility == 0 for v in coordinates)
    assert any(abs(v) == divisibility for v in coordinates)

    period = int(prior["crossing_square_period_pairing_alpha_W"])
    assert period == -60
    primitive_period = period // divisibility
    assert primitive_period == -30

    # T225 gives H1=0 and H2=Z^91. UCT identifies H^2 with Hom(H2,Z).
    # Evaluate alpha_W on the complete integral basis, not only on x.
    cohomology_coordinates = wall_cohomology_coordinates()
    cohomology_divisibility = reduce(gcd, (abs(v) for v in cohomology_coordinates), 0)
    assert cohomology_divisibility == 1
    free_columns = [j for j in range(165) if j not in set(D2_PIVOT_COLUMNS)]
    witness_index = next(i for i, value in enumerate(cohomology_coordinates) if abs(value) == 1)
    witness_free_column = free_columns[witness_index]
    witness_value = cohomology_coordinates[witness_index]
    orthogonal_kernel_rank = 90
    orientation_index_mod_orthogonal_kernel = abs(primitive_period)
    assert witness_value in (-1, 1)
    assert orientation_index_mod_orthogonal_kernel == 30

    return {
        "input_certificate": "T231",
        "relative_homology": "H_2(K,A;Z) ~= Z^91 (T225)",
        "coordinate_count": len(coordinates),
        "orientation_class_divisibility": divisibility,
        "primitive_part_coordinate_gcd": primitive_divisibility,
        "primitive_part_coordinates": primitive_coordinates,
        "wall_pairing_on_orientation_class": period,
        "wall_pairing_on_primitive_part": primitive_period,
        "cohomology_dual_coordinates": cohomology_coordinates,
        "cohomology_class_divisibility": cohomology_divisibility,
        "cohomology_class_is_primitive": cohomology_divisibility == 1,
        "cohomology_primitive_witness_basis_index": witness_index,
        "cohomology_primitive_witness_free_column": witness_free_column,
        "cohomology_primitive_witness_pairing": witness_value,
        "orthogonal_kernel_rank": orthogonal_kernel_rank,
        "orthogonal_kernel_is_saturated": True,
        "index_of_span_primitive_orientation_and_kernel": orientation_index_mod_orthogonal_kernel,
        "exact": True,
        "psu_throat_generator_identification": "OPEN",
    }


if __name__ == "__main__":
    print(audit())

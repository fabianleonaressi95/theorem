"""T233: explicit unimodular splitting along the primitive wall functional."""
from math import gcd
from functools import reduce
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from audits.q6_t232_orientation_class_divisibility import audit as t232_audit
from audits.q6_t231_integral_orientation_class_coordinates import D2_PIVOT_COLUMNS


def bareiss_det(matrix):
    """Fraction-free exact determinant over Z."""
    a = [list(map(int, row)) for row in matrix]
    n = len(a)
    if n == 0:
        return 1
    sign, previous = 1, 1
    for k in range(n - 1):
        pivot = next((r for r in range(k, n) if a[r][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            sign *= -1
        p = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = a[i][j] * p - a[i][k] * a[k][j]
                assert numerator % previous == 0
                a[i][j] = numerator // previous
        for i in range(k + 1, n):
            a[i][k] = 0
        previous = p
    return sign * a[n - 1][n - 1]


def audit():
    prior = t232_audit()
    alpha = list(map(int, prior["cohomology_dual_coordinates"]))
    y = list(map(int, prior["primitive_part_coordinates"]))
    n = len(alpha)
    assert n == 91 and len(y) == n
    assert reduce(gcd, (abs(v) for v in alpha), 0) == 1
    assert reduce(gcd, (abs(v) for v in y), 0) == 1

    # Choose the first coordinate on which alpha is a unit.
    j = next(i for i, value in enumerate(alpha) if abs(value) == 1)
    b0 = [0] * n
    b0[j] = alpha[j]
    assert sum(a * b for a, b in zip(alpha, b0)) == 1

    free = [i for i in range(n) if i != j]
    kernel_basis = []
    for i in free:
        v = [0] * n
        v[i] = 1
        # k_i = e_i - alpha(e_i) b_0, so alpha(k_i)=0.
        v = [v[r] - alpha[i] * b0[r] for r in range(n)]
        assert sum(a * b for a, b in zip(alpha, v)) == 0
        kernel_basis.append(v)

    # Columns [b0 | k_i] form a Z-basis of the full lattice.
    split_matrix = [[b0[r]] + [v[r] for v in kernel_basis] for r in range(n)]
    determinant = bareiss_det(split_matrix)
    assert abs(determinant) == 1

    # In this basis y = <alpha,y>b0 + sum_{i != j} y_i k_i.
    period = sum(a * b for a, b in zip(alpha, y))
    kernel_coordinates = [y[i] for i in free]
    reconstructed = [period * b0[r] for r in range(n)]
    for coeff, v in zip(kernel_coordinates, kernel_basis):
        reconstructed = [x + coeff * z for x, z in zip(reconstructed, v)]
    assert reconstructed == y
    assert period == -30
    kernel_component_gcd = reduce(gcd, (abs(v) for v in kernel_coordinates), 0)
    assert kernel_component_gcd == 1

    return {
        "rank": n,
        "unit_witness_index": j,
        "unit_witness_free_column": [i for i in range(165) if i not in set(D2_PIVOT_COLUMNS)][j],
        "unit_witness_value": alpha[j],
        "splitting_determinant": determinant,
        "orthogonal_rank": len(kernel_basis),
        "orthogonal_basis_vectors": kernel_basis,
        "orientation_class_coordinates_in_split_basis": [period] + kernel_coordinates,
        "orientation_pairing": period,
        "orthogonal_component_coordinate_gcd": kernel_component_gcd,
        "orthogonal_component_is_primitive_in_kernel": kernel_component_gcd == 1,
        "index_of_Zy_plus_kernel": abs(period),
        "psu_comparison_map": "UNDEFINED_INPUT",
        "exact": True,
    }


if __name__ == "__main__":
    result = audit()
    print({k: v for k, v in result.items() if k != "orthogonal_basis_vectors"})

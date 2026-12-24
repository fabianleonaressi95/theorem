#!/usr/bin/env python3
"""T381 exact Fano-Singer reduction of the T380 axial torsion mode."""
from fractions import Fraction


N = 7
D = (0, 1, 3)


def zero_matrix(n, m):
    return [[0 for _ in range(m)] for _ in range(n)]


def identity(n):
    a = zero_matrix(n, n)
    for i in range(n):
        a[i][i] = 1
    return a


def transpose(a):
    return [list(row) for row in zip(*a)]


def matmul(a, b):
    bt = transpose(b)
    return [[sum(x * y for x, y in zip(row, col)) for col in bt] for row in a]


def matvec(a, x):
    return [sum(v * w for v, w in zip(row, x)) for row in a]


def matrix_add(a, b):
    return [[x + y for x, y in zip(ra, rb)] for ra, rb in zip(a, b)]


def matrix_scale(c, a):
    return [[c * x for x in row] for row in a]


def fano_incidence():
    return [[int((j - k) % N in D) for j in range(N)] for k in range(N)]


def singer_shift():
    # (R x)_i = x_(i-1), indices modulo 7.
    r = zero_matrix(N, N)
    for i in range(N):
        r[i][(i - 1) % N] = 1
    return r


def audit(epsilon=Fraction(3, 5)):
    m = fano_incidence()
    mt = transpose(m)
    r = singer_shift()
    one = [1] * N
    eye = identity(N)
    all_ones = [[1] * N for _ in range(N)]
    expected_gram = matrix_add(matrix_scale(2, eye), all_ones)

    assert all(sum(row) == 3 for row in m)
    assert all(sum(row) == 3 for row in mt)
    assert matmul(m, mt) == expected_gram
    assert matmul(mt, m) == expected_gram
    assert matmul(m, r) == matmul(r, m)
    r7 = identity(N)
    for _ in range(7):
        r7 = matmul(r7, r)
    assert r7 == eye

    t_plus = [epsilon / 7] * N
    t_minus = [-epsilon / 7] * N
    mt_plus = matvec(m, t_plus)
    mt_minus = matvec(m, t_minus)
    assert mt_plus == [3 * epsilon / 7] * N
    assert mt_minus == [-3 * epsilon / 7] * N
    assert matvec(m, [t_plus[i] + t_minus[i] for i in range(N)]) == [0] * N

    # Exact spectral checks on the trivial and sum-zero subspaces.
    assert matvec(expected_gram, one) == [9] * N
    sum_zero = [1, -1, 0, 0, 0, 0, 0]
    assert sum(sum_zero) == 0
    assert matvec(expected_gram, sum_zero) == [2 * x for x in sum_zero]

    return {
        "certificate": "T381_FANO_SINGER_TORSION_REDUCTION",
        "epsilon": str(epsilon),
        "fano_row_degree": 3,
        "fano_column_degree": 3,
        "MMt_equals_MtM_equals_2I_plus_J": True,
        "singer_order": 7,
        "fano_incidence_commutes_with_singer": True,
        "north_cap_after_fano": str(mt_plus[0]),
        "south_cap_after_fano": str(mt_minus[0]),
        "uniform_mode_eigenvalue_of_MtM": 9,
        "sum_zero_mode_eigenvalue_of_MtM": 2,
        "singular_values_multiplicities": {"3": 1, "sqrt(2)": 6},
        "north_south_total_after_fano": "0",
        "ordinary_hodge_laplacian_change_from_T380_only": "0",
        "bochner_with_nontrivial_metric_contorsion": "OPEN",
        "exact_arithmetic": True,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))
    print("T381 Fano-Singer torsion reduction: PASS (exact integer/rational core)")

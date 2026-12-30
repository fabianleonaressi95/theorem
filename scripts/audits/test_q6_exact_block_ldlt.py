import sympy as sp
from q6_exact_block_ldlt import exact_block_ldlt_inertia


def check(matrix, expected):
    result = exact_block_ldlt_inertia(sp.SparseMatrix(matrix), progress_interval=0)
    assert (result["positive"], result["negative"], result["zero"]) == expected
    assert result["factorization_identity_verified_exactly"] is True
    return result


def test_scalar_and_zero_pivots():
    check([[sp.Rational(3, 2), 0], [0, -sp.Rational(5, 7)]], (1, 1, 0))
    check([[1, 0, 0], [0, 0, 0], [0, 0, -2]], (1, 1, 1))


def test_required_two_by_two_pivot():
    result = check([[0, 1], [1, 0]], (1, 1, 0))
    assert 2 in result["block_sizes"]


def test_mixed_exact_rational_matrix():
    check([[sp.Rational(1, 3), 1, 0],
           [1, sp.Rational(2, 5), 1],
           [0, 1, -sp.Rational(7, 4)]], (1, 2, 0))


if __name__ == "__main__":
    test_scalar_and_zero_pivots()
    test_required_two_by_two_pivot()
    test_mixed_exact_rational_matrix()
    print("PASS: exact rational 1x1/2x2 LDLT unit tests")

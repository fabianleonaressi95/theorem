#!/usr/bin/env python3
"""Exact parity diagnostic for candidate operators on the B7/Q6 complexes.

This script does NOT define a Cartan torsion operator. It verifies the
representation-theoretic block rules that any geometrically derived operator
must satisfy once its exchange covariance has been established.
"""
import sympy as sp
from q6_b7_hodge_lefschetz import bipyramid_swap


def projectors(j):
    eye = sp.eye(j.rows)
    p_plus = (eye + j) / 2
    p_minus = (eye - j) / 2
    assert p_plus*p_plus == p_plus
    assert p_minus*p_minus == p_minus
    assert p_plus*p_minus == sp.zeros(j.rows)
    assert p_plus + p_minus == eye
    return p_plus, p_minus


def parity_components(k, j):
    """Split K into J-even and J-odd conjugation components."""
    k_even = (k + j*k*j) / 2
    k_odd = (k - j*k*j) / 2
    assert k == k_even + k_odd
    assert j*k_even*j == k_even
    assert j*k_odd*j == -k_odd
    return k_even, k_odd


def block(k, p_left, p_right):
    return p_left*k*p_right


def audit_bipyramid_parity():
    _, j1, j2 = bipyramid_swap()
    results = []
    for degree, j, expected_dims in (
        (1, j1, (14, 7)),
        (2, j2, (7, 7)),
    ):
        pp, pm = projectors(j)
        dims = (pp.rank(), pm.rank())
        assert dims == expected_dims

        # A rational generic matrix is decomposed by conjugation parity.
        k = sp.Matrix(j.rows, j.cols,
                     lambda r, c: sp.Rational((r + 2)*(c + 1) + (r == c), 7))
        ke, ko = parity_components(k, j)

        # J-even operators preserve the two parity spaces.
        assert block(ke, pp, pm) == sp.zeros(j.rows)
        assert block(ke, pm, pp) == sp.zeros(j.rows)

        # J-odd operators exchange the two parity spaces.
        assert block(ko, pp, pp) == sp.zeros(j.rows)
        assert block(ko, pm, pm) == sp.zeros(j.rows)

        # The decomposition is unique under the involution.
        assert parity_components(ke, j) == (ke, sp.zeros(j.rows))
        assert parity_components(ko, j) == (sp.zeros(j.rows), ko)
        results.append({
            "degree": degree,
            "cochain_parity_dimensions": dims,
            "even_operator_off_diagonal_blocks_zero": True,
            "odd_operator_diagonal_blocks_zero": True,
            "generic_operator_decomposition_exact": True,
        })
    return results


def audit_general_selection_rule():
    # Verify the algebraic selection rule on a minimal 1+1 representation.
    j = sp.diag(1, -1)
    pp, pm = projectors(j)
    k = sp.Matrix([[2, 3], [5, 7]])
    ke, ko = parity_components(k, j)
    assert ke == sp.diag(2, 7)
    assert ko == sp.Matrix([[0, 3], [5, 0]])
    assert pp*ke*pm == sp.zeros(2)
    assert pm*ke*pp == sp.zeros(2)
    assert pp*ko*pp == sp.zeros(2)
    assert pm*ko*pm == sp.zeros(2)
    return {
        "even_part": "preserves + and - sectors",
        "odd_part": "exchanges + and - sectors",
        "selection_rule": "exact",
    }


def main():
    print("B7 parity audit:", audit_bipyramid_parity())
    print("General selection rule:", audit_general_selection_rule())
    print("STATUS: all exact parity assertions passed")
    print("LIMIT: no geometric Cartan torsion operator has been instantiated")


if __name__ == "__main__":
    main()

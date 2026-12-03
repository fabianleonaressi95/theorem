"""Exact comparison of the q=5 DH Q6 operator with the q=7 kappa7 operator.

The six direction labels and the q=7 Galois carrier are equivalent as
regular C6 representations. The weighted operators are NOT jointly
intertwined: the q=5 direction compression is C6-central, while M_kappa7
is odd under the antipodal involution and is not C6-invariant.
"""
from __future__ import annotations
import sympy as sp

from audits.vesica_eisenstein_c6_kappa7_bridge import (
    I6, M as M_KAPPA7, sigma, one, mul, power,
)

P = sp.zeros(6)
for j in range(6):
    P[(j + 1) % 6, j] = 1

A_DIR = sp.eye(6) / 5 + sp.ones(6, 6) * sp.Rational(2, 15)
S = sigma**3


def normal_basis_intertwiner():
    """Find a deterministic cyclic vector and its exact C6 intertwiner."""
    # The regular C6 module has cyclic vectors. Search a fixed finite set
    # in lexicographic order; no numerical fitting or eigenvector choices.
    import itertools
    for coeffs in itertools.product((-1, 0, 1), repeat=6):
        if not any(coeffs):
            continue
        v = sp.Matrix(coeffs)
        cols = [sigma**j * v for j in range(6)]
        X = sp.Matrix.hstack(*cols)
        det = sp.factor(X.det())
        if det != 0:
            assert X * P == sigma * X
            return v, X, det
    raise ArithmeticError("failed to find a cyclic vector in the bounded search")


def audit():
    v, X, det_X = normal_basis_intertwiner()
    # q=5 direction compression is central for the six-cycle.
    assert P * A_DIR == A_DIR * P
    # The q=7 field representation is regular C6, but multiplication by
    # kappa7 is a covariant odd operator, not a C6-invariant operator.
    commutator = sigma * M_KAPPA7 - M_KAPPA7 * sigma
    assert commutator != sp.zeros(6)
    assert S * M_KAPPA7 * S == -M_KAPPA7
    assert M_KAPPA7.T * (
        # exact trace Gram from the source audit
        sp.Matrix([
            [6,-2,10,0,0,0],[-2,10,-8,0,0,0],[10,-8,26,0,0,0],
            [0,0,0,18,-6,30],[0,0,0,-6,30,-24],[0,0,0,30,-24,78]
        ])
    ) == (
        sp.Matrix([
            [6,-2,10,0,0,0],[-2,10,-8,0,0,0],[10,-8,26,0,0,0],
            [0,0,0,18,-6,30],[0,0,0,-6,30,-24],[0,0,0,30,-24,78]
        ]) * M_KAPPA7
    )
    # Similarity preserves characteristic polynomial: the two weighted
    # operators cannot be directly similar (nor jointly C6-intertwined).
    x = sp.Symbol("x")
    char_A = sp.factor(A_DIR.charpoly(x).as_expr())
    char_M = sp.factor(M_KAPPA7.charpoly(x).as_expr())
    assert char_A == (sp.Symbol("x") - 1) * (sp.Symbol("x") - sp.Rational(1,5))**5
    assert char_M == sp.Symbol("x")**6 - 249*sp.Symbol("x")**4 + 171*sp.Symbol("x")**2 - 27
    assert char_A != char_M
    return {
        "normal_basis_vector": tuple(v),
        "intertwiner_determinant": det_X,
        "C6_representation_intertwiner_exact": bool(X * P == sigma * X),
        "q5_direction_operator_commutes_with_C6": bool(P*A_DIR == A_DIR*P),
        "q7_kappa_operator_commutes_with_C6": bool(commutator == sp.zeros(6)),
        "q7_antipodal_oddness_exact": bool(S*M_KAPPA7*S == -M_KAPPA7),
        "q5_direction_charpoly": char_A,
        "q7_kappa_charpoly": char_M,
        "direct_weighted_operator_similarity": False,
        "joint_C6_and_weighted_operator_intertwiner": False,
        "interpretation": "same C6 carrier representation; distinct operator covariance types",
    }


if __name__ == "__main__":
    for key, value in audit().items():
        print(f"{key}: {value}")

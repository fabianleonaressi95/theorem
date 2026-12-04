import sympy as sp

from audits.audit_kathara_rotating_field import (
    B, B_reverse, expected, expected_reverse, q90, T, R_m45, R_m90,
)


def test_kathara_similarity_and_spin_lift():
    assert sp.simplify(T - sp.sqrt(2) * R_m45) == sp.zeros(2)
    assert T.T * T == 2 * sp.eye(2)
    assert T**2 == 2 * R_m90
    assert sp.simplify(q90[0] - sp.sqrt(2)/2) == 0
    assert sp.simplify(q90[1] + sp.sqrt(2)/2) == 0


def test_balanced_three_phase_rotating_field_and_reversal():
    assert all(sp.trigsimp(x) == 0 for x in B - expected)
    assert all(sp.trigsimp(x) == 0 for x in B_reverse - expected_reverse)

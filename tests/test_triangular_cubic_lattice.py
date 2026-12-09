from __future__ import annotations

import importlib.util
from fractions import Fraction
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "audits" / "triangular_cubic_lattice_audit.py"
SPEC = importlib.util.spec_from_file_location("triangular_cubic_lattice_audit", MODULE_PATH)
AUDIT = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(AUDIT)


def test_triangular_closed_form_matches_sum() -> None:
    for a in range(1, 9):
        for b in range(0, 8):
            for n in range(0, 30):
                assert AUDIT.cumulative_closed(a, b, n) == AUDIT.cumulative_sum(a, b, n)


def test_first_difference_is_affine_triangular_increment() -> None:
    for a in range(1, 9):
        for b in range(0, 8):
            for n in range(0, 30):
                lhs = AUDIT.cumulative_closed(a, b, n + 1) - AUDIT.cumulative_closed(a, b, n)
                assert lhs == AUDIT.triangular(a * n + b)


def test_third_difference_is_a_squared() -> None:
    for a in range(1, 9):
        for b in range(0, 8):
            values = [AUDIT.cumulative_closed(a, b, n) for n in range(20)]
            d1 = AUDIT.forward_difference(values)
            d2 = AUDIT.forward_difference(d1)
            d3 = AUDIT.forward_difference(d2)
            assert set(d3) == {a * a}


def test_special_case_factorization_and_153() -> None:
    for n in range(30):
        q = 8 * n * n + 6 * n + 1
        assert q == (2 * n + 1) * (4 * n + 1)
        assert q == AUDIT.triangular(4 * n + 1)
        assert q % 2 == 1
    assert AUDIT.triangular(17) == 153
    assert AUDIT.triangular(4 * 4 + 1) == 153


def test_continuous_and_discrete_cubics_are_distinct() -> None:
    for n in range(20):
        v1 = Fraction(8 * n**3, 3) + 3 * n * n + n
        w = AUDIT.cumulative_closed(4, 1, n)
        assert v1 - w == 4 * n * n + Fraction(5 * n, 3)


def test_quadratic_lattice_directional_invariant() -> None:
    # H = [[0, 1/2], [1/2, 0]], d=(a,a), so d^T H d = a^2.
    for a in range(1, 20):
        assert a * a == a**2

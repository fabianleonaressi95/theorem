"""Tests for the exact symbolic Case-3 kernel block-norm chart."""

import sympy as sp

from scripts import audit_vesica_jitterbug_case3_exact_kernel_sample as exact
from scripts.audit_vesica_jitterbug_case3_symbolic_kernel import (
    symbolic_phase_cycle_matrix,
    symbolic_rank15_block_norm_equations,
)


def test_symbolic_kernel_returns_seven_exact_block_norm_equations():
    signs = (-1, 1, -1, 1, -1, 1, -1, 1)
    result = symbolic_rank15_block_norm_equations(signs)
    assert result["status"] == "EXACT_SYMBOLIC_RANK15_CHART"
    assert result["rank"] == 15
    assert result["kernel_dimension"] == 1
    assert len(result["equations"]) == 7
    assert all("cleared_numerator" in equation for equation in result["equations"])
    chart = result["rank15_chart"]
    assert len(chart["minor_columns_zero_based"]) == 15
    assert chart["free_column_zero_based"] not in chart["minor_columns_zero_based"]
    assert chart["minor_numerator"] != "0"
    assert "minor_numerator" in chart["validity_condition"]
    assert "minor_denominator" in chart["validity_condition"]
    assert all("validity_condition" in equation for equation in result["equations"])
    assert "another maximal minor" in chart["interpretation"]


def test_symbolic_matrix_specializes_to_independent_exact_builder():
    # Cross-check the symbolic construction against the established exact
    # algebraic-field builder at a rational point (not a floating sample).
    s_c, s_d = sp.Rational(1, 2), sp.Rational(1, 3)
    signs = (-1, 1, -1, 1, -1, 1, -1, 1)
    symbolic = symbolic_phase_cycle_matrix(s_c, s_d, signs)
    exact_matrix = exact.exact_phase_cycle_matrix(s_c, s_d, signs)
    assert symbolic.shape == exact_matrix.shape == (15, 16)
    assert all(
        sp.simplify(symbolic[i, j] - exact_matrix[i, j]) == 0
        for i in range(15)
        for j in range(16)
    )


def test_symbolic_matrix_rejects_invalid_chirality():
    import pytest

    with pytest.raises(ValueError):
        symbolic_phase_cycle_matrix(sp.Symbol("s_C"), sp.Symbol("s_D"), (1,) * 7)

"""Tests for the exact symbolic Case-3 kernel block-norm chart."""
from scripts.audit_vesica_jitterbug_case3_symbolic_kernel import (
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

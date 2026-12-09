"""Tests for Case-3 kernel block-norm compatibility."""
import numpy as np
import pytest

from scripts.audit_vesica_jitterbug_case3_kernel_block_norms import (
    compatibility_screen,
    kernel_block_norms,
)
from scripts.audit_vesica_jitterbug_case3_phase_cycle_reduction import (
    build_phase_cycle_matrix,
)


def test_rank15_kernel_generator_is_null_and_scale_invariant():
    matrix, _cycles, _incident = build_phase_cycle_matrix(
        float(np.tan(0.7 / 2)), float(np.tan(1.3 / 2)),
        (-1, 1, -1, 1, 1, -1, 1, -1),
    )
    result = kernel_block_norms(matrix)
    assert result["rank"] == 15
    assert result["kernel_dimension"] == 1
    assert result["max_abs_compatibility_residual"] >= 0.0
    assert len(result["compatibility_residuals"]) == 7
    assert np.isclose(np.mean(result["normalized_block_norms_squared"]), 1.0)


def test_lower_rank_is_not_misclassified_as_one_dimensional():
    # A rank-14 matrix has a two-dimensional kernel; a single SVD vector
    # cannot decide whether that plane intersects the product of circles.
    matrix = np.zeros((15, 16), dtype=float)
    matrix[:14, :14] = np.eye(14)
    result = kernel_block_norms(matrix)
    assert result["rank"] == 14
    assert result["kernel_dimension"] == 2
    assert result["compatibility_residuals"] is None
    assert result["status"] == "HIGHER_DIMENSIONAL_KERNEL_REQUIRES_CIRCLE_INTERSECTION"


def test_rejects_wrong_matrix_shape():
    with pytest.raises(ValueError):
        kernel_block_norms(np.zeros((14, 16)))


def test_screen_covers_all_chiralities_and_keeps_epistemic_limit():
    report = compatibility_screen()
    assert report["chirality_patterns"] == 256
    assert len(report["samples"]) == 4
    assert "NOT_ESTABLISHED" in report["epistemic_status"]
    assert report["samples"]["generic_0p7_1p3"]["rank_distribution"] == {"15": 256}
    assert report["samples"]["diagonal_2pi_over_3"]["rank_distribution"] == {
        "15": 160, "14": 92, "13": 2, "12": 2
    }

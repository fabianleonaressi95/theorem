"""Regression tests for the exact Case-3 algebraic kernel sample."""
import numpy as np
import sympy as sp

from scripts.audit_vesica_jitterbug_case3_exact_kernel_sample import (
    exact_kernel_block_norms,
    exact_phase_cycle_matrix,
)
from scripts.audit_vesica_jitterbug_case3_phase_cycle_reduction import (
    build_phase_cycle_matrix,
)


def test_exact_matrix_matches_float_phase_cycle_matrix_at_rational_sample():
    chirality = (-1, 1, -1, 1, 1, -1, 1, -1)
    exact = exact_phase_cycle_matrix(sp.Rational(1, 2), sp.Rational(1, 3), chirality)
    numeric, _cycles, _incident = build_phase_cycle_matrix(
        0.5, 1.0 / 3.0, chirality
    )
    assert np.allclose(np.asarray(exact.evalf(), dtype=float), numeric, atol=2e-14)


def test_exact_algebraic_kernel_rejects_one_sampled_pattern_without_svd():
    chirality = (-1, 1, -1, 1, 1, -1, 1, -1)
    exact = exact_phase_cycle_matrix(sp.Rational(1, 2), sp.Rational(1, 3), chirality)
    result = exact_kernel_block_norms(exact)
    assert result == {
        "rank": 15,
        "kernel_dimension": 1,
        "equal_nonzero_block_norms": False,
    }

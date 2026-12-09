"""Regression tests for the intrinsic Q6 FEEC generalized spectrum."""
import numpy as np

from scripts.audit_q6_feec_spectral_refinement import generalized_hodge1_spectrum


def test_coarse_q6_hodge1_has_no_numerical_harmonic_mode():
    result = generalized_hodge1_spectrum(1, k=6)
    assert result["smallest_eigenvalue_positive"], result
    assert result["max_relative_residual"] < 1e-7, result


def test_first_refined_q6_hodge1_spectrum_is_resolved():
    result = generalized_hodge1_spectrum(2, k=6)
    assert result["smallest_eigenvalue_positive"], result
    assert result["max_relative_residual"] < 1e-7, result
    assert len(result["eigenvalues"]) == 6

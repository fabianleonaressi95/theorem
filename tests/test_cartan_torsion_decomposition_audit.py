"""Regression tests for the mixed-frame Cartan torsion decomposition audit.

Verifies the identities used in
research/Q6_CARTAN_T_BPERP_DERIVATION.md (issue #400): the d theta^m and
d E^i decompositions, the Ehresmann-curvature formula, the adapted-frame
commutators, and the phi-only character of the internal torsion.
"""
import numpy as np

from audits.cartan_torsion_decomposition_audit import run_audit

TOL = 5e-8


def test_dtheta_and_dEi_decomposition_base_only_e():
    out = run_audit(nb=2, nf=2, n_points=2, seed=1, e_ydep=False)
    r = out["residuals"]
    assert r["F_formula_vs_numeric"] < TOL
    assert r["commutator_decomposition"] < TOL
    assert r["commutator_hw_Q_vs_delta_nA"] < TOL
    assert r["dtheta_mixed_G_norm"] < TOL  # G must vanish for e(x) only
    assert r["dtheta_decomposition"] < TOL
    assert r["dEi_decomposition"] < TOL
    assert r["internal_torsion_eA_independence"] == 0.0


def test_decomposition_with_fibre_dependent_e():
    out = run_audit(nb=2, nf=2, n_points=2, seed=2, e_ydep=True)
    r = out["residuals"]
    assert r["dtheta_mixed_G_norm"] > 1e-3  # correction is genuinely present
    assert r["dtheta_mixed_G_vs_pred"] < TOL
    assert r["dtheta_decomposition"] < TOL
    assert r["dEi_decomposition"] < TOL
    assert r["commutator_hw_Q_vs_delta_nA"] < TOL
    assert r["internal_torsion_eA_independence"] == 0.0


def test_larger_base_dimension():
    out = run_audit(nb=3, nf=2, n_points=1, seed=3, e_ydep=True)
    r = out["residuals"]
    assert r["F_formula_vs_numeric"] < 1e-8
    assert r["dtheta_decomposition"] < TOL
    assert r["dEi_decomposition"] < TOL
    assert r["internal_torsion_eA_independence"] == 0.0


def test_internal_torsion_gl_covariance():
    from audits.cartan_torsion_decomposition_audit import (
        internal_torsion_gl_covariance)
    out = internal_torsion_gl_covariance(nb=2, nf=2, seed=3)
    assert out["gl_vector_residual"] < 1e-6
    assert out["volume_ratio_minus_detG"] < 1e-9

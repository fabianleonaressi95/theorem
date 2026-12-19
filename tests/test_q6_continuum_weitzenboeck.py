import numpy as np

from src.q6_continuum_weitzenboeck import (
    curvature, lhs_exterior_codifferential, pointwise_residual,
    refinement_report, rhs_rough_plus_curvature,
)


def test_curvature_is_nonzero_and_so3_antisymmetric():
    x = np.array([0.31,0.37,0.43,0.29,0.61,0.53])
    om = curvature(x, 0, 1, 1e-4)
    assert np.linalg.norm(om) > 1e-4
    assert np.linalg.norm(om + om.T) < 1e-10


def test_independent_sides_are_finite_and_nontrivial():
    x = np.array([0.31,0.37,0.43,0.29,0.61,0.53])
    lhs = lhs_exterior_codifferential(x, 0.73/32, 1/32)
    rhs = rhs_rough_plus_curvature(x, 0.73/32, 1/32)
    assert lhs.shape == rhs.shape == (6,3)
    assert np.all(np.isfinite(lhs)) and np.all(np.isfinite(rhs))
    assert np.linalg.norm(lhs) > 1e-3
    assert np.linalg.norm(rhs) > 1e-3


def test_residual_decreases_under_refinement():
    x = np.array([0.31,0.37,0.43,0.29,0.61,0.53])
    coarse = pointwise_residual(x, 1/8)["absolute_residual"]
    fine = pointwise_residual(x, 1/32)["absolute_residual"]
    assert fine < coarse


def test_report_records_scope_and_epistemic_limits():
    report = refinement_report(levels=(8,16,32))
    assert report["status"] == "NUMERIC_6D_CONTINUUM_WEITZENBOECK_CONSISTENCY"
    assert len(report["rows"]) == 3
    assert report["curvature_component_max_norm"] > 1e-4
    assert report["rows"][-1]["absolute_residual_max"] < report["rows"][0]["absolute_residual_max"]
    assert any("not the discrete Q6" in s for s in report["epistemic_limits"])

"""Regression tests for the Q6 antipodal gauge covariance audit (T174)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.audit_q6_antipodal_gauge_covariance import run


def test_sigma_is_minus_one_on_every_edge():
    out = run(n_samples=8, seed=1)
    assert out["sigma_all_minus_one"] is True
    assert out["counts"] == {"vertices": 64, "edges": 192, "faces": 240}


def test_sigma_matches_signed_antipode_and_plaqquettes_close():
    out = run(n_samples=8, seed=2)
    assert out["sigma_equals_signed_antipode_sign"] is True
    assert out["plaquette_sigma_product_all_plus_one"] is True


def test_su2_gauge_covariance_exact():
    out = run(n_samples=16, seed=3)
    assert out["su2_unitarity_max_err"] < 1e-12
    assert out["max_plaquette_holonomy_diff"] == 0.0
    assert out["max_wilson_action_diff"] == 0.0

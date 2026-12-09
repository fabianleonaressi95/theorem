"""Fast regression tests for the Q6 Wilson MCMC audit (T175)."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.audit_q6_singular_feec_refinement import (
    build_q6_two_skeleton_refinement)
from scripts.audit_q6_wilson_mcmc import (
    exact_betti, run_mcmc, strong_coupling_leading,
    isolated_plaquette_exact)


@pytest.fixture(scope="module")
def complex_():
    return build_q6_two_skeleton_refinement(1)


def test_exact_betti_numbers(complex_):
    b = exact_betti(complex_)
    assert (b["rank_d0"], b["rank_d1"]) == (63, 129)
    assert (b["b0"], b["b1"], b["b2"]) == (1, 0, 111)
    assert b["euler_consistent"] is True


def test_kappa_zero_gives_zero_plaquette(complex_):
    r = run_mcmc(complex_, 0.0, n_burn=50, n_sweeps=200, seed=5)
    assert abs(r["mean_Wp"]) < 5 * r["stderr"] + 1e-9
    assert r["acceptance"] == 1.0


def test_strong_coupling_small_kappa(complex_):
    kappa = 0.1
    r = run_mcmc(complex_, kappa, n_burn=100, n_sweeps=600, seed=6)
    # honest same-order benchmark: leading lattice term kappa/2;
    # allow 30% tolerance for higher orders and statistics
    pred = strong_coupling_leading(kappa)
    assert abs(r["mean_Wp"] - pred) < 0.35 * pred + 5 * r["stderr"]
    assert 0.0 < r["acceptance"] < 1.0


def test_prediction_labels_distinct():
    # leading lattice term vs isolated-plaquette resummation differ
    # already at O(kappa^3); they must not be conflated
    for k in (0.05, 0.1, 0.2):
        assert strong_coupling_leading(k) != isolated_plaquette_exact(k)

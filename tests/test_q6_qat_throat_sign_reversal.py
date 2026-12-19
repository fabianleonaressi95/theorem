"""Regression tests for the Q6 throat sign-reversal audit."""
import numpy as np

from scripts.audits.q6_qat_response_operator import response_operator
from scripts.audits.q6_qat_cap_groundstate_throat import ground_state
from scripts.audits.q6_qat_throat_sign_reversal import (
    audit, spectral_response_factory,
)


def test_spectral_frechet_response_matches_reference_operator():
    evaluate = spectral_response_factory()
    _, psi = ground_state(0.25)
    for time in (0.25, 0.5, 2.0):
        expected = float(np.vdot(psi, response_operator(t=time) @ psi).real)
        assert abs(evaluate(psi, time) - expected) < 2e-10


def test_positive_throat_states_are_even_and_reverse_sign_in_time():
    result = audit()
    for row in result["results"]:
        assert row["antipodal_even_residual"] < 1e-10
        assert row["positive_at_t_0_5"]
        assert row["negative_at_t_2"]


def test_two_zero_crossings_are_resolved_for_each_scanned_coupling():
    result = audit()
    assert result["summary"]["exactly_two_crossings_per_scanned_preparation"]
    for row in result["results"]:
        roots = row["zero_crossings_in_scan"]
        assert 1.56 < roots[0] < 1.59
        assert 3.13 < roots[1] < 3.16

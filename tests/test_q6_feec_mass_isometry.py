"""Mass-matrix pullback tests for the Q6 FEEC refinement maps."""
import numpy as np
import pytest

from scripts.audit_q6_feec_mass_isometry import assemble_l2_masses, mass_isometry_audit
from scripts.audit_q6_feec_commuting_prolongation import build_commuting_prolongations


@pytest.mark.parametrize("n", [2, 3])
def test_local_assembled_masses_are_symmetric_positive_definite(n):
    coarse, fine, *_ = build_commuting_prolongations(n)
    for M in assemble_l2_masses(fine):
        assert np.max(np.abs((M - M.T).data), initial=0.0) < 1e-13
        assert np.all(np.isfinite(M.data))
        assert np.all(M.diagonal() > 0)


@pytest.mark.parametrize("n", [2, 3, 4])
def test_feec_prolongation_is_mass_isometry(n):
    report = mass_isometry_audit((n,))
    assert report["all_isometry_checks_passed"], report


def test_mass_isometry_audit_reports_all_refinements():
    report = mass_isometry_audit()
    assert report["all_isometry_checks_passed"], report

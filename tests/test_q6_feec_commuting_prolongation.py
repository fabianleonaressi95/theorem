"""Exact commuting FEEC prolongation tests on the Q6 2-skeleton."""
import numpy as np
import pytest

from scripts.audit_q6_feec_commuting_prolongation import (
    audit, build_commuting_prolongations,
)


@pytest.mark.parametrize("n", [2, 3, 4])
def test_prolongations_commute_exactly_over_integer_matrices(n):
    coarse, fine, P0, P1, P2 = build_commuting_prolongations(n)
    assert (fine.d0 @ P0 - P1 @ coarse.d0).nnz == 0
    assert (fine.d1 @ P1 - P2 @ coarse.d1).nnz == 0
    assert P0.dtype.kind in "iu"
    assert P1.dtype.kind in "iu"
    assert P2.dtype.kind in "iu"


def test_refinement_audit_passes():
    report = audit()
    assert report["all_commuting_checks_passed"]
    assert all(row["coarse_counts"] == [64, 192, 240] for row in report["rows"])


def test_gauge_exact_cochains_remain_exact_after_prolongation():
    coarse, fine, P0, P1, P2 = build_commuting_prolongations(2)
    lam = np.arange(64, dtype=np.int64) % 7
    fine_gauge = P1 @ (coarse.d0 @ lam)
    assert np.array_equal(fine_gauge, fine.d0 @ (P0 @ lam))


def test_curvature_commutes_with_refinement():
    coarse, fine, P0, P1, P2 = build_commuting_prolongations(3)
    A = np.arange(192, dtype=np.int64) % 11
    assert np.array_equal(fine.d1 @ (P1 @ A), P2 @ (coarse.d1 @ A))

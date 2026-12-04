import numpy as np
import pytest

from scripts.audit_q6_whitney_nested_transfer import (
    build_nested_whitney_prolongations,
    build_report,
)


@pytest.fixture(scope="module")
def report():
    return build_report()


def test_nested_inclusions_2_to_6_and_3_to_6_are_commuting_and_isometric():
    for nc, nf in ((2, 6), (3, 6)):
        coarse, fine, P0, P1, P2 = build_nested_whitney_prolongations(nc, nf)
        assert np.linalg.norm((fine.d0 @ P0 - P1 @ coarse.d0).data) < 1e-10
        assert np.linalg.norm((fine.d1 @ P1 - P2 @ coarse.d1).data) < 1e-10
        for P, Mf, Mc in (
            (P0, fine.mass0, coarse.mass0),
            (P1, fine.mass1, coarse.mass1),
            (P2, fine.mass2, coarse.mass2),
        ):
            defect = P.T @ Mf @ P - Mc
            assert defect.nnz == 0 or abs(defect.data).max(initial=0.0) < 1e-11


def test_uniform_2_to_3_is_not_a_nested_inclusion():
    with pytest.raises(ValueError, match="not nested"):
        build_nested_whitney_prolongations(2, 3)


def test_midpoint_flux_intertwining_is_special_to_n2(report):
    rows = {r["refinement"]: r for r in report["nested_flux_intertwining"]}
    assert rows["1->2"]["relative_frobenius_residual"] < 1e-10
    assert rows["1->3"]["relative_frobenius_residual"] > 1e-2


def test_simple_parent_face_flux_explanation_is_falsified(report):
    rows = {r["refinement"]: r for r in report["nested_flux_intertwining"]}
    # The n=1->2 global row-space identity is not a cell-local identity
    # using only the four parent-face corner divergences. In contrast, the
    # face-interior n=1->3 rows pass this local test; the global n=3 failure
    # must therefore involve boundary/edge strata or nonlocal coupling.
    assert rows["1->2"]["local_star"]["max_relative_local_star_residual"] > 0.1
    assert rows["1->3"]["local_star"]["max_relative_local_star_residual"] < 1e-10


def test_common_refinement_transfer_2_to_3_does_not_assume_nesting(report):
    item = report["non_nested_2_to_3"]
    assert item["direct_2_to_3_nested_inclusion"] is False
    assert item["common_n"] == 6
    assert item["commuting_2_to_6_d0_frobenius"] < 1e-10
    assert item["commuting_3_to_6_d0_frobenius"] < 1e-10
    assert item["rank_source_flux"] == 495
    # A nonzero row-space defect is exactly a co-closed counterexample
    # for the common-refinement L2 transfer.
    assert item["relative_frobenius_residual"] > 1e-6

"""Exact symbolic regression test for the Case-3 2*pi/3 degenerate closure."""
from scripts.verify_case3_phase_exact_2pi3 import exact_case3_phase_certificate


def test_exact_two_pi_over_three_phase_closure_is_degenerate():
    report = exact_case3_phase_certificate()
    assert report["status"] == "EXACT_DEGENERATE_STATIC_CLOSURE_CERTIFIED"
    assert report["exact_vector_closure"] is True
    assert report["incidence_rank"] == 7
    assert report["cycle_rank"] == 5
    assert all(
        lengths == ["1", "1", "1"]
        for lengths in report["exact_panel_unit_edge_checks"].values()
    )
    assert report["distinct_physical_joint_locations"] == 9
    assert report["exact_coincident_physical_joint_pairs"] == [
        ["K123--K135", "K246--K456"],
        ["K123--K236", "K124--K246"],
        ["K135--K356", "K145--K456"],
    ]

from math import sqrt

from scripts.audit_t180_rc_snub_vertex_metric import run_audit


def test_both_alternating_patterns_have_vertex_bijections():
    report = run_audit()
    assert report["assignments_in_T156"] == 4096
    assert report["T156_matching_patterns"] == [
        "010101010101",
        "101010101010",
    ]
    for item in report["patterns_audited"]:
        assert item["incidence_isomorphisms"] == 24
        assert item["vertex_map_is_bijection"] is True
        assert sorted(item["representative_rc_to_snub_vertex_map"]) == list(range(24))


def test_fixed_vertex_split_metric_spectrum_blocks_similarity():
    report = run_audit()
    expected = {1.0: 48, round(sqrt(2), 9): 12}
    for item in report["patterns_audited"]:
        assert item["split_edge_length_histogram"] == expected
        assert item["snub_edge_length_histogram"] == {1.0: 60}
        assert item["similarity_obstruction"] is True


def test_audit_does_not_claim_a_continuous_motion_or_chirality():
    report = run_audit()
    assert report["continuous_kinematic_path"] == "OPEN_NOT_TESTED"
    assert report["chirality_of_representative_maps"] == "OPEN_NOT_CLASSIFIED"

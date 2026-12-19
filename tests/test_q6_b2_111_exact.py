from scripts.audit_q6_b2_111_exact import certify


def test_q6_cell_counts_and_exact_boundary_ranks():
    report = certify()
    assert report["cell_counts"] == {"C0": 64, "C1": 192, "C2": 240, "C3": 160}
    assert report["boundary_ranks"] == {
        "rank_d1": 63,
        "rank_d2": 129,
        "rank_d3": 111,
    }


def test_chain_condition_is_exact():
    report = certify()
    assert report["chain_condition"] == {
        "d1_d2_zero": True,
        "d2_d3_zero": True,
    }


def test_b2_distinguishes_two_skeleton_from_full_cube():
    report = certify()
    assert report["betti_numbers"]["b2_two_skeleton"] == 111
    assert report["betti_numbers"]["b2_full_cubical_complex"] == 0
    assert report["euler_characteristic_two_skeleton"] == 112

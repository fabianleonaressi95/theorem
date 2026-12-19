# CSS convention H_X=partial_1, H_Z=partial_2^T: min-cut is logical X; path is logical Z.
from scripts.audit_q6_kitaev_antipodal_boundary import (
    A, ONE, ZERO, audit, min_edge_cut, relative_chain_audit,
    shortest_relative_path,
)


def test_boundary_pair_is_antipodal_and_exchange_symmetric():
    assert A == {ZERO, ONE}
    assert ZERO == (0, 0, 0, 0, 0, 0)
    assert ONE == (1, 1, 1, 1, 1, 1)
    assert tuple(reversed(ZERO)) == ZERO
    assert tuple(reversed(ONE)) == ONE


def test_relative_cell_counts_and_boundary_ranks():
    counts, ranks = relative_chain_audit()
    assert [counts[k] for k in range(7)] == [62, 192, 240, 160, 60, 12, 1]
    assert [ranks[k] for k in range(1, 7)] == [62, 129, 111, 49, 11, 1]


def test_css_dimension_is_one():
    result = audit()["css"]
    assert result["n"] == 192
    assert result["rank_HX"] == 62
    assert result["rank_HZ"] == 129
    assert result["k"] == 1


def test_exact_logical_distances():
    assert shortest_relative_path() == 6
    assert min_edge_cut() == 6
    result = audit()["css"]
    assert result["dX"] == 6
    assert result["dZ"] == 6
    assert result["distance"] == 6


def test_audit_marks_physical_encoding_open():
    result = audit()
    assert result["epistemic_status"]["physical_encoding_from_CQ6"] == "OPEN"

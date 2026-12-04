import numpy as np
import pytest

from audits.q6_boundary_operators import (
    q6_boundary_operators,
    q6_face_chain_boundary,
)


def test_q6_boundary_operator_dimensions_and_counts():
    op = q6_boundary_operators()
    assert len(op["vertices"]) == 64
    assert len(op["edges"]) == 192
    assert len(op["faces"]) == 240
    assert op["D1"].shape == (64, 192)
    assert op["D2"].shape == (192, 240)


def test_boundary_of_boundary_is_exactly_zero():
    op = q6_boundary_operators()
    # Integer arithmetic: this is an exact identity, not a tolerance test.
    assert np.array_equal(op["D1"].astype(np.int64) @
                          op["D2"].astype(np.int64),
                          np.zeros((64, 240), dtype=np.int64))


def test_each_square_has_four_oriented_boundary_edges():
    op = q6_boundary_operators()
    assert np.all(np.count_nonzero(op["D2"], axis=0) == 4)
    assert np.all(np.sum(np.abs(op["D2"]), axis=0) == 4)


def test_square_boundaries_span_the_q6_graph_cycle_space():
    op = q6_boundary_operators()
    # Connected graph cycle rank = E - V + 1 = 129.
    # The 2-skeleton of the 6-cube is simply connected, so rank(D2)=129.
    assert np.linalg.matrix_rank(op["D2"].astype(float)) == 129


def test_any_face_chain_has_a_closed_edge_boundary():
    op = q6_boundary_operators()
    chain = np.zeros(240, dtype=np.int64)
    chain[[0, 17, 81, 239]] = [2, -1, 3, 1]
    edge_boundary = q6_face_chain_boundary(chain, op)
    assert np.array_equal(op["D1"].astype(np.int64) @ edge_boundary,
                          np.zeros(64, dtype=np.int64))


def test_face_chain_boundary_rejects_wrong_shape_and_nonfinite_values():
    op = q6_boundary_operators()
    with pytest.raises(ValueError):
        q6_face_chain_boundary(np.zeros(239), op)
    bad = np.zeros(240)
    bad[0] = np.nan
    with pytest.raises(ValueError):
        q6_face_chain_boundary(bad, op)

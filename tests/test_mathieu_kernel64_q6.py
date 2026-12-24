"""Regression tests for the exact Q6 target-side certificate."""
from scripts.audit_mathieu_kernel64_q6 import certify, cells_of_dimension, boundary


def test_six_cube_cell_counts_and_degrees():
    report = certify()
    assert report["cell_counts_dimensions_0_to_3"] == {
        "0": 64, "1": 192, "2": 240, "3": 160
    }
    assert report["all_vertex_degrees_six"] is True


def test_each_edge_is_in_five_squares():
    report = certify()
    assert report["edge_square_incidence_total"] == 960
    assert report["five_squares_per_edge"] is True


def test_integral_cubical_boundary_squares_to_zero():
    report = certify()
    assert report["boundary_squared_zero"] == {"2": True, "3": True}
    assert report["boundary_squared_all_pass"] is True


def test_canonical_cell_enumeration_is_unique():
    for dimension in range(4):
        cells = list(cells_of_dimension(dimension))
        assert len(cells) == len(set(cells))


def test_boundary_of_an_edge_has_two_endpoints():
    edge = next(cells_of_dimension(1))
    boundary_terms = boundary(edge)
    assert len(boundary_terms) == 2
    assert sorted(boundary_terms.values()) == [-1, 1]

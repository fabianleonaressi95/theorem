import math

from scripts.audits.jitterbug_600cell_link_metric_and_radius import audit, jitterbug_radius, jitterbug_radius_derivative


def test_independent_icosahedra_are_metric_congruent():
    result = audit()["metric_identification"]
    assert result["600cell_link_vertices"] == 12
    assert result["600cell_link_edges"] == 30
    assert result["jitterbug_icosahedron_vertices"] == 12
    assert result["jitterbug_icosahedron_edges"] == 30
    assert result["common_adjacent_vertex_dot_product"] == "1/sqrt(5)"
    assert result["full_gram_matrix_max_abs_residual"] < 2e-10


def test_jitterbug_radius_checkpoints_and_derivative():
    assert math.isclose(jitterbug_radius(0.0), 1.0, abs_tol=1e-14)
    assert math.isclose(jitterbug_radius(math.pi / 3), 1 / math.sqrt(2), abs_tol=1e-14)
    assert math.isclose(jitterbug_radius_derivative(0.0), 0.0, abs_tol=1e-14)
    assert jitterbug_radius_derivative(math.pi / 3) < 0


def test_ve_is_a_maximum_not_a_frolov_throat():
    result = audit()["jitterbug_radius"]
    assert result["second_derivative_at_ve_gamma_0"] == "-2*EL/3"
    assert "strict maximum" in result["throat_test"]
    assert result["sampled_radius_max_over_EL"] > result["sampled_radius_min_over_EL"]

import math

from scripts.audits.jitterbug_600cell_icosahedron_metric import (
    audit_metric_congruence,
)


def test_independent_icosahedra_have_congruent_full_gram_matrices():
    result = audit_metric_congruence()
    assert result["jitterbug_icosahedron_vertices"] == 12
    assert result["jitterbug_icosahedron_edges"] == 30
    assert result["600_cell_link_vertices"] == 12
    assert result["600_cell_link_edges"] == 30
    assert result["metric_congruence"] is True
    assert result["matched_full_gram_max_abs_residual"] < 5e-12


def test_metric_scale_is_separate_from_shape():
    result = audit_metric_congruence()
    assert result["edge_inner_product_exact_expression"] == "1/sqrt(5)"
    assert result["unit_sphere_edge_chord_exact_expression"] == (
        "sqrt(2 - 2/sqrt(5))"
    )
    assert math.isclose(
        result["unit_sphere_edge_chord_numeric"],
        math.sqrt(2.0 - 2.0 / math.sqrt(5.0)),
        rel_tol=1e-12,
    )
    assert "does not certify" in result["scope_limit"]

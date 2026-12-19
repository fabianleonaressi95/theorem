import math

from scripts.audits.frolov_600cell_gap_bridge import audit, vertices


def test_600cell_vertex_coordinates_and_count():
    v = vertices()
    assert v.shape == (120, 4)
    assert max(abs(float(x) - 1.0) for x in (v * v).sum(axis=1)) < 1e-12


def test_600cell_vertex_graph_gap_and_multiplicities():
    result = audit()
    assert result["vertices"] == 120
    assert result["degree_min"] == result["degree_max"] == 12
    assert result["undirected_edges"] == 720
    assert result["exact_gap_expression"] == "9 - 3*sqrt(5)"
    assert math.isclose(result["gap_numeric"], 2.2917960675006306, rel_tol=1e-10)
    assert sum(x["multiplicity"] for x in result["laplacian_eigenvalue_multiplicities_rounded_1e-8"]) == 120


def test_gap_is_not_mislabeled_as_wormhole_or_quotient_spectrum():
    result = audit()
    assert "not the scalar Laplace gap" in result["warning"]
    assert "not a throat S^2 eigenvalue" in result["warning"]

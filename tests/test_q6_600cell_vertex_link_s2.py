import math

from scripts.audits.q6_600cell_vertex_link_s2 import audit_vertex_link


def test_600cell_vertex_link_is_icosahedral_s2():
    result = audit_vertex_link()
    assert result["link_vertices"] == 12
    assert result["link_edges"] == 30
    assert result["link_triangles"] == 20
    assert result["euler_characteristic"] == 2
    assert result["each_edge_in_exactly_two_triangles"] is True


def test_icosahedral_link_has_exact_integer_characteristic_polynomial():
    result = audit_vertex_link()
    assert result["adjacency_characteristic_polynomial_descending"] == [
        1, 0, -30, -40, 255, 576, -580,
        -2640, -1425, 3200, 5250, 3000, 625,
    ]
    assert result["combinatorial_laplacian_gap"] == "5 - sqrt(5)"
    assert math.isclose(
        result["combinatorial_laplacian_gap_numeric"],
        2.763932022500210,
        rel_tol=1e-12,
    )


def test_link_projects_to_regular_icosahedron_in_tangent_s2():
    result = audit_vertex_link()
    embedding = result["tangent_link_embedding"]
    assert embedding["all_12_projected_vertices_unit_norm"] is True
    assert embedding["adjacent_projected_vertex_dot_product"] == "1/sqrt(5)"
    assert embedding["unit_sphere_edge_chord"] == "sqrt(2 - 2/sqrt(5))"
    assert embedding["physical_shell_edge_chord"] == (
        "r(l)*sqrt(2 - 2/sqrt(5))"
    )
    assert math.isclose(
        embedding["unit_sphere_edge_chord_numeric"],
        math.sqrt(2.0 - 2.0 / math.sqrt(5.0)),
        rel_tol=1e-12,
    )

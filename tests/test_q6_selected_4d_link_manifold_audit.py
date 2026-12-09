from scripts.audits.q6_selected_4d_link_manifold_audit import (
    build_4d_link_families,
    missing_vertex_link_certificates,
)


def test_all_ambient_edge_link_families_reconstruct():
    links = build_4d_link_families()
    assert len(links) > 0
    assert sum(len(facets) for facets in links.values()) == 46080 * 21
    assert all(len(facet) == 5 for facets in links.values()
               for facet, _ in facets)


def test_vertex_link_certificate_gate():
    sigma = (10, 11)
    selected_facets = [(0, 1, 2, 3, 4)]
    cut = 17
    vertices = selected_facets[0]
    certified = {
        (tuple(sorted((*sigma, vertex))), cut)
        for vertex in vertices
    }
    assert missing_vertex_link_certificates(
        sigma, selected_facets, cut, certified
    ) == []
    certified.remove((tuple(sorted((*sigma, 4))), cut))
    assert missing_vertex_link_certificates(
        sigma, selected_facets, cut, certified
    ) == [(4, 10, 11)]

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
        (tuple(sorted((*sigma, vertex))), 12)
        for vertex in vertices
    }
    threshold_cuts = {
        tuple(sorted((*sigma, vertex))): [12, 19]
        for vertex in vertices
    }
    # The 4D cut 17 lies between 3D thresholds; use the last actual state.
    assert missing_vertex_link_certificates(
        sigma, selected_facets, cut, certified, threshold_cuts
    ) == []
    certified.remove((tuple(sorted((*sigma, 4))), 12))
    assert missing_vertex_link_certificates(
        sigma, selected_facets, cut, certified, threshold_cuts
    ) == [(4, 10, 11)]

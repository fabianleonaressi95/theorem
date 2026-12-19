"""Regression tests for the F1 cardinality/non-identifiability witness."""
from scripts.audit_kernel64_cardinality_nonidentifiability import (
    bipartite_circulant_graph,
    certify,
    four_cycle_count,
    q6_graph,
    summarize,
)


def test_two_graphs_share_coarse_64_element_data():
    report = certify()
    assert report["same_vertices_edges_degree_and_bipartiteness"] is True
    assert report["q6"]["vertices"] == 64
    assert report["q6"]["edges"] == 192
    assert report["q6"]["degree_set"] == [6]
    assert report["q6"]["bipartite"] is True
    assert report["bipartite_6_regular_circulant_on_Z64"]["vertices"] == 64
    assert report["bipartite_6_regular_circulant_on_Z64"]["edges"] == 192
    assert report["bipartite_6_regular_circulant_on_Z64"]["degree_set"] == [6]
    assert report["bipartite_6_regular_circulant_on_Z64"]["bipartite"] is True


def test_four_cycle_count_is_an_exact_isomorphism_obstruction():
    assert four_cycle_count(q6_graph()) == 240
    assert four_cycle_count(bipartite_circulant_graph()) == 640
    assert certify()["non_isomorphic"] is True


def test_circulant_definition_is_symmetric_and_simple():
    graph = bipartite_circulant_graph()
    assert all(u != v and u in graph[v] for v in graph for u in graph[v])
    assert all(len(neighbours) == 6 for neighbours in graph.values())

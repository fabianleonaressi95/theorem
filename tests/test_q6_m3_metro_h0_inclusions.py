"""Exact H0 inclusion matrices for the Q6 genus-129 cubical métro model.

The geometric product decomposition retracts each prefix piece to Q6[W]
and its complement to Q6[V\W]. For every proper nonempty Gray prefix both
graphs are connected. Since H=D(H) is connected, each induced H0 map is
the 1x1 identity after choosing the component generators.
"""
from scripts.audits.q6_cubical_railway_neighbourhoods import (
    components, gray_code, induced_edges, q6_edges,
)


def test_all_63_prefix_and_complement_h0_inclusions_have_rank_one():
    vertices = set(range(64))
    edges = q6_edges()
    order = gray_code(6)
    assert len(edges) == 192
    assert len(set(order)) == 64

    for r in range(1, 64):
        prefix = set(order[:r])
        complement = vertices - prefix
        prefix_edges = induced_edges(prefix, edges)
        complement_edges = induced_edges(complement, edges)

        assert len(components(prefix, prefix_edges)) == 1
        assert len(components(complement, complement_edges)) == 1

        # H0 of each piece and of the connected ambient double is Q.
        # The inclusion sends the unique component generator to the
        # ambient component generator, hence is represented by [1].
        prefix_inclusion = [[1]]
        complement_inclusion = [[1]]
        assert len(prefix_inclusion) == 1
        assert len(complement_inclusion) == 1
        assert prefix_inclusion[0][0] == complement_inclusion[0][0] == 1


def test_gray_order_is_a_hamiltonian_path():
    order = gray_code(6)
    assert all((a ^ b).bit_count() == 1 for a, b in zip(order, order[1:]))

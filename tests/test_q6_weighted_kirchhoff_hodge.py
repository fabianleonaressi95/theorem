import numpy as np

from audits.q6_weighted_kirchhoff_hodge import audit, build_complex


def test_weighted_q6_counts_and_chain_identity():
    V, cubical, diagonals, triangles, edges, D1, D2, lengths = build_complex()
    assert (len(V), len(cubical), len(diagonals), len(edges), len(triangles)) == (64, 192, 240, 432, 480)
    assert np.count_nonzero(D1 @ D2) == 0


def test_metric_distinguishes_cubical_edges_and_diagonals():
    *_, lengths = build_complex()
    assert np.count_nonzero(np.isclose(lengths, 1.0)) == 192
    assert np.count_nonzero(np.isclose(lengths, np.sqrt(2.0))) == 240


def test_weighted_kirchhoff_and_hodge_audit():
    result = audit()
    assert all(result["checks"].values())
    assert result["ranks_numeric"] == {"D1": 63, "D2": 369}
    assert result["betti_from_numeric_ranks"] == {"beta1": 0, "beta2": 111}

import numpy as np

from src.q6_cubical_complex import (
    b6_cell_actions,
    cubical_coboundaries_exact,
    exact_ranks_and_betti,
    hodge_decompose,
    hodge_laplacians,
    q6_cell_counts,
)


def test_q6_cell_counts():
    counts = q6_cell_counts()
    assert counts == {"vertices": 64, "edges": 192, "squares": 240, "cubes": 160}


def test_exact_cochain_identities_and_betti_numbers():
    res = exact_ranks_and_betti()
    assert res["cochain_identities"]["D1_D0_zero"] is True
    assert res["cochain_identities"]["D2_D1_zero"] is True
    assert res["ranks_over_Q"] == {"D0": 63, "D1": 129, "D2": 111}
    assert res["betti_Q6_2_skeleton"] == {"b0": 1, "b1": 0, "b2": 111}
    assert res["betti_Q6_3_skeleton"] == {"b0": 1, "b1": 0, "b2": 0, "b3": 49}


def test_hodge_decomposition_orthogonality_and_kernels():
    laps = hodge_laplacians(include_3_cells=True)
    rng = np.random.default_rng(20261223)

    for deg, dim in [(0, 64), (1, 192), (2, 240), (3, 160)]:
        x = rng.normal(size=dim)
        parts = hodge_decompose(deg, x, include_3_cells=True)
        e, c, h = parts["exact"], parts["coexact"], parts["harmonic"]
        assert np.allclose(e + c + h, x, atol=1e-11)
        assert abs(e @ c) < 1e-11
        assert abs(e @ h) < 1e-11
        assert abs(c @ h) < 1e-11
        assert np.linalg.norm(laps[deg] @ h) < 1e-10

    # In 2-skeleton (without 3-cells), H^2 has dim 111
    x2 = rng.normal(size=240)
    parts2 = hodge_decompose(2, x2, include_3_cells=False)
    laps2 = hodge_laplacians(include_3_cells=False)
    assert np.linalg.norm(laps2[2] @ parts2["harmonic"]) < 1e-10
    assert np.linalg.norm(parts2["harmonic"]) > 1.0


def test_b6_equivariance_intertwines_all_coboundaries_exactly():
    d0, d1, d2 = cubical_coboundaries_exact()
    # Test S6 adjacent transpositions and bit-flips (generators of B6)
    generators = [
        ((1, 0, 2, 3, 4, 5), (0, 0, 0, 0, 0, 0)),
        ((0, 2, 1, 3, 4, 5), (0, 0, 0, 0, 0, 0)),
        ((0, 1, 2, 4, 3, 5), (0, 0, 0, 0, 0, 0)),
        ((0, 1, 2, 3, 5, 4), (0, 0, 0, 0, 0, 0)),
        ((0, 1, 2, 3, 4, 5), (1, 0, 0, 0, 0, 0)),
        ((3, 4, 5, 0, 1, 2), (1, 0, 1, 0, 1, 1)),
    ]
    for perm, flips in generators:
        p0, p1, p2, p3 = b6_cell_actions(perm, flips)
        assert np.array_equal(d0 @ p0, p1 @ d0)
        assert np.array_equal(d1 @ p1, p2 @ d1)
        assert np.array_equal(d2 @ p2, p3 @ d2)

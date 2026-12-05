import numpy as np

from scripts.audit_q6_face_pair_green_split import decompose_face_pair_gram


def test_face_pair_split_reconstructs_projected_green_energy():
    rng = np.random.default_rng(20261205)
    n, rank, nf, nc = 11, 3, 6, 2
    x = rng.normal(size=(n, n))
    mass = x.T @ x + np.eye(n)
    a = rng.normal(size=(n, rank))
    blocks = rng.normal(size=(n, nf, nc))
    corners = [
        {(0,0,0,0,0,0),(1,0,0,0,0,0),(0,1,0,0,0,0),(1,1,0,0,0,0)},
        {(0,0,0,0,0,0),(1,0,0,0,0,0),(0,0,1,0,0,0),(1,0,1,0,0,0)},
        {(0,0,0,0,0,0),(1,0,0,0,0,0),(0,0,0,1,0,0),(1,0,0,1,0,0)},
        {(0,0,0,0,0,0),(0,1,0,0,0,0),(0,0,1,0,0,0),(0,1,1,0,0,0)},
        {(0,0,0,0,0,0),(0,1,0,0,0,0),(0,0,0,0,1,0),(0,1,0,0,1,0)},
        {(1,1,1,1,1,1),(0,1,1,1,1,1),(1,0,1,1,1,1),(0,0,1,1,1,1)},
    ]
    out = decompose_face_pair_gram(mass, a, blocks, corners)
    cats = out["categories"]
    assert sum(v["unordered_face_pairs"] for v in cats.values()) == nf*(nf-1)//2
    energy = out["self"]["net_trace"] + 2*sum(v["net_trace_sum"] for v in cats.values())
    total = blocks.sum(axis=1)
    h = np.linalg.inv(mass) - a @ np.linalg.inv(a.T @ mass @ a) @ a.T
    assert np.isclose(energy, np.trace(total.T @ h @ total), atol=1e-10)
    for v in cats.values():
        assert np.isclose(v["net_trace_sum"],
                          v["fine_green_trace_sum"]-v["coarse_subtraction_trace_sum"],
                          atol=1e-10)

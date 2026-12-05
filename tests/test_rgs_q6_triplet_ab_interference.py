import numpy as np
import pytest

from scripts.audit_rgs_q6_triplet_ab_interference import (
    resolve_ab_decomposition,
    split_gram_blocks,
)


def test_split_gram_blocks_separates_triplets_and_mixed_blocks():
    G = np.zeros((6, 6))
    G[:3, :3] = np.diag([1.0, 2.0, 3.0])
    G[3:, 3:] = np.diag([4.0, 5.0, 6.0])
    G[:3, 3:] = 2.0
    G[3:, :3] = 3.0
    got = split_gram_blocks(G)
    assert got["A_trace"] == 6.0
    assert got["B_trace"] == 15.0
    assert got["A_to_B_frobenius"] == pytest.approx(6*np.sqrt(2))
    assert got["B_to_A_frobenius"] == pytest.approx(9*np.sqrt(2))


def test_split_gram_blocks_rejects_wrong_shape():
    with pytest.raises(ValueError):
        split_gram_blocks(np.eye(5))


def test_resolve_ab_energy_reconstruction():
    Gcc = np.diag([5., 5., 5., 7., 7., 7.])
    Gff = np.diag([2., 2., 2., 3., 3., 3.])
    Gcf = np.diag([-1., -1., -1., -2., -2., -2.])
    zeros = np.zeros((6, 6)).tolist()
    base = {
        "definition": "Rperp test",
        "provenance": {},
        "rows": [{
            "n": 2,
            "Rperp_M0_norm_squared": 12.0,
            "edge_source_split": {
                "gram_blocks": {
                    "coarse_1_skeleton": {"coarse_1_skeleton": Gcc.tolist()},
                    "face_interior": {"face_interior": Gff.tolist()},
                    "coarse_1_skeleton": {"coarse_1_skeleton": Gcc.tolist(),
                                          "face_interior": Gcf.tolist()},
                },
                "reconstruction_error": 0.0,
            },
            "parent_face_intersections": {
                "self_gram_sum": np.eye(6).tolist(),
                "categories": {
                    "shared_edge": {"cross_gram_sum": zeros},
                    "shared_vertex": {"cross_gram_sum": zeros},
                    "disjoint": {"cross_gram_sum": zeros},
                },
            },
        }],
    }
    # The source split has A norm 3*(5+2-2)=15 and B norm
    # 3*(7+3-4)=18; the total six-column norm must therefore be 33.
    base["rows"][0]["Rperp_M0_norm_squared"] = 33.0
    out = resolve_ab_decomposition(base)
    assert out["rows"][0]["edge_source_split"]["A_residual_squared_norm"] == 15.0
    assert out["rows"][0]["edge_source_split"]["B_residual_squared_norm"] == 18.0

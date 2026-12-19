import pytest
import numpy as np
from scripts.audit_rgs_q6_equator_triplets import build_equator_data, gram_report


def q6_data():
    states = np.array([[((v >> k) & 1) for k in range(6)] for v in range(64)], dtype=int)
    edges = []
    for v in range(64):
        for k in range(6):
            w = v ^ (1 << k)
            if v < w:
                edges.append((v, w, k))
    return states, np.asarray(edges, dtype=int)


def test_exact_equator_partition_and_interface_counts():
    states, edges = q6_data()
    d = build_equator_data(states, edges)
    assert (len(d["lower_vertices"]), len(d["equator_vertices"]), len(d["upper_vertices"])) == (22, 20, 22)
    assert (len(d["lower_edges"]), len(d["upper_edges"]), len(d["internal_edges"])) == (60, 60, 0)


def test_antipode_is_bijective_and_swaps_equator_sides_with_orientation_reversal():
    states, edges = q6_data()
    d = build_equator_data(states, edges)
    p, s = d["antipode_edge_permutation"], d["antipode_edge_sign"]
    assert len(set(p.tolist())) == 192
    assert np.all(s == -1)
    assert set(p[d["lower_edges"]].tolist()) == set(d["upper_edges"].tolist())
    assert set(p[d["upper_edges"]].tolist()) == set(d["lower_edges"].tolist())


def test_raw_gram_reports_cross_sector_mixing_without_claiming_orthogonality():
    rng = np.random.default_rng(42)
    Y = rng.normal(size=(192, 6))
    result = gram_report(Y, np.arange(120))
    assert result["rank_A"] == result["rank_B"] == 3
    assert result["rank_joint"] == 6
    assert len(result["normalized_cross_singular_values"]) == 3



def test_intrinsic_feec_m1_is_spd_and_antipodally_invariant():
    from scripts.audit_rgs_q6_equator_triplets import assemble_intrinsic_q6_m1
    states, edges = q6_data()
    d = build_equator_data(states, edges)
    M1 = assemble_intrinsic_q6_m1(states, edges)
    assert M1.shape == (192, 192)
    assert np.max(np.abs(M1 - M1.T)) < 1e-13
    assert np.linalg.eigvalsh(M1).min() > 0
    p, s = d["antipode_edge_permutation"], d["antipode_edge_sign"]
    R = np.zeros((192, 192))
    R[np.arange(192), p] = s
    assert np.max(np.abs(R.T @ M1 @ R - M1)) < 1e-13


def test_feec_m1_interface_has_cross_side_coupling_but_not_within_side():
    from scripts.audit_rgs_q6_equator_triplets import assemble_intrinsic_q6_m1
    states, edges = q6_data()
    d = build_equator_data(states, edges)
    M1 = assemble_intrinsic_q6_m1(states, edges)
    lo, hi = d["lower_edges"], d["upper_edges"]
    Mlo, Mhi = M1[np.ix_(lo, lo)], M1[np.ix_(hi, hi)]
    cross = M1[np.ix_(lo, hi)]
    assert np.max(np.abs(Mlo - (5/3) * np.eye(60))) < 1e-13
    assert np.max(np.abs(Mhi - (5/3) * np.eye(60))) < 1e-13
    assert np.count_nonzero(cross) == 180
    assert np.max(np.abs(cross)) == pytest.approx(1/6)

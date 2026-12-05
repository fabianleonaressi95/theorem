import numpy as np
from scripts.audit_rgs_q6_defect_joint_ab_replay import (
    analyze_joint_sector_operator, track_cross_block_singular_channels,
)


def test_joint_generalized_spectrum_and_mode_contributions():
    rng = np.random.default_rng(20261205)
    X = rng.normal(size=(6, 6))
    G = X.T @ X + 3.0 * np.eye(6)
    Z = rng.normal(size=(6, 6))
    H = Z.T @ Z + 0.5 * np.eye(6)
    out = analyze_joint_sector_operator(G, H)
    assert out["joint_rank"] == 6
    assert out["joint_G_orthonormality_frobenius_defect"] < 1e-10
    assert out["joint_generalized_eigen_residual_max"] < 1e-10
    for mode in out["joint_mode_sector_contributions_ascending"]:
        assert abs(mode["normalization_check"] - 1.0) < 1e-10
        assert abs(mode["A_diagonal_metric_contribution"]) >= 0.0
        assert abs(mode["B_diagonal_metric_contribution"]) >= 0.0


def test_cross_block_singular_values_reconstruct_frobenius_norm():
    rng = np.random.default_rng(91)
    X = rng.normal(size=(6, 6))
    G = X.T @ X + 2.0 * np.eye(6)
    Z = rng.normal(size=(6, 6))
    H = Z.T @ Z
    out = analyze_joint_sector_operator(G, H)
    s = np.asarray(out["cross_block_singular_values_descending"])
    assert np.isclose(np.linalg.norm(s), out["cross_block_frobenius"], rtol=1e-10)
    assert np.all(np.diff(s) <= 1e-12)


def test_zero_defect_has_no_mode_mixing_interpretation():
    G = np.eye(6)
    H = np.zeros((6, 6))
    out = analyze_joint_sector_operator(G, H)
    assert out["joint_rank"] == 0
    assert all(not row["joint_eigenvector_identifiable"]
               for row in out["joint_mode_sector_contributions_ascending"])
    assert all(row["A_diagonal_metric_contribution"] is None
               for row in out["joint_mode_sector_contributions_ascending"])



def test_cross_channel_transport_uses_common_sector_whitened_coordinates():
    from scipy.spatial.transform import Rotation

    U0 = np.eye(3)
    V0 = np.eye(3)
    U1 = Rotation.from_rotvec([0.02, -0.01, 0.015]).as_matrix()
    V1 = Rotation.from_rotvec([-0.015, 0.012, 0.01]).as_matrix()
    s0 = np.array([3.0, 1.8, 0.7])
    s1 = np.array([4.0, 2.4, 0.9])
    C0 = U0 @ np.diag(s0) @ V0.T
    C1 = U1 @ np.diag(s1) @ V1.T
    out = track_cross_block_singular_channels([
        {"n": 2, "cross_block_whitened": C0.tolist()},
        {"n": 3, "cross_block_whitened": C1.tolist()},
    ])
    transition = out["adjacent_level_transport"][0]
    assert [(m["from_channel"], m["to_channel"])
            for m in transition["channel_assignment"]] == [(1, 1), (2, 2), (3, 3)]
    assert transition["minimum_mean_channel_overlap"] > 0.999
    assert transition["all_channels_identifiable_at_gap_tolerance"]


def test_cross_channel_transport_excludes_zero_rank_endpoint():
    C = np.diag([2.0, 1.0, 0.25])
    out = track_cross_block_singular_channels([
        {"n": 1, "cross_block_whitened": np.zeros((3, 3)).tolist()},
        {"n": 2, "cross_block_whitened": C.tolist()},
    ])
    assert out["adjacent_level_transport"] == []
    assert out["excluded_adjacent_transitions"] == [{
        "from_n": 1, "to_n": 2,
        "reason": "rank-deficient or singular-value-degenerate endpoint",
    }]



def test_cross_channel_matching_quotients_svd_sign_flips():
    C = np.diag([2.0, 1.0, 0.25])
    out = track_cross_block_singular_channels([
        {"n": 2, "cross_block_whitened": C.tolist()},
        {"n": 3, "cross_block_whitened": (-C).tolist()},
    ])
    transition = out["adjacent_level_transport"][0]
    assert transition["minimum_mean_channel_overlap"] > 0.999999
    assert [(m["from_channel"], m["to_channel"])
            for m in transition["channel_assignment"]] == [(1, 1), (2, 2), (3, 3)]



def test_cross_channel_transport_handles_seven_refinement_levels():
    from scipy.spatial.transform import Rotation

    rows = []
    singular = np.array([3.0, 1.7, 0.6])
    for n in range(2, 9):
        angle = 0.003 * (n - 2)
        U = Rotation.from_rotvec([angle, -0.5 * angle, 0.25 * angle]).as_matrix()
        V = Rotation.from_rotvec([-0.7 * angle, 0.4 * angle, angle]).as_matrix()
        C = U @ np.diag(singular * n / 2.0) @ V.T
        rows.append({"n": n, "cross_block_whitened": C.tolist()})

    out = track_cross_block_singular_channels(rows)
    assert len(out["adjacent_level_transport"]) == 6
    assert out["excluded_adjacent_transitions"] == []
    assert all(
        [(m["from_channel"], m["to_channel"]) for m in step["channel_assignment"]]
        == [(1, 1), (2, 2), (3, 3)]
        for step in out["adjacent_level_transport"]
    )
    assert min(
        step["minimum_mean_channel_overlap"]
        for step in out["adjacent_level_transport"]
    ) > 0.999

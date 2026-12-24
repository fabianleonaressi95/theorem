import numpy as np
from scipy.linalg import eigh
from scripts.audit_rgs_q6_anisotropic_triplets import anisotropy_summary, _invsqrt_spd


def test_anisotropic_triplet_is_not_collapsed_to_a_scalar():
    result = anisotropy_summary(np.diag([0.5, 0.6, 0.7]))
    assert np.allclose(result["eigenvalues_ascending"], [0.5, 0.6, 0.7])
    assert np.isclose(result["mean_eigenvalue"], 0.6)
    assert np.isclose(result["tr_D2"], 0.02)
    assert np.isclose(result["det_D"], 0.0, atol=1e-14)
    assert result["relative_anisotropy"] > 0.0


def test_metric_whitening_preserves_generalized_eigenvalues():
    G = np.array([[2.0, 0.2, 0.0], [0.2, 1.5, 0.1], [0.0, 0.1, 1.0]])
    H = np.array([[1.0, 0.1, 0.0], [0.1, 2.0, 0.2], [0.0, 0.2, 3.0]])
    W = _invsqrt_spd(G)
    assert np.allclose(W @ G @ W, np.eye(3), atol=1e-12)
    assert np.allclose(np.linalg.eigvalsh(W @ H @ W), eigh(H, G)[0], atol=1e-12)


def test_metric_principal_angles_and_action_leakage_respect_triplet_split():
    from scripts.audit_rgs_q6_anisotropic_triplets import (
        metric_principal_angles, metric_action_restriction
    )
    M = np.eye(6)
    A = np.eye(6)[:, :3]
    B = np.eye(6)[:, 3:]
    assert np.allclose(metric_principal_angles(A, A, M), 0.0, atol=1e-7)
    assert np.allclose(metric_principal_angles(A, B, M), 90.0, atol=1e-7)

    # A rotation mixing one A direction with one B direction preserves A+B,
    # but does not preserve either three-dimensional sector separately.
    theta = 0.37
    T = np.eye(6)
    T[0, 0] = np.cos(theta)
    T[3, 3] = np.cos(theta)
    T[0, 3] = -np.sin(theta)
    T[3, 0] = np.sin(theta)
    joint = metric_action_restriction(np.column_stack((A, B)), T, M)
    only_a = metric_action_restriction(A, T, M)
    only_b = metric_action_restriction(B, T, M)
    assert joint["relative_M1_leakage"] < 1e-12
    assert only_a["relative_M1_leakage"] > 0.1
    assert only_b["relative_M1_leakage"] > 0.1
    R = np.asarray(joint["coefficient_action"])
    assert np.linalg.norm(R[:3, 3:], "fro") > 0.1
    assert np.linalg.norm(R[3:, :3], "fro") > 0.1



def test_anisotropy_transport_tracks_axes_in_fixed_archived_basis():
    from scripts.audit_rgs_q6_anisotropic_triplets import summarize_anisotropy_transport

    def row(n, angle):
        c, s = np.cos(angle), np.sin(angle)
        axes = np.array([[c, -s, 0.0], [s, c, 0.0], [0.0, 0.0, 1.0]])
        sector = {
            "total_hodge": {
                "eigenvalues_ascending": [1.0 + 0.01*n, 2.0, 3.0],
                "tr_D2": 2.0 + 0.01*n,
                "det_D": -0.5,
                "relative_anisotropy": 0.4,
            },
            "principal_axes_in_archived_coefficient_basis_columns": axes.tolist(),
            "relative_minimum_eigenvalue_gap": 0.2,
        }
        return {
            "n": n, "A_triplet": sector, "B_triplet": sector,
            "metric_A_B_overlap_frobenius": 0.03*n,
            "A_B_energy_coupling_frobenius": 0.2*n,
            "A_B_energy_coupling_relative": 0.01*n,
        }

    result = summarize_anisotropy_transport([row(1, 0.0), row(2, np.pi/6)])
    transition = result["sectors"]["A"]["adjacent_level_axis_transport"][0]
    assert transition["both_endpoint_axes_identifiable"] is True
    assert np.allclose(
        transition["matched_axis_angles_degrees"], [30.0, 30.0, 0.0], atol=1e-7)
    assert np.isclose(transition["relative_change_tr_D2"], 0.01/2.01)
    assert result["convergence_claim"].startswith("NONE")
    assert result["sectors"]["B"]["levels"][1]["n"] == 2


def test_anisotropy_transport_flags_unidentifiable_axes_near_degeneracy():
    from scripts.audit_rgs_q6_anisotropic_triplets import summarize_anisotropy_transport

    def row(n, gap):
        sector = {
            "total_hodge": {
                "eigenvalues_ascending": [1.0, 1.0 + gap, 3.0],
                "tr_D2": 1.0, "det_D": 0.0, "relative_anisotropy": 0.2,
            },
            "principal_axes_in_archived_coefficient_basis_columns": np.eye(3).tolist(),
            "relative_minimum_eigenvalue_gap": gap / 3.0,
        }
        return {
            "n": n, "A_triplet": sector, "B_triplet": sector,
            "metric_A_B_overlap_frobenius": 0.0,
            "A_B_energy_coupling_frobenius": 0.0,
            "A_B_energy_coupling_relative": 0.0,
        }

    result = summarize_anisotropy_transport([row(1, 1e-12), row(2, 1e-12)])
    transition = result["sectors"]["A"]["adjacent_level_axis_transport"][0]
    assert transition["both_endpoint_axes_identifiable"] is False
    assert result["sectors"]["A"]["levels"][0]["axes_identifiable_at_tolerance"] is False



def test_legacy_feec_report_is_explicitly_invalidated_pending_correct_replay():
    import json
    from pathlib import Path

    path = (Path(__file__).resolve().parents[1] / "reports" /
            "RGS_Q6_ANISOTROPY_AXIS_TRANSPORT_2026-12-04.json")
    report = json.loads(path.read_text(encoding="utf-8"))
    assert report["status"] == "SUPERSEDED_PENDING_CORRECT_EDGE_REPLAY"
    correction = report["edge_identification_correction"]
    assert correction["status"] == "INVALIDATED"
    assert "64 vertex-major Cartesian displacement triples" in correction["reason"]
    assert correction["valid_source_level_results"].startswith("The archived")
    assert correction["invalidated_results"].startswith("All FEEC")


def test_nodal_displacement_to_oriented_edge_cochains_is_line_integral():
    from scripts.audit_rgs_q6_anisotropic_triplets import nodal_vector_field_to_edge_cochains

    X = np.array([[0., 0., 0.], [2., 0., 0.], [0., 3., 0.]])
    U = np.zeros((3, 3, 2))
    U[:, 0, 0] = 1.0  # constant x-translation
    U[:, 1, 1] = X[:, 0]  # u_y = x
    edges = np.array([[0, 1], [1, 2], [2, 0]])
    Y = nodal_vector_field_to_edge_cochains(X, edges, U)
    assert Y.shape == (3, 2)
    assert np.allclose(Y[:, 0], [2.0, -2.0, 0.0])
    # On edge (0,1), integral of u_y=x against dy is zero.
    assert np.isclose(Y[0, 1], 0.0)
    # Reversing an edge reverses its oriented line integral.
    reversed_value = nodal_vector_field_to_edge_cochains(
        X, np.array([[1, 0]]), U
    )[0]
    assert np.allclose(reversed_value, -Y[0])


def test_rank_gram_equivalence_and_separate_sector_whitening():
    rng = np.random.default_rng(20261210)
    q, _ = np.linalg.qr(rng.normal(size=(12, 12)))
    mass = q @ np.diag(np.linspace(0.5, 2.0, 12)) @ q.T
    stiffness = q @ np.diag(np.linspace(0.0, 3.0, 12)) @ q.T
    ya = rng.normal(size=(12, 3))
    yb = rng.normal(size=(12, 3))
    y = np.column_stack((ya, yb))

    gram_a = ya.T @ mass @ ya
    gram_b = yb.T @ mass @ yb
    gram_joint = y.T @ mass @ y
    assert np.linalg.matrix_rank(ya) == 3
    assert np.linalg.matrix_rank(yb) == 3
    assert np.linalg.matrix_rank(y) == 6
    assert np.linalg.eigvalsh(gram_a).min() > 0
    assert np.linalg.eigvalsh(gram_b).min() > 0
    assert np.linalg.eigvalsh(gram_joint).min() > 0

    za = ya @ _invsqrt_spd(gram_a)
    zb = yb @ _invsqrt_spd(gram_b)
    z = np.column_stack((za, zb))
    assert np.allclose(za.T @ mass @ za, np.eye(3), atol=1e-12)
    assert np.allclose(zb.T @ mass @ zb, np.eye(3), atol=1e-12)
    h6 = z.T @ stiffness @ z
    assert np.linalg.eigvalsh((h6 + h6.T) / 2).min() > -1e-12

    # A and B can each have rank three while the joint frame loses rank.
    yb_overlap = ya.copy()
    overlap = np.column_stack((ya, yb_overlap))
    assert np.linalg.matrix_rank(ya) == 3
    assert np.linalg.matrix_rank(yb_overlap) == 3
    assert np.linalg.matrix_rank(overlap) == 3
    assert np.linalg.eigvalsh(overlap.T @ mass @ overlap).min() < 1e-10


def test_joint_prefix_rank_is_kernel_triviality():
    rng = np.random.default_rng(1283)
    transfer = rng.normal(size=(10, 6))
    assert np.linalg.matrix_rank(transfer) == 6
    assert np.linalg.matrix_rank(transfer) == 6  # injective on the six coefficient modes
    collapsed = transfer.copy()
    collapsed[:, 5] = collapsed[:, 0] + collapsed[:, 1]
    assert np.linalg.matrix_rank(collapsed) < 6


def test_prefix_anisotropy_persistence_bound_certifies_small_perturbations():
    from scripts.audits.q6_track_b_anisotropic_prefix_transport import (
        anisotropy_persistence_bound,
    )
    reference = np.diag([1.0, 2.0, 4.0])
    small = reference + np.diag([0.01, -0.01, 0.0])
    result = anisotropy_persistence_bound(reference, small)
    assert result["status"] == "CERTIFIED_NONISOTROPIC"
    assert result["deviatoric_norm_lower_bound"] > 0.0
    assert result["spectral_spread_lower_bound"] > 0.0


def test_prefix_anisotropy_persistence_bound_refuses_large_isotropizing_shift():
    from scripts.audits.q6_track_b_anisotropic_prefix_transport import (
        anisotropy_persistence_bound,
    )
    reference = np.diag([1.0, 2.0, 4.0])
    isotropic = 2.0 * np.eye(3)
    result = anisotropy_persistence_bound(reference, isotropic)
    assert result["status"] == "NOT_CERTIFIED"
    assert result["deviatoric_norm_lower_bound"] <= 0.0


def test_prefix_anisotropy_bound_ignores_scalar_energy_shift():
    from scripts.audits.q6_track_b_anisotropic_prefix_transport import (
        anisotropy_persistence_bound,
    )
    reference = np.diag([1.0, 2.0, 4.0])
    shifted = reference + 100.0 * np.eye(3)
    result = anisotropy_persistence_bound(reference, shifted)
    assert result["status"] == "CERTIFIED_NONISOTROPIC"
    assert np.isclose(result["deviatoric_perturbation_frobenius"], 0.0)

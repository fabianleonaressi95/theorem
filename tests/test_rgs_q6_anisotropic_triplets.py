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



def test_independent_archive_transport_report_is_complete_and_finite_level():
    import json
    from pathlib import Path

    path = (Path(__file__).resolve().parents[1] / "reports" /
            "RGS_Q6_ANISOTROPY_AXIS_TRANSPORT_2026-12-04.json")
    report = json.loads(path.read_text(encoding="utf-8"))
    assert report["status"] == "INDEPENDENT_FINITE_LEVEL_REPLAY; CONTINUUM_LIMIT_OPEN"
    assert report["provenance"]["edge_order_matches_archived_A13"] is True
    assert [row["n"] for row in report["levels"]] == [1, 2, 3, 4]
    assert np.isclose(report["levels"][0]["A"]["relative_anisotropy"], 0.0726032854)
    assert np.isclose(report["levels"][3]["B"]["relative_anisotropy"], 0.0934053802)
    assert np.isclose(report["levels"][0]["metric_cross"], 0.03386615094)
    assert report["axis_transport"]["A"][2]["angles_deg"][1] > 25.0
    assert report["axis_transport"]["B"][1]["axis_assignment"] == [[0, 1], [1, 0], [2, 2]]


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

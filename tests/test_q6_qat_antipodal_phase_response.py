import pytest
import sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "audits"))
import q6_qat_antipodal_phase_response as model

def test_q6_counts_and_cap_support():
    assert model.N_VERTICES == 64
    assert sum(1 for v in range(64) for i in range(6) if not ((v >> i) & 1)) == 192
    a = model.cap_observable()
    assert np.count_nonzero(a > 0) == 7
    assert np.count_nonzero(a < 0) == 7
    assert np.count_nonzero(a == 0) == 50
    assert np.array_equal(a[[v ^ 63 for v in range(64)]], -a)

def test_phase_family_has_nonzero_plaquette_curvature():
    eps = 0.17
    flux = model.plaquette_flux_01(0, eps)
    assert np.isclose(abs(flux), 2 * abs(eps))
    assert not np.isclose(np.exp(1j * flux), 1.0)

def test_antipodal_hamiltonian_covariance():
    eps = 0.13
    s = model.antipode_permutation_matrix()
    assert np.allclose(s @ model.hamiltonian(eps) @ s.T,
                       model.hamiltonian(-eps), atol=1e-12)

def test_gauge_covariance_by_unitary_conjugation():
    eps = 0.09
    alpha = np.linspace(-0.4, 0.7, 64)
    h_gauge = model.gauge_transformed_hamiltonian(eps, alpha)
    d = np.diag(np.exp(1j * alpha))
    expected = d @ model.hamiltonian(eps) @ d.conjugate().T
    assert np.allclose(h_gauge, expected, atol=1e-12)
    assert np.allclose(h_gauge, h_gauge.conjugate().T, atol=1e-12)

def test_polarization_is_odd_under_epsilon_reversal():
    eps = 0.07
    for t in (0.1, 0.3, 0.7):
        assert np.isclose(model.polarization(eps, t),
                          -model.polarization(-eps, t), atol=2e-10)

def test_susceptibility_is_finite_and_not_assumed_nonzero():
    for t in (0.1, 0.3, 0.7):
        assert np.isfinite(model.cap_susceptibility(t))



def test_q6_equator_feec_m1_is_antipodally_invariant():
    from scripts.audit_rgs_q6_equator_triplets import (
        assemble_intrinsic_q6_m1, build_equator_data,
    )
    states = np.array([[((v >> k) & 1) for k in range(6)] for v in range(64)], dtype=int)
    edges = np.array([
        (v, v ^ (1 << k), k)
        for v in range(64) for k in range(6) if v < (v ^ (1 << k))
    ], dtype=int)
    data = build_equator_data(states, edges)
    M1 = assemble_intrinsic_q6_m1(states, edges)
    p, s = data["antipode_edge_permutation"], data["antipode_edge_sign"]
    R = np.zeros((192, 192))
    R[np.arange(192), p] = s
    assert np.linalg.eigvalsh(M1).min() > 0
    assert np.max(np.abs(R.T @ M1 @ R - M1)) < 1e-13


def test_q6_equator_feec_m1_has_only_cross_side_interface_coupling():
    from scripts.audit_rgs_q6_equator_triplets import (
        assemble_intrinsic_q6_m1, build_equator_data,
    )
    states = np.array([[((v >> k) & 1) for k in range(6)] for v in range(64)], dtype=int)
    edges = np.array([
        (v, v ^ (1 << k), k)
        for v in range(64) for k in range(6) if v < (v ^ (1 << k))
    ], dtype=int)
    data = build_equator_data(states, edges)
    M1 = assemble_intrinsic_q6_m1(states, edges)
    lo, hi = data["lower_edges"], data["upper_edges"]
    assert np.max(np.abs(M1[np.ix_(lo, lo)] - (5/3)*np.eye(60))) < 1e-13
    assert np.max(np.abs(M1[np.ix_(hi, hi)] - (5/3)*np.eye(60))) < 1e-13
    cross = M1[np.ix_(lo, hi)]
    assert np.count_nonzero(cross) == 180
    assert np.max(np.abs(cross)) == pytest.approx(1/6)
# PSU--Anti-Twin signed antipodal connection regression tests.
import q6_psu_antitwin_connection_audit as anti_twin


def test_psu_antitwin_signed_chain_and_cochain_intertwining():
    edges, edge_index, squares, square_index, d0, d1 = anti_twin.build_complex()
    p0, p1, p2 = anti_twin.build_antipodal_actions(
        edges, edge_index, squares, square_index
    )
    assert np.array_equal(p0 @ d0, d0 @ p1)
    assert np.array_equal(p1 @ d1.T, d1.T @ p2)
    assert np.array_equal(p0 @ p0, np.eye(64, dtype=np.int64))
    assert np.array_equal(p1 @ p1, np.eye(192, dtype=np.int64))
    assert np.array_equal(p2 @ p2, np.eye(240, dtype=np.int64))


def test_psu_antitwin_connection_and_curvature_signs():
    result = anti_twin.audit()
    assert result["candidate_connection"]["nonzero_edge_count"] == 32
    assert result["connection"]["zero_gauge_residual_max_abs"] == 0
    assert result["curvature"]["nonzero_face_count"] == 32
    assert result["curvature"]["pullback_oddness_residual_max_abs"] == 0
    assert result["curvature"]["anti_twin_residual_max_abs"] == 0
    assert result["all_exact_checks_pass"] is True

# Exercise the 600-cell--2I--Q6 module bridge from the established Q6 Actions
# workflow, because a workflow newly introduced inside this PR is not yet
# available to pull_request runs from the base branch.
def test_600cell_2i_q6_permutation_module_obstruction():
    from audits.q6_600cell_2i_module_bridge import full_audit

    result = full_audit()
    assert result["twoI_and_600_cell"]["twoI_order"] == 120
    assert result["a5_target_q6_antipodal_pair_orbits"] == (15, 15, 30, 30, 30)
    assert result["q6_pair_stabilizer_orders"] == (4, 4, 2, 2, 2)
    assert result["600_cell_antipodal_pairs_A5_equivariant_bijection_to_q6_pairs"] is False
    assert result["complex_intertwiner_space_dimension"] == 240


def test_600cell_and_q6_incidence_graph_degree_obstruction():
    from audits.q6_600cell_incidence_spectrum import full_audit

    result = full_audit()
    assert result["600_cell_vertices"] == 120
    assert result["600_cell_edges"] == 720
    assert result["q6_antipodal_square_pairs"] == 120
    assert result["q6_pair_graph_edges"] == 960
    assert result["600_cell_degree_set"] == (12,)
    assert result["q6_pair_graph_degree_set"] == (16,)
    assert result["graph_isomorphism_obstructed_by_degree"] is True

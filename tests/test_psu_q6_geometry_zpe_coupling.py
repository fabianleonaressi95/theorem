import numpy as np
import pytest

from src.psu_q6_geometry_zpe_coupling import (
    q6_geometry_coupled_stiffness,
    q6_geometry_coupling_operator,
    q6_geometry_gaussian_entanglement,
    q6_geometry_zero_point_energy,
    q6_relative_holonomy_diagnostics,
)


def q6_edges():
    from src.rgs_q6_equivariant_cochains import build_q6_cochain_complex
    # Canonical Q6 T x T edge order: 64 vertices and 192 edges.
    return np.asarray(build_q6_cochain_complex()["edges"], dtype=int)[:, :2].copy()


def su2(axis, angle):
    axis = np.asarray(axis, dtype=float)
    axis = axis / np.linalg.norm(axis)
    sigma = (
        np.array([[0, 1], [1, 0]], dtype=complex),
        np.array([[0, -1j], [1j, 0]], dtype=complex),
        np.array([[1, 0], [0, -1]], dtype=complex),
    )
    generator = sum(axis[k] * sigma[k] for k in range(3))
    return np.cos(angle / 2) * np.eye(2) - 1j * np.sin(angle / 2) * generator


def fixture():
    edges = q6_edges()
    x = np.array([[np.cos(2*np.pi*i/64), np.sin(2*np.pi*i/64),
                   0.02*np.sin(6*np.pi*i/64)] for i in range(64)])
    xp = x.copy()
    xm = x.copy()
    eye = np.eye(2, dtype=complex)
    up = np.repeat(eye[None, :, :], 192, axis=0)
    um = up.copy()
    site = np.repeat(eye[None, :, :], 64, axis=0)
    return xp, xm, edges, up, um, site


def test_identical_geometry_and_connections_give_zero_mismatch_operator():
    xp, xm, edges, up, um, site = fixture()
    result = q6_geometry_coupling_operator(xp, xm, edges, up, um, site, 3.0)
    assert np.allclose(result["coupling_matrix"], 0.0, atol=1e-12)
    assert np.allclose(result["edge_weights"], 0.0, atol=1e-12)


def test_relative_holonomy_detects_connection_mismatch():
    xp, xm, edges, up, um, site = fixture()
    up[:] = su2([0, 0, 1], 0.3)
    result = q6_relative_holonomy_diagnostics(xp, xm, edges, up, um, site)
    assert np.allclose(result["spin_holonomy_angle"], 0.3, atol=1e-10)


def test_edge_strain_detects_surface_metric_mismatch():
    xp, xm, edges, up, um, site = fixture()
    xm[:, 0] *= 1.15
    result = q6_geometry_coupling_operator(xp, xm, edges, up, um, site, 2.0)
    assert np.max(np.abs(result["diagnostics"]["relative_edge_strain"])) > 0
    assert np.linalg.eigvalsh(result["coupling_matrix"]).min() > -1e-9
    assert np.linalg.norm(result["coupling_matrix"]) > 0


def test_operator_is_symmetric_positive_semidefinite_and_has_constant_zero_mode():
    xp, xm, edges, up, um, site = fixture()
    up[:] = su2([1, 0, 0], 0.2)
    result = q6_geometry_coupling_operator(xp, xm, edges, up, um, site, 1.7)
    C = result["coupling_matrix"]
    assert np.allclose(C, C.T)
    eig = np.linalg.eigvalsh(C)
    assert eig.min() >= -1e-9
    assert np.allclose(C @ np.ones(64), 0.0, atol=1e-9)


def test_holonomy_traces_and_coupling_are_invariant_under_independent_site_gauges():
    xp, xm, edges, up, um, site = fixture()
    for e in range(192):
        up[e] = su2([1, 0.3, 0.2], 0.01 * (e + 1))
        um[e] = su2([0.2, 1, 0.4], 0.007 * (e + 1))
    for i in range(64):
        site[i] = su2([0.3, 0.4, 1], 0.013 * (i + 1))
    gplus = np.array([su2([1, 0.2, 0.1], 0.03*i) for i in range(64)])
    gminus = np.array([su2([0.1, 1, 0.2], 0.021*i) for i in range(64)])
    up_g = np.empty_like(up)
    um_g = np.empty_like(um)
    for e, (i, j) in enumerate(edges):
        up_g[e] = gplus[i] @ up[e] @ gplus[j].conj().T
        um_g[e] = gminus[i] @ um[e] @ gminus[j].conj().T
    site_g = np.array([gplus[i] @ site[i] @ gminus[i].conj().T for i in range(64)])
    original = q6_geometry_coupling_operator(xp, xm, edges, up, um, site, 0.9)
    transformed = q6_geometry_coupling_operator(xp, xm, edges, up_g, um_g, site_g, 0.9)
    assert np.allclose(original["diagnostics"]["loop_trace"],
                       transformed["diagnostics"]["loop_trace"], atol=1e-9)
    assert np.allclose(original["coupling_matrix"], transformed["coupling_matrix"],
                       atol=1e-8)


def test_geometry_coupling_enters_zpe_and_generates_face_entanglement():
    xp, xm, edges, up, um, site = fixture()
    up[:] = su2([0, 0, 1], 0.25)
    result = q6_geometry_coupling_operator(xp, xm, edges, up, um, site, 0.02)
    C = result["coupling_matrix"]
    w = np.ones(64)
    K = q6_geometry_coupled_stiffness(w, C)
    assert K.shape == (128, 128)
    assert np.linalg.eigvalsh(K).min() > 0
    assert q6_geometry_zero_point_energy(w, C) > q6_geometry_zero_point_energy(w, np.zeros((64, 64)))
    ent = q6_geometry_gaussian_entanglement(w, C)
    assert ent["entropy_nats"] > 0


def test_invalid_non_su2_link_rejected():
    xp, xm, edges, up, um, site = fixture()
    up[0, 0, 0] = 2.0
    with pytest.raises(ValueError):
        q6_geometry_coupling_operator(xp, xm, edges, up, um, site, 1.0)


def test_invalid_edge_count_rejected():
    xp, xm, edges, up, um, site = fixture()
    with pytest.raises(ValueError):
        q6_geometry_coupling_operator(xp, xm, edges[:191], up, um, site, 1.0)


def test_geometry_zpe_sector_weights_include_the_49_mixed_modes():
    from src.psu_q6_geometry_zpe_coupling import q6_geometry_sector_zpe_weights
    xp, xm, edges, up, um, site = fixture()
    up[:] = su2([0.3, 0.4, 1.0], 0.18)
    C = q6_geometry_coupling_operator(xp, xm, edges, up, um, site, 0.03)["coupling_matrix"]
    frequencies = np.linspace(0.9, 1.4, 64)
    result = q6_geometry_sector_zpe_weights(frequencies, C)
    assert result["face_sector_weights"].shape == (2, 4)
    assert result["sector_names"] == ("1", "7_upper", "7_lower", "49_mixed")
    assert result["face_sector_weights"][:, 3].sum() > 0
    assert result["face_sector_weights"].sum() == pytest.approx(result["total"])

    # Verify that sector traces are computed in the actual orthonormal
    # tensor-product mode basis, rather than contiguous vertex coordinates.
    from src.q6_two_sheet_dirac import q6_mode_basis
    K = q6_geometry_coupled_stiffness(frequencies, C)
    values, vectors = np.linalg.eigh(K)
    root = (vectors * np.sqrt(values)) @ vectors.T
    Q = q6_mode_basis()
    transform = np.zeros((128, 128))
    transform[:64, :64] = Q
    transform[64:, 64:] = Q
    root_modes = transform.T @ root @ transform
    blocks = (np.arange(0, 1), np.arange(1, 8), np.arange(8, 15),
              np.arange(15, 64))
    expected = np.array([
        [0.5 * np.trace(root_modes[np.ix_(64*s + b, 64*s + b)]).real
         for b in blocks] for s in range(2)
    ])
    assert np.allclose(result["face_sector_weights"], expected, atol=1e-10)


def test_qlg_lorentz_connection_adapter_uses_canonical_q6_edges():
    from src.psu_q6_geometry_zpe_coupling import q6_geometry_coupling_from_lorentz_connection
    xp, xm, edges, up, um, site = fixture()
    omega = np.zeros((2, 192, 4, 4, 4), dtype=float)
    result = q6_geometry_coupling_from_lorentz_connection(
        xp, xm, omega, site, coupling_scale=1.0, barbero_immirzi=1.0
    )
    assert result["canonical_q6_edges"].shape == (192, 2)
    assert result["connection_link_diagnostics"]["spin_links"].shape == (2, 192, 2, 2)
    assert np.allclose(result["coupling_matrix"], 0.0, atol=1e-12)

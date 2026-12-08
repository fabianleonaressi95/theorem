"""Gauge-covariant Q6 face mismatch -> positive ZPE coupling operator.

This is an effective, explicitly parameterized bridge. SU(2) links are
assumed to be supplied on each face in a common time-gauge representation.
The site map S_i is the residual orientation-preserving spin-frame
identification after the geometric normal reversal has been treated
separately (e.g. by the Pin construction). S_i is NOT the Pin reflection.
"""
from __future__ import annotations

import numpy as np


def _su2_batch(value, shape, name, tol=1e-9):
    a = np.asarray(value, dtype=complex)
    if a.shape != shape or not np.all(np.isfinite(a)):
        raise ValueError(f"{name} must be finite with shape {shape}")
    eye = np.eye(2, dtype=complex)
    for matrix in a.reshape((-1, 2, 2)):
        if not np.allclose(matrix.conj().T @ matrix, eye, atol=tol, rtol=tol):
            raise ValueError(f"{name} contains a non-unitary matrix")
        if not np.isclose(np.linalg.det(matrix), 1.0, atol=tol, rtol=tol):
            raise ValueError(f"{name} matrices must lie in SU(2)")
    return a


def _q6_geometry(positions_plus, positions_minus, edges):
    xp = np.asarray(positions_plus, dtype=float)
    xm = np.asarray(positions_minus, dtype=float)
    edge = np.asarray(edges, dtype=int)
    if xp.shape != (64, 3) or xm.shape != (64, 3):
        raise ValueError("each face embedding must have shape (64,3)")
    if edge.shape != (192, 2):
        raise ValueError("Q6 edge list must have shape (192,2)")
    if not np.all(np.isfinite(xp)) or not np.all(np.isfinite(xm)):
        raise ValueError("embeddings must be finite")
    if np.any(edge < 0) or np.any(edge >= 64) or np.any(edge[:, 0] == edge[:, 1]):
        raise ValueError("edges must join distinct Q6 vertices in [0,63]")
    canonical = np.sort(edge, axis=1)
    if len({tuple(row) for row in canonical}) != 192:
        raise ValueError("edge list must contain 192 distinct undirected edges")
    dp = xp[edge[:, 0]] - xp[edge[:, 1]]
    dm = xm[edge[:, 0]] - xm[edge[:, 1]]
    lp = np.linalg.norm(dp, axis=1)
    lm = np.linalg.norm(dm, axis=1)
    if np.any(lp <= 1e-12) or np.any(lm <= 1e-12):
        raise ValueError("all face edge lengths must be positive")
    return xp, xm, edge, lp, lm


def q6_relative_holonomy_diagnostics(
    positions_plus, positions_minus, edges, links_plus, links_minus,
    face_spin_identifications, tolerance=1e-9,
):
    """Compute gauge-invariant two-face edge-loop conjugacy data.

    Convention: U_s[e] maps spinors at vertex j to i for oriented edge
    (i,j). S_i maps minus-face spin-frame components to plus-face components.
    The closed loop based at plus vertex i is
       W_e = U+_(i<-j) S_j U-_(j<-i) S_i^{-1}.
    Under independent site gauge transformations g_i^s, W_e transforms by
    conjugation with g_i^+, hence Tr(W_e) is invariant.
    """
    _, _, edge, lp, lm = _q6_geometry(positions_plus, positions_minus, edges)
    up = _su2_batch(links_plus, (192, 2, 2), "links_plus", tolerance)
    um = _su2_batch(links_minus, (192, 2, 2), "links_minus", tolerance)
    site = _su2_batch(face_spin_identifications, (64, 2, 2),
                      "face_spin_identifications", tolerance)
    traces = np.empty(192, dtype=float)
    angles = np.empty(192, dtype=float)
    for e, (i, j) in enumerate(edge):
        loop = up[e] @ site[j] @ um[e].conj().T @ site[i].conj().T
        tr = np.trace(loop)
        if abs(tr.imag) > 100 * tolerance:
            raise ArithmeticError("SU(2) loop trace should be real")
        traces[e] = float(tr.real)
        angles[e] = 2.0 * np.arccos(np.clip(traces[e] / 2.0, -1.0, 1.0))
    mean_length = 0.5 * (lp + lm)
    strain = (lp - lm) / mean_length
    return {
        "loop_trace": traces,
        "spin_holonomy_angle": angles,
        "edge_length_plus": lp,
        "edge_length_minus": lm,
        "relative_edge_strain": strain,
        "edge_start_vertices": edge[:, 0].copy(),
        "gauge_invariant": True,
        "loop_convention": "Uplus(i<-j) S(j) Uminus(j<-i) S(i)^-1",
    }


def q6_geometry_coupling_operator(
    positions_plus, positions_minus, edges, links_plus, links_minus,
    face_spin_identifications, coupling_scale, tolerance=1e-9,
):
    """Build C=B.T diag(w_e) B, a PSD 64x64 face-coupling stiffness.

    w_e = coupling_scale * (theta_e^2 + strain_e^2), where theta_e is the
    principal SU(2) loop angle and strain_e is the relative edge-length
    mismatch. coupling_scale has units of frequency squared in mass-normalized
    oscillator coordinates. C is a graph-Laplacian coupling, not a derived
    fundamental action coefficient.
    """
    scale = float(coupling_scale)
    if not np.isfinite(scale) or scale <= 0:
        raise ValueError("coupling_scale must be finite and positive")
    diagnostics = q6_relative_holonomy_diagnostics(
        positions_plus, positions_minus, edges, links_plus, links_minus,
        face_spin_identifications, tolerance,
    )
    edge = np.asarray(edges, dtype=int)
    theta = diagnostics["spin_holonomy_angle"]
    strain = diagnostics["relative_edge_strain"]
    weights = scale * (theta * theta + strain * strain)
    incidence = np.zeros((192, 64), dtype=float)
    incidence[np.arange(192), edge[:, 0]] = 1.0
    incidence[np.arange(192), edge[:, 1]] = -1.0
    C = incidence.T @ (weights[:, None] * incidence)
    C = 0.5 * (C + C.T)
    eig = np.linalg.eigvalsh(C)
    if eig.min() < -100 * tolerance:
        raise ArithmeticError("geometry-derived coupling lost positive semidefiniteness")
    return {
        "coupling_matrix": C,
        "edge_weights": weights,
        "incidence_matrix": incidence,
        "eigenvalues": eig,
        "rank_tolerance": tolerance,
        "diagnostics": diagnostics,
        "construction": "B.T @ diag(scale*(theta^2+strain^2)) @ B",
    }


def q6_geometry_coupled_stiffness(frequencies, coupling_matrix):
    """Build the 128x128 two-face stiffness with a general PSD C."""
    w = np.asarray(frequencies, dtype=float)
    C = np.asarray(coupling_matrix, dtype=float)
    if w.shape != (64,) or not np.all(np.isfinite(w)) or np.any(w <= 0):
        raise ValueError("frequencies must be 64 finite positive values")
    if C.shape != (64, 64) or not np.all(np.isfinite(C)):
        raise ValueError("coupling_matrix must be finite with shape (64,64)")
    if not np.allclose(C, C.T, atol=1e-10, rtol=1e-10):
        raise ValueError("coupling_matrix must be symmetric")
    if np.linalg.eigvalsh(C).min() < -1e-9:
        raise ValueError("coupling_matrix must be positive semidefinite")
    D = np.diag(w * w)
    return np.block([[D + C, -C], [-C, D + C]])


def q6_geometry_zero_point_energy(frequencies, coupling_matrix, hbar=1.0):
    """Return finite-model E0=(hbar/2) Tr sqrt(K_geometry)."""
    h = float(hbar)
    if not np.isfinite(h) or h <= 0:
        raise ValueError("hbar must be finite and positive")
    K = q6_geometry_coupled_stiffness(frequencies, coupling_matrix)
    return float(0.5 * h * np.sqrt(np.linalg.eigvalsh(K)).sum())


def q6_geometry_gaussian_entanglement(frequencies, coupling_matrix, hbar=1.0):
    """Return Gaussian face entropy and symplectic eigenvalues for general C."""
    h = float(hbar)
    if not np.isfinite(h) or h <= 0:
        raise ValueError("hbar must be finite and positive")
    K = q6_geometry_coupled_stiffness(frequencies, coupling_matrix)
    values, vectors = np.linalg.eigh(K)
    if values.min() <= 0:
        raise ValueError("full oscillator stiffness must be positive definite")
    root = (vectors * np.sqrt(values)) @ vectors.T
    invroot = (vectors * (1.0 / np.sqrt(values))) @ vectors.T
    Q = 0.5 * h * invroot
    P = 0.5 * h * root
    Qp, Pp = Q[:64, :64], P[:64, :64]
    qvals, qvecs = np.linalg.eigh(Qp)
    qhalf = (qvecs * np.sqrt(qvals)) @ qvecs.T
    sym2 = qhalf @ Pp @ qhalf
    sym2 = 0.5 * (sym2 + sym2.T)
    nu = np.sqrt(np.maximum(np.linalg.eigvalsh(sym2), 0.0))
    occupation = np.maximum(nu / h - 0.5, 0.0)
    logn = np.zeros_like(occupation)
    mask = occupation > 0
    logn[mask] = occupation[mask] * np.log(occupation[mask])
    entropy = (occupation + 1.0) * np.log1p(occupation) - logn
    return {"symplectic_eigenvalues": nu, "entropy_nats": float(entropy.sum()),
            "reduced_position_covariance": Qp,
            "reduced_momentum_covariance": Pp}


def q6_geometry_sector_zpe_weights(frequencies, coupling_matrix, hbar=1.0):
    """Project Tr(sqrt(K)) onto the full 1+7+7+49 basis, face by face.

    These are diagonal-block traces in the declared Q6 basis, not separately
    conserved energies. Off-diagonal sector mixing remains in sqrt(K).
    """
    h = float(hbar)
    if not np.isfinite(h) or h <= 0:
        raise ValueError("hbar must be finite and positive")
    K = q6_geometry_coupled_stiffness(frequencies, coupling_matrix)
    values, vectors = np.linalg.eigh(K)
    if values.min() <= 0:
        raise ValueError("full oscillator stiffness must be positive definite")
    root = (vectors * np.sqrt(values)) @ vectors.T

    # The 1+7+7+49 decomposition is a tensor-product mode basis, not the
    # standard coordinate partition. Project both face blocks into that
    # orthonormal basis before taking sector traces.
    from src.q6_two_sheet_dirac import q6_mode_basis
    mode_basis = q6_mode_basis()
    transform = np.zeros((128, 128), dtype=float)
    transform[:64, :64] = mode_basis
    transform[64:, 64:] = mode_basis
    root_modes = transform.T @ root @ transform

    sectors = (np.arange(0, 1), np.arange(1, 8), np.arange(8, 15),
               np.arange(15, 64))
    weights = np.zeros((2, 4), dtype=float)
    for face in range(2):
        for sector, indices in enumerate(sectors):
            idx = 64 * face + indices
            weights[face, sector] = 0.5 * h * np.trace(root_modes[np.ix_(idx, idx)]).real
    return {"sector_names": ("1", "7_upper", "7_lower", "49_mixed"),
            "face_sector_weights": weights, "total": float(weights.sum())}


def q6_geometry_coupling_from_lorentz_connection(
    positions_plus, positions_minus, lorentz_connection_lower,
    face_spin_identifications, coupling_scale, barbero_immirzi=1.0,
):
    """End-to-end adapter from sampled QLG Lorentz connection to C_geometry.

    Uses the repository's canonical Q6 edge ordering and the existing
    time-gauge Ashtekar-Barbero SU(2) link derivation. The Lorentz connection
    samples must already be evaluated at the corresponding edge midpoints.
    """
    from src.rgs_q6_equivariant_cochains import build_q6_cochain_complex
    from src.q6_two_sheet_dirac import derive_q6_spin_links_from_lorentz_connection

    xp = np.asarray(positions_plus, dtype=float)
    xm = np.asarray(positions_minus, dtype=float)
    if xp.shape != (64, 3) or xm.shape != (64, 3):
        raise ValueError("each face embedding must have shape (64,3)")
    edges_full = np.asarray(build_q6_cochain_complex()["edges"], dtype=int)
    if edges_full.shape != (192, 3):
        raise ArithmeticError("canonical Q6 edge table must have shape (192,3)")
    edges = edges_full[:, :2].copy()
    derived = derive_q6_spin_links_from_lorentz_connection(
        np.stack((xp, xm)), lorentz_connection_lower,
        barbero_immirzi=barbero_immirzi,
    )
    result = q6_geometry_coupling_operator(
        xp, xm, edges, derived["spin_links"][0], derived["spin_links"][1],
        face_spin_identifications, coupling_scale,
    )
    result["canonical_q6_edges"] = edges
    result["connection_link_diagnostics"] = derived
    result["connection_source"] = "q6_two_sheet_dirac.derive_q6_spin_links_from_lorentz_connection"
    return result

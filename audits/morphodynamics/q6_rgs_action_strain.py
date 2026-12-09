"""RGS coframe-action strain modes and a Berry loop derived from its Hessian.

Evidence boundary:
* The archived A13 action does NOT contain the scalar metric-edge term used
  below (see q6_mqm_metric_reference.a13_action_derivation_audit).
* We therefore define an explicit candidate extension
      E(S) = 1/2 sum_e log(||exp(S) C_e|| / ||C_e||)^2,
  where C_e are the raw four-component RGS/PSU coframes.
* The Hessian at S=0 is exactly Q.T @ Q, with
      Q[e,a] = C_e.T E_a C_e / ||C_e||^2.
  Its eigenvectors, not hand-picked Cartesian strains, define the probe modes.

This is a finite-seed variational candidate, not a derivation from the
currently implemented A13 action and not a physical calibration.
"""
from __future__ import annotations

import numpy as np
from scipy.linalg import eigh, expm

from src.rgs_seed_64_reconstruction import load_rgs_seed_data
from audits.morphodynamics.q6_mqm_symmetry import q6_edges
from audits.morphodynamics.q6_quantum_geometry import q6_incidence
from audits.morphodynamics.q6_mqm_metric_reference import a13_action_derivation_audit


def symmetric_4d_basis():
    """Frobenius-orthonormal basis of Sym(4), dimension ten."""
    basis = []
    for i in range(4):
        item = np.zeros((4, 4))
        item[i, i] = 1.0
        basis.append(item)
    for i in range(4):
        for j in range(i + 1, 4):
            item = np.zeros((4, 4))
            item[i, j] = item[j, i] = 1.0 / np.sqrt(2.0)
            basis.append(item)
    return np.asarray(basis)


def raw_rgs_coframes(coordinates=None):
    """C_e=(X_v-X_u, |X_v|-|X_u|) in canonical Q6 edge order."""
    X = load_rgs_seed_data().coordinates if coordinates is None else np.asarray(coordinates, dtype=float)
    if X.shape != (64, 3) or not np.all(np.isfinite(X)):
        raise ValueError("coordinates must be a finite 64x3 RGS seed")
    radii = np.linalg.norm(X, axis=1)
    C = np.asarray([
        np.r_[X[v] - X[u], radii[v] - radii[u]]
        for u, v, _ in q6_edges()
    ], dtype=float)
    if C.shape != (192, 4) or np.any(np.linalg.norm(C, axis=1) <= 1e-14):
        raise ValueError("RGS raw coframes must be 192 nonzero vectors in R^4")
    return C


def strain_response_matrix(coframes=None):
    """Jacobian of log edge lengths with respect to orthonormal Sym(4) strain."""
    C = raw_rgs_coframes() if coframes is None else np.asarray(coframes, dtype=float)
    if C.shape != (192, 4) or not np.all(np.isfinite(C)):
        raise ValueError("coframes must be a finite 192x4 array")
    basis = symmetric_4d_basis()
    norms2 = np.einsum("ei,ei->e", C, C)
    return np.einsum("ei,aij,ej->ea", C, basis, C, optimize=True) / norms2[:, None]


def strain_action_hessian(coframes=None):
    """Exact Hessian at S=0 of the declared quadratic log-length action."""
    Q = strain_response_matrix(coframes)
    H = Q.T @ Q
    return 0.5 * (H + H.T)


def derived_strain_modes(coframes=None):
    """Return ordered principal Sym(4) strain modes and Hessian eigenvalues."""
    basis = symmetric_4d_basis()
    H = strain_action_hessian(coframes)
    values, vectors = eigh(H)
    modes = []
    for k in range(len(values)):
        coeff = vectors[:, k].copy()
        pivot = int(np.argmax(np.abs(coeff)))
        if coeff[pivot] < 0:
            coeff *= -1.0
        modes.append(np.einsum("a,aij->ij", coeff, basis))
    return {
        "hessian": H,
        "eigenvalues": values,
        "modes": np.asarray(modes),
        "response_rank": int(np.linalg.matrix_rank(H, tol=1e-10)),
        "action": "E(S)=0.5*sum_e log(||exp(S) C_e||/||C_e||)^2",
        "classification": "exact Hessian of an explicit candidate RGS coframe metric action",
        "a13_status": a13_action_derivation_audit(),
    }


def action_derived_metric_hamiltonian(theta, *, amplitude=0.04,
                                      mode_indices=(0, 3), coframes=None):
    """Weighted Q6 Laplacian along two Hessian-derived Sym(4) modes."""
    if not np.isfinite(amplitude) or amplitude < 0:
        raise ValueError("amplitude must be finite and nonnegative")
    if len(mode_indices) != 2 or mode_indices[0] == mode_indices[1]:
        raise ValueError("two distinct Hessian mode indices are required")
    C = raw_rgs_coframes() if coframes is None else np.asarray(coframes, dtype=float)
    result = derived_strain_modes(C)
    modes = result["modes"]
    i, j = (int(mode_indices[0]), int(mode_indices[1]))
    if min(i, j) < 0 or max(i, j) >= len(modes):
        raise ValueError("mode index outside the ten-dimensional strain space")
    S = amplitude * (np.cos(theta) * modes[i] + np.sin(theta) * modes[j])
    F = expm(S)
    deformed = C @ F.T
    lengths = np.linalg.norm(deformed, axis=1)
    if np.any(lengths <= 1e-14):
        raise ValueError("strain loop collapsed a raw RGS coframe")
    ell_rms = float(np.sqrt(np.mean(lengths ** 2)))
    weights = ell_rms / lengths
    B = q6_incidence()
    return (B * weights) @ B.T


def action_derived_berry_holonomy(*, band_index=8, amplitude=0.04,
                                  steps=240, mode_indices=(0, 3),
                                  gap_tolerance=1e-9, overlap_tolerance=1e-4):
    """Wilson phase for a loop whose strain directions come from the action Hessian."""
    if steps < 8 or band_index < 0:
        raise ValueError("steps must be >=8 and band_index nonnegative")
    vectors = []
    minimum_gap = np.inf
    minimum_overlap = 1.0
    for k in range(steps):
        theta = 2.0 * np.pi * k / steps
        H = action_derived_metric_hamiltonian(
            theta, amplitude=amplitude, mode_indices=mode_indices
        )
        values, states = eigh(H)
        if band_index >= len(values):
            raise ValueError("band_index outside spectrum")
        adjacent = []
        if band_index > 0:
            adjacent.append(values[band_index] - values[band_index - 1])
        if band_index + 1 < len(values):
            adjacent.append(values[band_index + 1] - values[band_index])
        if adjacent:
            minimum_gap = min(minimum_gap, float(min(adjacent)))
        vectors.append(states[:, band_index].astype(complex))
    if minimum_gap <= gap_tolerance:
        raise ValueError(f"selected eigenline is not isolated: minimum gap={minimum_gap:.6g}")
    product = 1.0 + 0.0j
    for k, state in enumerate(vectors):
        overlap = np.vdot(state, vectors[(k + 1) % steps])
        magnitude = abs(overlap)
        minimum_overlap = min(minimum_overlap, float(magnitude))
        if magnitude <= overlap_tolerance:
            raise ValueError(f"neighbor overlap below tolerance: {magnitude:.6g}")
        product *= overlap / magnitude
    phase = float((-np.angle(product) + np.pi) % (2 * np.pi) - np.pi)
    modes = derived_strain_modes()["modes"]
    return {
        "schema": "q6-rgs-action-derived-berry/v1",
        "band_index": int(band_index),
        "amplitude": float(amplitude),
        "steps": int(steps),
        "mode_indices": [int(mode_indices[0]), int(mode_indices[1])],
        "hessian_eigenvalues": derived_strain_modes()["eigenvalues"].tolist(),
        "minimum_spectral_gap": float(minimum_gap),
        "minimum_neighbor_overlap": float(minimum_overlap),
        "berry_phase_radians": phase,
        "berry_phase_pi_units": phase / np.pi,
        "mode_generators": [modes[int(mode_indices[0])].tolist(),
                            modes[int(mode_indices[1])].tolist()],
        "classification": (
            "finite-seed holonomy on Hessian-derived modes of a candidate "
            "coframe metric action; not derived from current A13 action"
        ),
    }

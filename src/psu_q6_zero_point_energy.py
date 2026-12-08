"""Zero-point energy and Gaussian entanglement for coupled two-face Q6 modes.

Model:
 H = 1/2 p^T p + 1/2 q^T K q,
 K = [[diag(w^2)+kappa I, -kappa I],
      [-kappa I, diag(w^2)+kappa I]].

Units are chosen so oscillator masses are one. hbar is explicit.
The bare vacuum energy is not a renormalized cosmological constant.
"""
from __future__ import annotations

import numpy as np


def _frequencies(values):
    w = np.asarray(values, dtype=float)
    if w.shape != (64,) or not np.all(np.isfinite(w)) or np.any(w <= 0):
        raise ValueError("frequencies must be 64 finite positive values")
    return w


def coupled_q6_stiffness(frequencies, coupling):
    """Return the positive 128x128 stiffness matrix for the two faces."""
    w = _frequencies(frequencies)
    kappa = float(coupling)
    if not np.isfinite(kappa) or kappa < 0:
        raise ValueError("coupling must be finite and nonnegative")
    diagonal = np.diag(w * w)
    identity = np.eye(64)
    return np.block([
        [diagonal + kappa * identity, -kappa * identity],
        [-kappa * identity, diagonal + kappa * identity],
    ])


def _positive_spectral_root(matrix, tolerance=1e-12):
    values, vectors = np.linalg.eigh(matrix)
    if values.min() <= tolerance:
        raise ValueError("stiffness matrix must be strictly positive definite")
    root = (vectors * np.sqrt(values)) @ vectors.T
    inverse_root = (vectors * (1.0 / np.sqrt(values))) @ vectors.T
    return values, root, inverse_root


def q6_zero_point_energy(frequencies, coupling=0.0, hbar=1.0):
    """Return E0=(hbar/2) Tr sqrt(K), with mass-normalized coordinates."""
    hbar = float(hbar)
    if not np.isfinite(hbar) or hbar <= 0:
        raise ValueError("hbar must be finite and positive")
    K = coupled_q6_stiffness(frequencies, coupling)
    eigenvalues = np.linalg.eigvalsh(K)
    return float(0.5 * hbar * np.sqrt(eigenvalues).sum())


def q6_vacuum_energy_shift(frequencies, coupling, hbar=1.0):
    """Coupled minus uncoupled vacuum energy; finite for this finite model."""
    return q6_zero_point_energy(frequencies, coupling, hbar) - q6_zero_point_energy(
        frequencies, 0.0, hbar
    )


def q6_gaussian_face_entanglement(frequencies, coupling, hbar=1.0):
    """Ground-state entanglement entropy between + and - oscillator sets.

    Returns the 64 symplectic eigenvalues of the reduced covariance matrix
    and its von Neumann entropy. Coordinates are mass-normalized and hbar is
    explicit; vacuum symplectic eigenvalues equal hbar/2.
    """
    hbar = float(hbar)
    if not np.isfinite(hbar) or hbar <= 0:
        raise ValueError("hbar must be finite and positive")
    K = coupled_q6_stiffness(frequencies, coupling)
    _, root, inverse_root = _positive_spectral_root(K)
    Q = 0.5 * hbar * inverse_root
    P = 0.5 * hbar * root
    Q_plus = Q[:64, :64]
    P_plus = P[:64, :64]
    # QP is similar to a symmetric positive matrix; use its symmetric form.
    qroot_vals, qroot_vecs = np.linalg.eigh(Q_plus)
    if qroot_vals.min() <= 0:
        raise ArithmeticError("reduced position covariance is not positive")
    Qp_half = (qroot_vecs * np.sqrt(qroot_vals)) @ qroot_vecs.T
    symplectic_squared = Qp_half @ P_plus @ Qp_half
    symplectic_squared = 0.5 * (symplectic_squared + symplectic_squared.T)
    nu = np.sqrt(np.linalg.eigvalsh(symplectic_squared))
    nu = np.maximum(nu, 0.5 * hbar)
    occupation = nu / hbar - 0.5
    entropy_terms = (occupation + 1.0) * np.log1p(occupation) - (
        occupation * np.log(occupation, where=occupation > 0,
                            out=np.zeros_like(occupation))
    )
    return {"symplectic_eigenvalues": nu, "entropy_nats": float(entropy_terms.sum()),
            "reduced_position_covariance": Q_plus,
            "reduced_momentum_covariance": P_plus}


def q6_sector_vacuum_energy_weights(frequencies, coupling=0.0, hbar=1.0):
    """Project the full vacuum-energy operator onto 1+7+7+49 Q6 sectors.

    These are diagonal-block traces in the declared Q6 basis, not independent
    subsystem energies; off-diagonal mode mixing remains in sqrt(K).
    """
    w = _frequencies(frequencies)
    hbar = float(hbar)
    if not np.isfinite(hbar) or hbar <= 0:
        raise ValueError("hbar must be finite and positive")
    K = coupled_q6_stiffness(w, coupling)
    _, vectors = np.linalg.eigh(K)
    root = (vectors * np.sqrt(np.linalg.eigvalsh(K))) @ vectors.T
    # Basis indices for each face: 0; 1..7; 8..14; 15..63.
    groups = (np.arange(0, 1), np.arange(1, 8), np.arange(8, 15),
              np.arange(15, 64))
    weights = np.zeros((2, 4), dtype=float)
    for face in range(2):
        offset = 64 * face
        for sector, indices in enumerate(groups):
            idx = offset + indices
            weights[face, sector] = 0.5 * hbar * np.trace(root[np.ix_(idx, idx)]).real
    return {"sector_names": ("1", "7_upper", "7_lower", "49_mixed"),
            "face_sector_weights": weights,
            "total": float(weights.sum())}

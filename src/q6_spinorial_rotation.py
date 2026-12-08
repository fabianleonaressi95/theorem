"""Spin-1/2 lift of spatial rotations for the Q6/PSU Dirac sector.

This module isolates the SU(2) double cover from the geometric two-face
involution. A 2*pi rotation acts as -I on spinors; a 4*pi rotation acts as
+I. This does not identify a face reversal with a 2*pi rotation.
"""
from __future__ import annotations

import numpy as np


def pauli_matrices():
    """Return sigma_x, sigma_y, sigma_z."""
    return (
        np.array([[0, 1], [1, 0]], dtype=complex),
        np.array([[0, -1j], [1j, 0]], dtype=complex),
        np.array([[1, 0], [0, -1]], dtype=complex),
    )


def spinor_rotation(axis, angle, tolerance=1e-12):
    """Return U=exp(-i angle axis.sigma/2) for a unit spatial axis."""
    n = np.asarray(axis, dtype=float)
    theta = float(angle)
    tol = float(tolerance)
    if n.shape != (3,) or not np.all(np.isfinite(n)):
        raise ValueError("axis must be a finite three-vector")
    if not np.isfinite(theta):
        raise ValueError("angle must be finite")
    if not np.isfinite(tol) or tol <= 0:
        raise ValueError("tolerance must be positive and finite")
    norm = float(np.linalg.norm(n))
    if norm <= tol:
        raise ValueError("rotation axis must be nonzero")
    n = n / norm
    sigma = pauli_matrices()
    generator = sum(n[k] * sigma[k] for k in range(3))
    return np.cos(theta / 2.0) * np.eye(2) - 1j * np.sin(theta / 2.0) * generator


def so3_rotation(axis, angle):
    """Rodrigues rotation matrix associated with the spatial rotation."""
    n = np.asarray(axis, dtype=float)
    theta = float(angle)
    if n.shape != (3,) or not np.all(np.isfinite(n)):
        raise ValueError("axis must be a finite three-vector")
    if not np.isfinite(theta):
        raise ValueError("angle must be finite")
    norm = float(np.linalg.norm(n))
    if norm <= 1e-12:
        raise ValueError("rotation axis must be nonzero")
    x, y, z = n / norm
    c, s, q = np.cos(theta), np.sin(theta), 1.0 - np.cos(theta)
    return np.array([
        [c + x*x*q, x*y*q - z*s, x*z*q + y*s],
        [y*x*q + z*s, c + y*y*q, y*z*q - x*s],
        [z*x*q - y*s, z*y*q + x*s, c + z*z*q],
    ], dtype=float)


def spinor_adjoint_rotation(axis, angle):
    """Recover the SO(3) action from U sigma_j U^dagger."""
    U = spinor_rotation(axis, angle)
    sigma = pauli_matrices()
    result = np.empty((3, 3), dtype=float)
    for j in range(3):
        transformed = U @ sigma[j] @ U.conj().T
        for i in range(3):
            result[i, j] = 0.5 * np.trace(sigma[i] @ transformed).real
    return result


def two_face_exchange_operator():
    """Swap the geometric face label on C^2_face; no spin rotation involved."""
    return np.array([[0, 1], [1, 0]], dtype=complex)


def spin_central_element():
    """The nontrivial central element -I in the spin-1/2 representation."""
    return -np.eye(2, dtype=complex)

"""Quaternion/Jones baseline for an air-to-ground photon-link model.

This module separates (i) rigid-body attitude, (ii) polarization SU(2)
transformations, and (iii) a stochastic polarization channel. It is a
mathematical baseline, not a reconstruction of any particular experiment.
No atom-ion absorption or entanglement operation is modeled here.
"""
from __future__ import annotations

import numpy as np


def _real_array(value, shape, name):
    arr = np.asarray(value, dtype=float)
    if arr.shape != shape or not np.all(np.isfinite(arr)):
        raise ValueError(f"{name} must be a finite array with shape {shape}")
    return arr


def quaternion_normalize(q):
    """Normalize q=(w,x,y,z); reject the zero quaternion."""
    q = _real_array(q, (4,), "q")
    norm = float(np.linalg.norm(q))
    if norm <= 1e-15:
        raise ValueError("zero quaternion has no rotation")
    return q / norm


def quaternion_conjugate(q):
    q = _real_array(q, (4,), "q")
    return np.array([q[0], -q[1], -q[2], -q[3]], dtype=float)


def quaternion_multiply(p, q):
    """Hamilton product, scalar-first convention."""
    p = _real_array(p, (4,), "p")
    q = _real_array(q, (4,), "q")
    a, b, c, d = p
    e, f, g, h = q
    return np.array([
        a*e - b*f - c*g - d*h,
        a*f + b*e + c*h - d*g,
        a*g - b*h + c*e + d*f,
        a*h + b*g - c*f + d*e,
    ], dtype=float)


def quaternion_rotate(q, vector):
    """Rotate a real 3-vector by q v q^{-1}."""
    q = quaternion_normalize(q)
    v = _real_array(vector, (3,), "vector")
    pure = np.r_[0.0, v]
    rotated = quaternion_multiply(
        quaternion_multiply(q, pure), quaternion_conjugate(q)
    )
    return rotated[1:]


def quaternion_to_su2(q):
    """Return U(q)=w I - i(x sigma_x+y sigma_y+z sigma_z)."""
    w, x, y, z = quaternion_normalize(q)
    return np.array([
        [w - 1j*z, -y - 1j*x],
        [y - 1j*x, w + 1j*z],
    ], dtype=complex)


def validate_density_matrix(rho, atol=1e-10):
    """Validate a 2x2 density matrix (Hermitian, PSD, unit trace)."""
    rho = np.asarray(rho, dtype=complex)
    if rho.shape != (2, 2) or not np.all(np.isfinite(rho)):
        raise ValueError("rho must be a finite 2x2 complex matrix")
    if not np.allclose(rho, rho.conj().T, atol=atol):
        raise ValueError("rho must be Hermitian")
    if not np.isclose(np.trace(rho), 1.0, atol=atol):
        raise ValueError("rho must have unit trace")
    if np.min(np.linalg.eigvalsh(rho)) < -atol:
        raise ValueError("rho must be positive semidefinite")
    return rho


def apply_jones_quaternion(rho, q):
    """Apply a unitary polarization transformation to a density matrix."""
    rho = validate_density_matrix(rho)
    unitary = quaternion_to_su2(q)
    return unitary @ rho @ unitary.conj().T


def apply_pauli_channel(rho, probabilities):
    """Apply a trace-preserving Pauli channel with (I,X,Y,Z) probabilities."""
    rho = validate_density_matrix(rho)
    p = _real_array(probabilities, (4,), "probabilities")
    if np.any(p < 0.0) or not np.isclose(np.sum(p), 1.0, atol=1e-12):
        raise ValueError("Pauli probabilities must be nonnegative and sum to 1")
    identity = np.eye(2, dtype=complex)
    paulis = (
        identity,
        np.array([[0, 1], [1, 0]], dtype=complex),
        np.array([[0, -1j], [1j, 0]], dtype=complex),
        np.array([[1, 0], [0, -1]], dtype=complex),
    )
    out = sum(prob * (op @ rho @ op.conj().T)
              for prob, op in zip(p, paulis))
    return out


def link_survival_probability(loss_db):
    """Convert a power-loss figure in dB to a transmission probability."""
    loss_db = float(loss_db)
    if not np.isfinite(loss_db) or loss_db < 0.0:
        raise ValueError("loss_db must be finite and nonnegative")
    return float(10.0 ** (-loss_db / 10.0))


def run_baseline():
    """Deterministic sanity audit; all numerical inputs are illustrative."""
    q_attitude = quaternion_normalize([0.9238795325, 0.0, 0.0, 0.3826834324])
    q_polarization = quaternion_normalize([0.9659258263, 0.2588190451, 0.0, 0.0])
    rho_in = np.array([[1.0, 0.0], [0.0, 0.0]], dtype=complex)

    u = quaternion_to_su2(q_polarization)
    rho_out = apply_jones_quaternion(rho_in, q_polarization)
    rho_channel = apply_pauli_channel(rho_out, [0.97, 0.01, 0.01, 0.01])
    survival = link_survival_probability(55.0)

    return {
        "status": "PASS",
        "epistemic_status": "NUMERIC_BASELINE_ONLY",
        "attitude_rotation_norm": float(np.linalg.norm(
            quaternion_rotate(q_attitude, [1.0, 0.0, 0.0]))),
        "su2_unitarity_residual": float(np.linalg.norm(
            u.conj().T @ u - np.eye(2))),
        "su2_determinant_residual": float(abs(np.linalg.det(u) - 1.0)),
        "density_trace_residual": float(abs(np.trace(rho_channel) - 1.0)),
        "density_hermiticity_residual": float(np.linalg.norm(
            rho_channel - rho_channel.conj().T)),
        "density_min_eigenvalue": float(np.min(
            np.linalg.eigvalsh(rho_channel))),
        "illustrative_55_db_survival_probability": survival,
        "not_established": [
            "experimental polarization data or fitted channel parameters",
            "aircraft attitude time series or pointing-error model",
            "atmospheric turbulence and adaptive-optics transfer function",
            "q-plate spin-orbit conversion model",
            "photon-to-ytterbium-ion interaction or state-transfer map",
            "entanglement distribution or quantum-repeater operation",
            "a physical identification of the 64 Q6 states",
        ],
    }


if __name__ == "__main__":
    import json
    result = run_baseline()
    print(json.dumps(result, indent=2, sort_keys=True))
    checks = [
        result["su2_unitarity_residual"],
        result["su2_determinant_residual"],
        result["density_trace_residual"],
        result["density_hermiticity_residual"],
    ]
    if max(checks) > 1e-10 or result["density_min_eigenvalue"] < -1e-10:
        raise SystemExit("quaternion-photon-ion baseline audit failed")

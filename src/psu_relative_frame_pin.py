"""Relative Lorentz-frame identification and Pin lift for PSU face reversal.

The two oriented faces share an embedded support. In an adapted orthonormal
frame, reversing only the spacelike normal is an O(1,3) reflection with
determinant -1. It is not an element of SO^+(1,3), and therefore has no Spin
lift by itself. This module constructs its Clifford Pin representative.

A general proper Lorentz part is classified but is not assigned a Spin lift
here: such a lift requires a specified path/branch or an explicit bivector
parameterization. The implemented PSU face-normal flip has identity proper
part, so its Pin lift is explicit.
"""
from __future__ import annotations

import numpy as np

ETA = np.diag([-1.0, 1.0, 1.0, 1.0])


def _finite_array(value, shape_tail, name):
    arr = np.asarray(value, dtype=float)
    if arr.ndim != len(shape_tail) + 1 or arr.shape[1:] != shape_tail:
        raise ValueError(f"{name} must have shape (N,{','.join(map(str, shape_tail))})")
    if len(arr) == 0 or not np.all(np.isfinite(arr)):
        raise ValueError(f"{name} must be nonempty and finite")
    return arr


def validate_orthonormal_lorentz_frames(frames, tolerance=1e-10):
    """Validate frame matrices whose columns are Lorentz-orthonormal vectors."""
    E = _finite_array(frames, (4, 4), "frames")
    tol = float(tolerance)
    if not np.isfinite(tol) or tol <= 0:
        raise ValueError("tolerance must be positive and finite")
    residuals = np.max(np.abs(np.swapaxes(E, 1, 2) @ ETA @ E - ETA), axis=(1, 2))
    if np.any(residuals > tol):
        raise ValueError("each frame must be Lorentz-orthonormal: E.T @ eta @ E = eta")
    determinants = np.linalg.det(E)
    if np.any(np.abs(np.abs(determinants) - 1.0) > 10 * tol):
        raise ValueError("Lorentz frame determinant must have unit magnitude")
    return E, residuals


def relative_lorentz_frame_map(frame_plus, frame_minus, tolerance=1e-10):
    """Return Lambda with E_plus @ Lambda = E_minus.

    Columns of E_s are the four frame vectors expressed in one common
    coordinate basis. The returned matrix maps minus-frame components into
    plus-frame components. Both frames must already be expressed in the same
    identified ambient tangent space; this is the declared diagonal-gauge
    comparison, not a gauge-invariant comparison of unrelated frames.
    """
    Ep, rp = validate_orthonormal_lorentz_frames(frame_plus, tolerance)
    Em, rm = validate_orthonormal_lorentz_frames(frame_minus, tolerance)
    if Ep.shape != Em.shape:
        raise ValueError("plus and minus frame arrays must have matching shapes")
    transition = np.stack([np.linalg.solve(Ep[k], Em[k]) for k in range(len(Ep))])
    residual = np.max(np.abs(
        np.swapaxes(transition, 1, 2) @ ETA @ transition - ETA
    ), axis=(1, 2))
    if np.any(residual > 100 * tolerance):
        raise ArithmeticError("relative frame map is not Lorentz")
    determinant = np.linalg.det(transition)
    time_orientation = transition[:, 0, 0] >= 1.0 - 100 * tolerance
    proper = determinant > 0
    orthochronous = time_orientation
    return {
        "lambda_minus_to_plus": transition,
        "lorentz_residual": residual,
        "determinant": determinant,
        "proper": proper,
        "orthochronous": orthochronous,
        "spin_group_eligible": proper & orthochronous,
        "pin_required_for_orientation_reversal": determinant < 0,
        "input_frame_residuals": np.maximum(rp, rm),
        "comparison_gauge": "common identified ambient frame / diagonal Lorentz gauge",
    }


def spacelike_reflection_matrix(normal, tolerance=1e-10):
    """Lorentz reflection R(v)=v-2 eta(n,v)n for unit spacelike n."""
    n = np.asarray(normal, dtype=float)
    if n.shape != (4,) or not np.all(np.isfinite(n)):
        raise ValueError("normal must be a finite Lorentz 4-vector")
    norm2 = float(n @ ETA @ n)
    if abs(norm2 - 1.0) > tolerance:
        raise ValueError("reflection normal must have unit spacelike norm")
    covector = ETA @ n
    R = np.eye(4) - 2.0 * np.outer(n, covector)
    if not np.allclose(R.T @ ETA @ R, ETA, atol=100*tolerance, rtol=100*tolerance):
        raise ArithmeticError("constructed reflection is not Lorentz")
    if not np.isclose(np.linalg.det(R), -1.0, atol=100*tolerance, rtol=100*tolerance):
        raise ArithmeticError("spacelike reflection must reverse orientation")
    return R


def dirac_gamma_matrices_minus_plus_plus_plus():
    """Complex 4x4 gamma matrices with {gamma^a,gamma^b}=2 eta^{ab}."""
    sx = np.array([[0, 1], [1, 0]], dtype=complex)
    sy = np.array([[0, -1j], [1j, 0]], dtype=complex)
    sz = np.array([[1, 0], [0, -1]], dtype=complex)
    zero = np.zeros((2, 2), dtype=complex)
    identity = np.eye(2, dtype=complex)
    # Start with the standard (+---) Dirac matrices and multiply all by i.
    gamma_standard = (
        np.block([[identity, zero], [zero, -identity]]),
        np.block([[zero, sx], [-sx, zero]]),
        np.block([[zero, sy], [-sy, zero]]),
        np.block([[zero, sz], [-sz, zero]]),
    )
    return tuple(1j * g for g in gamma_standard)


def pin_lift_spacelike_reflection(normal, tolerance=1e-10):
    """Return the Pin representative gamma(n) of a spacelike reflection.

    For unit spacelike n, gamma(n)^2=+I. Under the twisted adjoint action
       v_hat -> -P gamma(v_hat) P^{-1},
    P=gamma(n) induces the vector reflection v -> v-2 eta(n,v)n.
    The overall sign of P is physically conventional at this level.
    """
    n = np.asarray(normal, dtype=float)
    R = spacelike_reflection_matrix(n, tolerance)
    gamma = dirac_gamma_matrices_minus_plus_plus_plus()
    n_lower = ETA @ n
    P = sum(n_lower[a] * gamma[a] for a in range(4))
    eye = np.eye(4, dtype=complex)
    if not np.allclose(P @ P, eye, atol=100*tolerance, rtol=100*tolerance):
        raise ArithmeticError("Pin representative does not square to identity")
    induced = np.empty((4, 4), dtype=float)
    Pin_inv = np.linalg.inv(P)
    for a in range(4):
        transformed = -P @ gamma[a] @ Pin_inv
        # Clifford vector coefficient: 1/4 Tr(gamma_b transformed).
        for b in range(4):
            induced[b, a] = 0.25 * np.trace((ETA[b, b] * gamma[b]) @ transformed).real
    if not np.allclose(induced, R, atol=100*tolerance, rtol=100*tolerance):
        raise ArithmeticError("Pin twisted-adjoint action does not match reflection")
    return {
        "pin_matrix": P,
        "reflection_matrix": R,
        "induced_vector_map": induced,
        "pin_square": P @ P,
        "orientation_reversing": True,
        "spin_lift_exists_as_Spin_element": False,
        "convention": "Cl(1,3), eta=(-,+,+,+), twisted adjoint",
    }


def factor_orientation_reversing_transition(transition, reference_normal=None,
                                            tolerance=1e-10):
    """Factor O(1,3)^- transition as proper part times a fixed reflection.

    Lambda = Lambda_proper @ R_n. The proper factor is checked to be
    orthochronous. This function does not choose a Spin lift for that factor.
    """
    L = np.asarray(transition, dtype=float)
    if L.shape != (4, 4) or not np.all(np.isfinite(L)):
        raise ValueError("transition must be a finite 4x4 matrix")
    if not np.allclose(L.T @ ETA @ L, ETA, atol=100*tolerance, rtol=100*tolerance):
        raise ValueError("transition must be Lorentz")
    if np.linalg.det(L) >= 0:
        raise ValueError("transition must reverse orientation")
    n = np.array([0., 0., 0., 1.]) if reference_normal is None else np.asarray(reference_normal, dtype=float)
    R = spacelike_reflection_matrix(n, tolerance)
    proper_part = L @ R
    if np.linalg.det(proper_part) <= 0 or proper_part[0, 0] < 1.0 - 100*tolerance:
        raise ValueError("chosen reflection does not leave an orthochronous proper factor")
    if not np.allclose(proper_part.T @ ETA @ proper_part, ETA,
                       atol=100*tolerance, rtol=100*tolerance):
        raise ArithmeticError("proper factor is not Lorentz")
    return {"proper_lorentz_factor": proper_part, "reference_reflection": R,
            "reconstruction": proper_part @ R,
            "proper_factor_spin_lift_required": True,
            "pin_factor_for_reference_reflection": pin_lift_spacelike_reflection(n, tolerance)["pin_matrix"]}

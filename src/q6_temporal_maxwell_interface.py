"""Constitutive temporal jump map on the finite Q6 cochain complex.

This is a finite-dimensional analogue of the D/B matching rule, not yet a
Lorentzian/spinorial Q6 Maxwell evolution or a gauge-covariant tetrad model.

Q6 dimensions: C0=R^64, C1=R^192, C2=R^240.
E,D are represented on C1; H,B are represented on C2. Positive-definite
constitutive matrices map E -> D and H -> B. At an ideal temporal step,
D and B are held fixed and the post-step E,H are solved from the new
constitutive matrices.
"""
from __future__ import annotations

import numpy as np

from src.rgs_q6_equivariant_cochains import build_q6_cochain_complex


def _constitutive_matrix(value, size: int, name: str) -> np.ndarray:
    """Accept a positive scalar or a symmetric positive-definite matrix."""
    if np.isscalar(value):
        scalar = float(value)
        if not np.isfinite(scalar) or scalar <= 0.0:
            raise ValueError(f"{name} scalar must be finite and positive")
        return scalar * np.eye(size)
    matrix = np.asarray(value, dtype=float)
    if matrix.shape != (size, size):
        raise ValueError(f"{name} must be scalar or have shape ({size},{size})")
    if not np.all(np.isfinite(matrix)):
        raise ValueError(f"{name} must be finite")
    if not np.allclose(matrix, matrix.T, atol=1e-12, rtol=0.0):
        raise ValueError(f"{name} must be symmetric")
    if np.linalg.eigvalsh(matrix)[0] <= 0.0:
        raise ValueError(f"{name} must be positive definite")
    return matrix


def q6_temporal_constitutive_jump(
    E_before,
    H_before,
    eps_before,
    mu_before,
    eps_after,
    mu_after,
    *,
    complex_data=None,
):
    """Apply the ideal D/B-continuous temporal quench on Q6.

    Parameters
    ----------
    E_before : (192,) array
        Pre-interface electric 1-cochain.
    H_before : (240,) array
        Pre-interface magnetic 2-cochain.
    eps_before, eps_after : positive scalar or SPD (192,192) matrix
        Electric constitutive operators on C1.
    mu_before, mu_after : positive scalar or SPD (240,240) matrix
        Magnetic constitutive operators on C2.

    Returns
    -------
    dict
        Pre/post D and B cochains, post E/H cochains, jump residuals,
        and exact cubical-complex compatibility diagnostics.

    The map does not solve time evolution between interfaces. It does not
    define a Lorentzian coframe, spin connection, or temporal reflection
    coefficient. Those are separate open constructions.
    """
    c = build_q6_cochain_complex() if complex_data is None else complex_data
    D0 = np.asarray(c["D0"], dtype=np.int64)
    D1 = np.asarray(c["D1"], dtype=np.int64)
    E0 = np.asarray(E_before, dtype=float)
    H0 = np.asarray(H_before, dtype=float)
    if E0.shape != (192,) or H0.shape != (240,):
        raise ValueError("E_before must have shape (192,) and H_before (240,)")
    if not np.all(np.isfinite(E0)) or not np.all(np.isfinite(H0)):
        raise ValueError("input cochains must be finite")

    eps0 = _constitutive_matrix(eps_before, 192, "eps_before")
    eps1 = _constitutive_matrix(eps_after, 192, "eps_after")
    mu0 = _constitutive_matrix(mu_before, 240, "mu_before")
    mu1 = _constitutive_matrix(mu_after, 240, "mu_after")

    D_pre = eps0 @ E0
    B_pre = mu0 @ H0
    # Ideal temporal interface: D and B are the matched variables.
    E_post = np.linalg.solve(eps1, D_pre)
    H_post = np.linalg.solve(mu1, B_pre)
    D_post = eps1 @ E_post
    B_post = mu1 @ H_post

    return {
        "dimensions": {"C0": 64, "C1": 192, "C2": 240},
        "D_pre": D_pre,
        "D_post": D_post,
        "B_pre": B_pre,
        "B_post": B_post,
        "E_post": E_post,
        "H_post": H_post,
        "D_jump_norm": float(np.linalg.norm(D_post - D_pre)),
        "B_jump_norm": float(np.linalg.norm(B_post - B_pre)),
        "complex": {
            "D0_shape": tuple(D0.shape),
            "D1_shape": tuple(D1.shape),
            "D1D0_exact_zero": bool(np.all(D1 @ D0 == 0)),
        },
        "scope": (
            "finite cochain constitutive jump only; not a Lorentzian "
            "or spinorial Q6 Maxwell evolution"
        ),
    }

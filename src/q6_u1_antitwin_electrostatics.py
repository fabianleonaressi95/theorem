"""Compact U(1) and electrostatic sector on the finite cubical Q6 complex.

This extends (rather than replaces) q6_maxwell_kernel.py.  The finite
complex has C^0=R^64, C^1=R^192, C^2=R^240 and incidence matrices
D0 (192x64), D1 (240x192), with D1 @ D0 = 0.

Angles are in radians; edge orientation follows build_q6_cochain_complex.
The doublet is the two-dimensional Anti-Twin representation with generator
tau_3, so its two sheets carry opposite integer U(1) weights.
"""
from __future__ import annotations

import numpy as np

from src.rgs_q6_equivariant_cochains import build_q6_cochain_complex


def q6_incidence():
    """Return integer Q6 incidence matrices D0 and D1."""
    c = build_q6_cochain_complex()
    D0 = np.asarray(c["D0"], dtype=np.int64)
    D1 = np.asarray(c["D1"], dtype=np.int64)
    if D0.shape != (192, 64) or D1.shape != (240, 192):
        raise ValueError("unexpected Q6 incidence dimensions")
    if not np.array_equal(D1 @ D0, np.zeros((240, 64), dtype=np.int64)):
        raise ValueError("incidence data violate d1 d0 = 0")
    return D0, D1


def wrap_angle(theta):
    """Principal representative in [-pi, pi); acts elementwise."""
    return (np.asarray(theta, dtype=float) + np.pi) % (2.0 * np.pi) - np.pi


def q6_u1_gauge_transform(theta, alpha, D0=None):
    """Compact connection transformation a -> a + d alpha."""
    if D0 is None:
        D0, _ = q6_incidence()
    theta = np.asarray(theta, dtype=float)
    alpha = np.asarray(alpha, dtype=float)
    if theta.shape != (192,) or alpha.shape != (64,):
        raise ValueError("theta must have shape (192,), alpha shape (64,)")
    return wrap_angle(theta + np.asarray(D0, dtype=float) @ alpha)


def q6_u1_plaquette_angles(theta, D1=None):
    """Compact plaquette curvature: wrap(d1 theta), one angle per square."""
    if D1 is None:
        _, D1 = q6_incidence()
    theta = np.asarray(theta, dtype=float)
    if theta.shape != (192,):
        raise ValueError("theta must have shape (192,)")
    return wrap_angle(np.asarray(D1, dtype=float) @ theta)


def q6_u1_wilson_action(theta, beta=1.0, D1=None):
    r"""Wilson action beta sum_f (1-cos((d1 theta)_f))."""
    if beta < 0:
        raise ValueError("beta must be nonnegative")
    F = q6_u1_plaquette_angles(theta, D1=D1)
    return float(beta * np.sum(1.0 - np.cos(F)))


def q6_matter_gauge_transform(psi, alpha, charge=1):
    """Transform a vertex matter field in the integer U(1) character n."""
    if not isinstance(charge, (int, np.integer)):
        raise TypeError("charge must be an integer representation weight")
    psi = np.asarray(psi, dtype=complex)
    alpha = np.asarray(alpha, dtype=float)
    if psi.shape != (64,) or alpha.shape != (64,):
        raise ValueError("psi and alpha must both have shape (64,)")
    return np.exp(1j * int(charge) * alpha) * psi


def q6_covariant_edge_difference(theta, psi, charge=1, D0=None):
    """Oriented edge covariant difference exp(-i n a_e) psi_head - psi_tail."""
    if not isinstance(charge, (int, np.integer)):
        raise TypeError("charge must be an integer representation weight")
    if D0 is None:
        D0, _ = q6_incidence()
    D0 = np.asarray(D0, dtype=np.int64)
    theta = np.asarray(theta, dtype=float)
    psi = np.asarray(psi, dtype=complex)
    if theta.shape != (192,) or psi.shape != (64,):
        raise ValueError("theta must have shape (192,), psi shape (64,)")
    # Each row of D0 has one -1 at the tail and one +1 at the head.
    tails = np.argmax(D0 < 0, axis=1)
    heads = np.argmax(D0 > 0, axis=1)
    return np.exp(-1j * int(charge) * theta) * psi[heads] - psi[tails]


def q6_antitwin_link(theta):
    """Return 2x2 diagonal link matrices diag(exp(i a), exp(-i a)).

    Sheet exchange tau_1 conjugates this matrix to its inverse, implementing
    charge conjugation of the two opposite U(1) weights.
    """
    theta = np.asarray(theta, dtype=float)
    if theta.shape != (192,):
        raise ValueError("theta must have shape (192,)")
    z = np.exp(1j * theta)
    out = np.zeros((192, 2, 2), dtype=complex)
    out[:, 0, 0] = z
    out[:, 1, 1] = np.conjugate(z)
    return out


def q6_antitwin_vertex(alpha):
    """Vertex gauge matrices diag(exp(i alpha), exp(-i alpha))."""
    alpha = np.asarray(alpha, dtype=float)
    if alpha.shape != (64,):
        raise ValueError("alpha must have shape (64,)")
    z = np.exp(1j * alpha)
    out = np.zeros((64, 2, 2), dtype=complex)
    out[:, 0, 0] = z
    out[:, 1, 1] = np.conjugate(z)
    return out


def q6_poisson_matrix(edge_weights=None, D0=None):
    """Graph electrostatic stiffness L = D0.T W1 D0 (64x64)."""
    if D0 is None:
        D0, _ = q6_incidence()
    D0f = np.asarray(D0, dtype=float)
    if edge_weights is None:
        W = np.eye(192)
    else:
        W = np.asarray(edge_weights, dtype=float)
        if W.shape == (192,):
            if np.any(W <= 0):
                raise ValueError("edge weights must be positive")
            W = np.diag(W)
        if W.shape != (192, 192) or not np.allclose(W, W.T, atol=1e-12):
            raise ValueError("edge_weights must be a positive vector or symmetric 192x192 matrix")
        if np.linalg.eigvalsh(W)[0] <= 0:
            raise ValueError("edge weight matrix must be positive definite")
    return D0f.T @ W @ D0f


def solve_q6_poisson(rho, edge_weights=None):
    """Solve L V=rho in the zero-mean gauge; requires total charge zero.

    Returns V, L and the residual.  This is the finite graph Poisson problem,
    not a claim that its Green kernel is the 3D Coulomb kernel.
    """
    rho = np.asarray(rho, dtype=float)
    if rho.shape != (64,):
        raise ValueError("rho must have shape (64,)")
    if abs(float(np.sum(rho))) > 1e-10 * max(1.0, float(np.linalg.norm(rho, 1))):
        raise ValueError("Poisson compatibility requires sum(rho)=0")
    L = q6_poisson_matrix(edge_weights=edge_weights)
    # The augmented system fixes the constant null mode by sum(V)=0.
    K = np.zeros((65, 65), dtype=float)
    K[:64, :64] = L
    K[:64, 64] = 1.0
    K[64, :64] = 1.0
    rhs = np.zeros(65, dtype=float)
    rhs[:64] = rho
    sol = np.linalg.solve(K, rhs)
    V = sol[:64]
    return {"potential": V, "laplacian": L,
            "residual": float(np.linalg.norm(L @ V - rho)),
            "mean_potential": float(np.mean(V)),
            "energy": 0.5 * float(V @ L @ V)}


def audit_q6_u1_antitwin(seed=20261204):
    """Deterministic finite audit of gauge, sheet-exchange and Poisson identities."""
    rng = np.random.default_rng(seed)
    D0, D1 = q6_incidence()
    theta = rng.uniform(-np.pi, np.pi, size=192)
    alpha = rng.uniform(-np.pi, np.pi, size=64)
    theta_g = q6_u1_gauge_transform(theta, alpha, D0=D0)
    F0 = q6_u1_plaquette_angles(theta, D1=D1)
    F1 = q6_u1_plaquette_angles(theta_g, D1=D1)
    action0 = q6_u1_wilson_action(theta, D1=D1)
    action1 = q6_u1_wilson_action(theta_g, D1=D1)

    # Covariance of the charged matter edge difference for both signs.
    psi = rng.normal(size=64) + 1j * rng.normal(size=64)
    n = 2
    psi_g = q6_matter_gauge_transform(psi, alpha, charge=n)
    Dpsi = q6_covariant_edge_difference(theta, psi, charge=n, D0=D0)
    Dpsi_g = q6_covariant_edge_difference(theta_g, psi_g, charge=n, D0=D0)
    tails = np.argmax(D0 < 0, axis=1)
    matter_covariant = np.allclose(Dpsi_g, np.exp(1j * n * alpha[tails]) * Dpsi, atol=1e-10)

    U = q6_antitwin_link(theta)
    tau1 = np.array([[0, 1], [1, 0]], dtype=complex)
    exchange = np.einsum("ab,ebc,cd->ead", tau1, U, tau1)
    Uinv = np.linalg.inv(U)

    rho = np.zeros(64)
    rho[0], rho[1] = 1.0, -1.0
    poisson = solve_q6_poisson(rho)
    checks = {
        "d1_d0_exact": bool(np.array_equal(D1 @ D0, np.zeros((240, 64), dtype=np.int64))),
        "curvature_gauge_invariant_mod_2pi": bool(np.allclose(np.exp(1j * F0), np.exp(1j * F1), atol=1e-11)),
        "wilson_action_gauge_invariant": abs(action0 - action1) < 1e-10,
        "antitwin_exchange_is_inverse": bool(np.allclose(exchange, Uinv, atol=1e-12)),
        "integer_charge_matter_covariance": bool(matter_covariant),
        "poisson_residual_small": poisson["residual"] < 1e-10,
        "poisson_zero_mean_gauge": abs(poisson["mean_potential"]) < 1e-12,
        "poisson_energy_nonnegative": poisson["energy"] >= -1e-12,
    }
    return {"audit": "Q6_U1_ANTITWIN_ELECTROSTATICS",
            "dimensions": {"vertices": 64, "edges": 192, "faces": 240},
            "wilson_actions": [action0, action1],
            "poisson": {k: v for k, v in poisson.items() if k != "laplacian"},
            "checks": checks, "all_checks_passed": bool(all(checks.values())),
            "scope": {
                "established": [
                    "finite compact U(1) Wilson action is invariant under vertex gauge transformations",
                    "two-sheet diagonal representation has opposite integer weights and tau_1 exchange sends U to U^{-1}",
                    "finite graph Poisson equation is solvable for zero-total-charge sources after fixing the constant mode"
                ],
                "not_established": [
                    "physical charge unit e or its numerical value",
                    "three-dimensional Coulomb Green-function limit",
                    "continuum Maxwell/QED or a physical Anti-Twin interpretation"
                ]}}


def q6_green_kubo_response(relaxation, covariance, observables, kBT=1.0,
                           volume=1.0, tol=1e-10):
    r"""Finite Green-Kubo response for a declared symmetric relaxation model.

    State x obeys dx = -A x dt + noise, with A symmetric PSD and stationary
    covariance Sigma when the implied Lyapunov noise Q=A Sigma+Sigma A is
    positive semidefinite. Columns of B are observables (e.g. total-current
    components). The correlation matrix is C(t)=B.T exp(-A t) Sigma B.

    The improper integral exists iff its complete zero-eigenspace coefficient
    B.T P0 Sigma B vanishes. If so, integral C dt = B.T A^+ Sigma B.
    The returned normalized response is integral/(kBT*volume). This is a
    finite-dimensional linear-response kernel, not a calibrated conductivity.
    """
    A = np.asarray(relaxation, dtype=float)
    Sigma = np.asarray(covariance, dtype=float)
    B = np.asarray(observables, dtype=float)
    if A.ndim != 2 or A.shape[0] != A.shape[1]:
        raise ValueError("relaxation must be a square matrix")
    n = A.shape[0]
    if Sigma.shape != (n, n):
        raise ValueError("covariance must have the same square shape as relaxation")
    if B.ndim == 1:
        B = B[:, None]
    if B.ndim != 2 or B.shape[0] != n:
        raise ValueError("observables must have shape (n,) or (n,m)")
    if kBT <= 0 or volume <= 0:
        raise ValueError("kBT and volume must be positive")
    if not np.allclose(A, A.T, atol=tol, rtol=0.0):
        raise ValueError("relaxation must be symmetric")
    if not np.allclose(Sigma, Sigma.T, atol=tol, rtol=0.0):
        raise ValueError("covariance must be symmetric")
    evals, Q = np.linalg.eigh(A)
    scale = max(1.0, float(np.max(np.abs(evals))))
    if evals[0] < -tol * scale:
        raise ValueError("relaxation must be positive semidefinite")
    svals = np.linalg.eigvalsh(Sigma)
    if svals[0] < -tol * max(1.0, float(np.max(np.abs(svals)))):
        raise ValueError("covariance must be positive semidefinite")

    zero = evals <= tol * scale
    P0 = Q[:, zero] @ Q[:, zero].T if np.any(zero) else np.zeros_like(A)
    zero_coefficient = B.T @ P0 @ Sigma @ B
    zero_scale = max(1.0, float(np.linalg.norm(B.T @ Sigma @ B)))
    converges = bool(np.linalg.norm(zero_coefficient) <= tol * zero_scale)

    # The Lyapunov equation for a stationary OU process fixes the noise
    # covariance; PSD is necessary and sufficient for a real diffusion factor.
    noise_covariance = A @ Sigma + Sigma @ A
    noise_evals = np.linalg.eigvalsh(0.5 * (noise_covariance + noise_covariance.T))
    stationary_ou_compatible = bool(
        noise_evals[0] >= -tol * max(1.0, float(np.max(np.abs(noise_evals))))
    )

    coeffs = []
    for lam in np.unique(evals):
        P = Q[:, np.abs(evals - lam) <= tol * scale] @ Q[:, np.abs(evals - lam) <= tol * scale].T
        coeffs.append({"eigenvalue": float(lam),
                       "coefficient": B.T @ P @ Sigma @ B})
    if not converges:
        return {
            "converges": False,
            "zero_mode_coefficient": zero_coefficient,
            "integral": None,
            "normalized_response": None,
            "stationary_ou_compatible": stationary_ou_compatible,
            "implied_noise_covariance": noise_covariance,
            "spectral_coefficients": coeffs,
            "interpretation": "zero-mode current correlation prevents an ordinary Green-Kubo integral",
        }

    Aplus = (Q[:, ~zero] / evals[~zero]) @ Q[:, ~zero].T if np.any(~zero) else np.zeros_like(A)
    integral = B.T @ Aplus @ Sigma @ B
    return {
        "converges": True,
        "zero_mode_coefficient": zero_coefficient,
        "integral": integral,
        "normalized_response": integral / (float(kBT) * float(volume)),
        "stationary_ou_compatible": stationary_ou_compatible,
        "implied_noise_covariance": noise_covariance,
        "spectral_coefficients": coeffs,
        "interpretation": (
            "finite Green-Kubo response for the declared relaxation/covariance/observable data; "
            "physical conductivity requires calibrated current, equilibrium, time, temperature and volume"
        ),
    }


def q6_green_kubo_current_response(relaxation, covariance, edge_current_observables,
                                   kBT, volume, tol=1e-10):
    """Named wrapper for current observables; columns represent current components."""
    return q6_green_kubo_response(
        relaxation, covariance, edge_current_observables,
        kBT=kBT, volume=volume, tol=tol
    )

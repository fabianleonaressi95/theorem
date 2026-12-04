"""Time-dependent U(1) gauge dynamics on the finite cubical Q6 complex.

This is a finite spatial lattice with continuous time (Hamiltonian /
Lagrangian mechanics), not a 3+1 continuum limit. The temporal link
potential is a vertex cochain varphi; A is an edge cochain.

Gauge convention:
    A -> A + D0 lambda
    varphi -> varphi + d_t lambda
so E = d_t A - D0 varphi is invariant. B = D1 A is invariant because
D1 D0 = 0.

The independent substrate scalar sigma changes the positive magnetic
constitutive weight Z_f(sigma)=exp(g (P2 sigma)_f). The electric metric
W1 is an explicitly supplied positive diagonal edge matrix (identity by
default). No physical Hodge star is claimed.
"""
from __future__ import annotations

import numpy as np

from src.q6_geometric_substrate import (
    build_q6_geometric_substrate,
    substrate_constitutive_weights,
    substrate_force,
)


def _positive_edge_weights(electric_weights):
    if electric_weights is None:
        return np.ones(192, dtype=float)
    w = np.asarray(electric_weights, dtype=float)
    if w.shape != (192,) or not np.all(np.isfinite(w)) or np.any(w <= 0):
        raise ValueError("electric_weights must be a finite positive 192-vector")
    return w


def q6_electromagnetic_fields(A, Adot, varphi, data=None):
    """Return gauge-invariant E=Adot-D0 varphi and B=D1 A."""
    d = build_q6_geometric_substrate() if data is None else data
    A = np.asarray(A, dtype=float)
    Adot = np.asarray(Adot, dtype=float)
    varphi = np.asarray(varphi, dtype=float)
    if A.shape != (192,) or Adot.shape != (192,) or varphi.shape != (64,):
        raise ValueError("A, Adot, varphi shapes must be (192,), (192,), (64,)")
    if not all(np.all(np.isfinite(x)) for x in (A, Adot, varphi)):
        raise ValueError("fields must be finite")
    E = Adot - d["D0"].T.astype(float).T @ varphi
    B = d["D1"].astype(float) @ A
    return {"E": E, "B": B}


def q6_gauge_transform_time_dependent(A, Adot, varphi, lam, lam_dot, D0):
    """Apply a time-dependent lattice gauge transformation."""
    A = np.asarray(A, dtype=float)
    Adot = np.asarray(Adot, dtype=float)
    varphi = np.asarray(varphi, dtype=float)
    lam = np.asarray(lam, dtype=float)
    lam_dot = np.asarray(lam_dot, dtype=float)
    D0 = np.asarray(D0, dtype=float)
    if A.shape != (192,) or Adot.shape != (192,) or D0.shape != (192, 64):
        raise ValueError("invalid edge cochain or incidence shape")
    if varphi.shape != (64,) or lam.shape != (64,) or lam_dot.shape != (64,):
        raise ValueError("varphi, lambda and lambda_dot must have shape (64,)")
    return {
        "A": A + D0 @ lam,
        "Adot": Adot + D0 @ lam_dot,
        "varphi": varphi + lam_dot,
    }


def q6_gsh_lagrangian(
    sigma, sigma_dot, A, Adot, varphi, data=None, coupling=0.0,
    electric_weights=None,
):
    """Full finite-time Lagrangian for sigma and the Q6 gauge field.

    L = 1/2 sigma_dot^T M0 sigma_dot - 1/2 sigma^T K0 sigma
        + 1/2 E^T W1 E - 1/2 B^T diag(Z(sigma)) B.
    """
    d = build_q6_geometric_substrate() if data is None else data
    sigma = np.asarray(sigma, dtype=float)
    sigma_dot = np.asarray(sigma_dot, dtype=float)
    if sigma.shape != (64,) or sigma_dot.shape != (64,):
        raise ValueError("sigma and sigma_dot must have shape (64,)")
    if not np.all(np.isfinite(sigma)) or not np.all(np.isfinite(sigma_dot)):
        raise ValueError("substrate fields must be finite")
    fields = q6_electromagnetic_fields(A, Adot, varphi, d)
    ew = _positive_edge_weights(electric_weights)
    Z = substrate_constitutive_weights(sigma, d["P2"], coupling)
    T_sigma = 0.5 * float(sigma_dot @ d["M0"] @ sigma_dot)
    U_sigma = 0.5 * float(sigma @ d["K0"] @ sigma)
    T_electric = 0.5 * float(fields["E"] @ (ew * fields["E"]))
    U_magnetic = 0.5 * float(fields["B"] @ (Z * fields["B"]))
    return {
        "lagrangian": T_sigma - U_sigma + T_electric - U_magnetic,
        "T_sigma": T_sigma,
        "U_sigma": U_sigma,
        "T_electric": T_electric,
        "U_magnetic": U_magnetic,
        "E": fields["E"],
        "B": fields["B"],
        "Z": Z,
    }


def q6_gauss_residual(Adot, varphi, data=None, electric_weights=None, charge=None):
    """Gauss law residual D0^T W1 E - rho (source-free rho=0)."""
    d = build_q6_geometric_substrate() if data is None else data
    Adot = np.asarray(Adot, dtype=float)
    varphi = np.asarray(varphi, dtype=float)
    if Adot.shape != (192,) or varphi.shape != (64,):
        raise ValueError("Adot and varphi must have shapes (192,) and (64,)")
    ew = _positive_edge_weights(electric_weights)
    E = Adot - d["D0"].astype(float) @ varphi
    rho = np.zeros(64) if charge is None else np.asarray(charge, dtype=float)
    if rho.shape != (64,):
        raise ValueError("charge must have shape (64,)")
    return d["D0"].astype(float).T @ (ew * E) - rho


def q6_gsh_accelerations(sigma, A, data=None, coupling=0.0, electric_weights=None):
    """Source-free accelerations in temporal gauge varphi=0."""
    d = build_q6_geometric_substrate() if data is None else data
    sigma = np.asarray(sigma, dtype=float)
    A = np.asarray(A, dtype=float)
    if sigma.shape != (64,) or A.shape != (192,):
        raise ValueError("sigma and A must have shapes (64,) and (192,)")
    ew = _positive_edge_weights(electric_weights)
    Z = substrate_constitutive_weights(sigma, d["P2"], coupling)
    B = d["D1"].astype(float) @ A
    sigma_ddot = -substrate_force(sigma, A, d, coupling)
    magnetic_gradient = d["D1"].astype(float).T @ (Z * B)
    A_ddot = -magnetic_gradient / ew
    return {"sigma_ddot": sigma_ddot, "A_ddot": A_ddot}


def q6_transverse_normal_modes(sigma=None, data=None, coupling=0.0, electric_weights=None):
    """Generalized normal-mode spectrum after imposing the Gauss constraint.

    The physical linear subspace is ker(D0^T W1). An orthonormal row basis
    Q is computed numerically, then K_red=Q K_A Q^T and W_red=Q W1 Q^T.
    Eigenvalues solve K_red v = omega^2 W_red v. This is a finite graph
    spectrum; there is no Brillouin zone or wave-vector k on Q6.
    """
    d = build_q6_geometric_substrate() if data is None else data
    sigma = np.zeros(64) if sigma is None else np.asarray(sigma, dtype=float)
    if sigma.shape != (64,):
        raise ValueError("sigma must have shape (64,)")
    ew = _positive_edge_weights(electric_weights)
    Z = substrate_constitutive_weights(sigma, d["P2"], coupling)
    D0 = d["D0"].astype(float)
    D1 = d["D1"].astype(float)
    W = np.diag(ew)
    K = D1.T @ (Z[:, None] * D1)

    constraint = D0.T @ W
    _, singular, vh = np.linalg.svd(constraint, full_matrices=True)
    tol = 1e-10 * (singular[0] if singular.size else 1.0)
    rank = int(np.sum(singular > tol))
    Q = vh[rank:, :]  # orthonormal rows spanning ker(D0^T W)
    Kr = Q @ K @ Q.T
    Wr = Q @ W @ Q.T
    L = np.linalg.cholesky(Wr)
    Linv = np.linalg.inv(L)
    symmetric = Linv @ Kr @ Linv.T
    omega2 = np.linalg.eigvalsh(0.5 * (symmetric + symmetric.T))
    omega2[np.abs(omega2) < 1e-10] = 0.0
    return {
        "omega_squared": omega2,
        "omega": np.sqrt(np.maximum(omega2, 0.0)),
        "physical_dimension": int(Q.shape[0]),
        "constraint_rank": rank,
        "minimum_omega_squared": float(omega2[0]),
        "maximum_omega_squared": float(omega2[-1]),
        "all_nonnegative": bool(omega2[0] >= -1e-9),
        "interpretation": "finite Q6 transverse normal modes; no wave-vector dispersion relation",
    }


def audit_q6_gsh_dynamics(seed=20261204, coupling=0.31):
    rng = np.random.default_rng(seed)
    d = build_q6_geometric_substrate()
    sigma = rng.normal(scale=0.1, size=64)
    sigma_dot = rng.normal(scale=0.1, size=64)
    A = rng.normal(size=192)
    Adot = rng.normal(size=192)
    varphi = rng.normal(size=64)
    lam = rng.normal(size=64)
    lam_dot = rng.normal(size=64)
    transformed = q6_gauge_transform_time_dependent(
        A, Adot, varphi, lam, lam_dot, d["D0"]
    )
    L0 = q6_gsh_lagrangian(sigma, sigma_dot, A, Adot, varphi, d, coupling)
    L1 = q6_gsh_lagrangian(
        sigma, sigma_dot, transformed["A"], transformed["Adot"],
        transformed["varphi"], d, coupling
    )
    fields0 = q6_electromagnetic_fields(A, Adot, varphi, d)
    fields1 = q6_electromagnetic_fields(
        transformed["A"], transformed["Adot"], transformed["varphi"], d
    )
    gauss_A = q6_gauss_residual(Adot, np.zeros(64), d)
    modes = q6_transverse_normal_modes(np.zeros(64), d, coupling=0.0)
    checks = {
        "time_dependent_E_gauge_invariant": bool(np.allclose(fields0["E"], fields1["E"], atol=1e-11)),
        "magnetic_B_gauge_invariant": bool(np.allclose(fields0["B"], fields1["B"], atol=1e-11)),
        "full_lagrangian_gauge_invariant": bool(abs(L0["lagrangian"]-L1["lagrangian"]) < 1e-9*max(1.0,abs(L0["lagrangian"]))),
        "gauss_constraint_is_vertex_cochain": bool(gauss_A.shape == (64,)),
        "transverse_dimension_129": modes["physical_dimension"] == 129,
        "transverse_spectrum_nonnegative": modes["all_nonnegative"],
        "transverse_modes_have_no_zero_mode": modes["minimum_omega_squared"] > 1e-9,
    }
    return {
        "audit": "GSH_Q6_TIME_DEPENDENT_GAUGE_DYNAMICS",
        "seed": seed,
        "coupling": coupling,
        "checks": checks,
        "all_checks_passed": bool(all(checks.values())),
        "mode_summary": {k: modes[k] for k in (
            "physical_dimension", "constraint_rank", "minimum_omega_squared",
            "maximum_omega_squared", "all_nonnegative"
        )},
        "scope": {
            "established": [
                "time-dependent lattice U(1) infinitesimal gauge invariance",
                "electric and magnetic cochain fields",
                "Gauss constraint from temporal vertex potential",
                "finite transverse normal-mode generalized eigenproblem",
            ],
            "not_established": [
                "compact large-gauge sectors and charge quantisation",
                "3+1 Lorentzian continuum limit",
                "wave-vector dispersion or universal light speed",
                "photon quantisation or a physical aether",
            ],
        },
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit_q6_gsh_dynamics(), indent=2))

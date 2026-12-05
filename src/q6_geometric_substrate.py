"""Geometry-derived scalar substrate coupled to the finite Q6 Maxwell complex.

This is a finite, unit-edge cubical-Q6 model. It is not a continuum
spacetime discretisation and makes no claim of an aether detection.

Conventions
-----------
D0 : C^0 -> C^1, (D0 phi)_e = phi_head - phi_tail
D1 : C^1 -> C^2, oriented square circulation
P2 : C^0 -> R^240, arithmetic mean of the four vertices of each square

The scalar stiffness is the unit-edge graph Dirichlet form
    K_phi = D0.T @ D0.
The scalar mass is the counting/lumped mass M_phi = I_64.
For a real scalar Phi, the positive face constitutive coefficient is
    Z_f(Phi) = exp(g * (P2 Phi)_f).
The coupled potential energy is
    U(Phi,A) = 1/2 Phi.T K_phi Phi
               + 1/2 (D1 A).T diag(Z(Phi)) (D1 A).

Since D1 D0 = 0, A -> A + D0 lambda leaves every plaquette flux
unchanged. Gauge invariance therefore holds for every fixed Phi and g.
The exponential is a modelling choice ensuring Z_f > 0, not a derived
physical constitutive law.
"""
from __future__ import annotations

import numpy as np

from src.rgs_q6_equivariant_cochains import build_q6_cochain_complex


def _face_vertex_average(complex_data):
    """Return P2 (240x64), each square row averaging its four vertices."""
    P2 = np.zeros((240, 64), dtype=float)
    for f, (_v, _i, _j, cycle) in enumerate(complex_data["faces"]):
        P2[f, list(cycle)] = 0.25
    return P2


def build_q6_geometric_substrate():
    """Assemble unit-edge scalar mass/stiffness from Q6 incidence geometry."""
    c = build_q6_cochain_complex()
    D0 = np.asarray(c["D0"], dtype=np.int64)
    D1 = np.asarray(c["D1"], dtype=np.int64)
    edges = c["edges"]

    # Q6 is embedded in {0,1}^6 with Euclidean unit coordinate edges.
    lengths = np.ones(len(edges), dtype=float)
    W1 = np.diag(1.0 / lengths)
    M0 = np.eye(64, dtype=float)  # unit counting/lumped vertex measure
    K0 = D0.T.astype(float) @ W1 @ D0.astype(float)
    P2 = _face_vertex_average(c)

    return {
        "complex": c,
        "D0": D0,
        "D1": D1,
        "M0": M0,
        "W1": W1,
        "K0": K0,
        "P2": P2,
        "edge_lengths": lengths,
        "dims": {"C0": 64, "C1": 192, "C2": 240},
        "metric_convention": "Euclidean unit-edge metric inherited from {0,1}^6",
    }


def substrate_constitutive_weights(Phi, P2, coupling):
    """Positive face weights Z_f = exp(g * mean_vertex(Phi))."""
    Phi = np.asarray(Phi, dtype=float)
    P2 = np.asarray(P2, dtype=float)
    if Phi.shape != (64,) or P2.shape != (240, 64):
        raise ValueError("Phi must have shape (64,) and P2 shape (240,64)")
    if not np.all(np.isfinite(Phi)) or not np.isfinite(coupling):
        raise ValueError("Phi and coupling must be finite")
    exponent = float(coupling) * (P2 @ Phi)
    if np.max(np.abs(exponent)) > 700:
        raise ValueError("constitutive exponent is outside the safe finite range")
    return np.exp(exponent)


def q6_substrate_energy(Phi, A, data=None, coupling=0.0):
    """Return scalar plus Maxwell potential energy U(Phi,A)."""
    d = build_q6_geometric_substrate() if data is None else data
    Phi = np.asarray(Phi, dtype=float)
    A = np.asarray(A, dtype=float)
    if Phi.shape != (64,) or A.shape != (192,):
        raise ValueError("Phi must have shape (64,) and A shape (192,)")
    if not np.all(np.isfinite(Phi)) or not np.all(np.isfinite(A)):
        raise ValueError("fields must be finite")
    F = d["D1"].astype(float) @ A
    Z = substrate_constitutive_weights(Phi, d["P2"], coupling)
    U_phi = 0.5 * float(Phi @ d["K0"] @ Phi)
    U_em = 0.5 * float(F @ (Z * F))
    return {
        "total": U_phi + U_em,
        "substrate": U_phi,
        "electromagnetic": U_em,
        "flux": F,
        "face_weights": Z,
    }


def q6_maxwell_operator_on_substrate(Phi, data=None, coupling=0.0):
    """Return K_A(Phi)=D1.T diag(Z(Phi)) D1, a 192x192 PSD kernel."""
    d = build_q6_geometric_substrate() if data is None else data
    Z = substrate_constitutive_weights(Phi, d["P2"], coupling)
    D1 = d["D1"].astype(float)
    return D1.T @ (Z[:, None] * D1)


def substrate_force(Phi, A, data=None, coupling=0.0):
    """Gradient dU/dPhi, including reciprocal electromagnetic backreaction."""
    d = build_q6_geometric_substrate() if data is None else data
    Phi = np.asarray(Phi, dtype=float)
    A = np.asarray(A, dtype=float)
    if Phi.shape != (64,) or A.shape != (192,):
        raise ValueError("Phi must have shape (64,) and A shape (192,)")
    F = d["D1"].astype(float) @ A
    Z = substrate_constitutive_weights(Phi, d["P2"], coupling)
    force = d["K0"] @ Phi
    force += 0.5 * float(coupling) * d["P2"].T @ (Z * F**2)
    return force


def gauge_transform_q6(A, lam, D0):
    """U(1) linearised link gauge transform A -> A + D0 lambda."""
    A = np.asarray(A, dtype=float)
    lam = np.asarray(lam, dtype=float)
    if A.shape != (192,) or lam.shape != (64,):
        raise ValueError("A must have shape (192,) and lambda shape (64,)")
    return A + np.asarray(D0, dtype=float) @ lam


def audit_q6_geometric_substrate(seed=20261204, coupling=0.37):
    """Deterministic algebraic/numerical audit; no continuum claims."""
    rng = np.random.default_rng(seed)
    d = build_q6_geometric_substrate()
    D0, D1, K0, P2 = d["D0"], d["D1"], d["K0"], d["P2"]
    Phi = rng.normal(scale=0.2, size=64)
    A = rng.normal(size=192)
    lam = rng.normal(size=64)
    Ag = gauge_transform_q6(A, lam, D0)
    e0 = q6_substrate_energy(Phi, A, d, coupling)
    e1 = q6_substrate_energy(Phi, Ag, d, coupling)
    KA = q6_maxwell_operator_on_substrate(Phi, d, coupling)
    checks = {
        "d1_d0_exact": bool(np.all(D1 @ D0 == 0)),
        "scalar_mass_spd": bool(np.linalg.eigvalsh(d["M0"])[0] > 0),
        "scalar_stiffness_symmetric": bool(np.array_equal(K0, K0.T)),
        "scalar_stiffness_psd": bool(np.linalg.eigvalsh(K0)[0] > -1e-10),
        "scalar_constant_mode": bool(np.linalg.norm(K0 @ np.ones(64)) < 1e-12),
        "face_average_rows_sum_one": bool(np.allclose(P2.sum(axis=1), 1.0)),
        "constitutive_weights_positive": bool(np.all(e0["face_weights"] > 0)),
        "maxwell_operator_symmetric": bool(np.allclose(KA, KA.T, atol=1e-12)),
        "maxwell_operator_psd": bool(np.linalg.eigvalsh(KA)[0] > -1e-9),
        "gauge_curvature_invariant": bool(np.allclose(e0["flux"], e1["flux"], atol=1e-12)),
        "gauge_total_energy_invariant": bool(abs(e0["total"]-e1["total"]) < 1e-9*max(1.0,abs(e0["total"]))),
        "reciprocal_force_finite": bool(np.all(np.isfinite(substrate_force(Phi,A,d,coupling)))),
    }
    return {
        "audit": "GSH_Q6_GEOMETRIC_SUBSTRATE",
        "seed": seed,
        "coupling": float(coupling),
        "dimensions": d["dims"],
        "ranks": {
            "rank_D0": int(np.linalg.matrix_rank(D0.astype(float))),
            "rank_K0": int(np.linalg.matrix_rank(K0)),
            "rank_D1": int(np.linalg.matrix_rank(D1.astype(float))),
        },
        "checks": checks,
        "all_checks_passed": bool(all(checks.values())),
        "scope": {
            "established": [
                "unit-edge Q6 scalar graph Dirichlet operator and counting mass",
                "positive exponential face constitutive weights",
                "finite gauge invariance from exact D1 D0 = 0",
                "finite symmetric positive-semidefinite Maxwell operator",
                "explicit reciprocal scalar force from the coupled energy",
            ],
            "open": [
                "physical metric/Hodge-star calibration",
                "4D Lorentzian reconstruction and continuum limit",
                "quantisation and photon statistics",
                "experimental evidence for a physical substrate",
            ],
        },
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit_q6_geometric_substrate(), indent=2))

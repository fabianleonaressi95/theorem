"""Finite Maxwell kernel K_Q6 on the cubical Q6 complex.

Conventions (column vectors, integer cochain matrices from
src.rgs_q6_equivariant_cochains.build_q6_cochain_complex):

  C^0 = R^64   vertex cochains      (gauge parameters lambda)
  C^1 = R^192  edge/link cochains   (gauge field A)
  C^2 = R^240  square-face cochains (plaquette fluxes F)

Coboundaries:
  d0 = D0   : 192 x 64,  (d0 lambda)_e = lambda_head - lambda_tail
  d1 = D1   : 240 x 192, (d1 A)_f     = signed sum of A over face boundary

Exactness: d1 d0 = D1 @ D0 = 0 over Z (verified by audit).

Maxwell kernel:
  K = d1^T W d1  with face weight matrix W (default W = I_240).
  K is symmetric positive semidefinite by construction (K = B^T B form),
  and K d0 = d1^T W (d1 d0) = 0 exactly.

Hodge sectors on C^1 (complex is acyclic: beta_1 = 0):
  exact    = im d0            dimension rank(D0) = 63   (gauge zero modes)
  coexact  = ker d0^T         dimension 129           (physical/Coulomb)
  harmonic = ker d1 ∩ ker d0^T = {0}                  (no harmonic 1-modes)

On the coexact sector, d1 is injective and K|_coexact is positive
definite; its top eigenvalue is 12 with multiplicity 5 (the D5 modes).
"""
from __future__ import annotations

import numpy as np

from src.rgs_q6_equivariant_cochains import build_q6_cochain_complex


def build_q6_maxwell_kernel(face_weights=None):
    """Return the Maxwell kernel K = D1^T W D1 and the cochain data.

    face_weights: optional 240x240 symmetric PSD matrix; default identity
    (unit plaquette weights). Gauge invariance follows from D1 D0 = 0;
    positivity of K is guaranteed when W is PSD.
    face_weights: optional 240x240 SPD matrix; default identity (unit
    plaquette weights). The choice is a convention, documented in the
    research note; gauge invariance and K d0 = 0 hold for any W.
    """
    c = build_q6_cochain_complex()
    D0 = np.asarray(c["D0"], dtype=np.int64)   # 192 x 64
    D1 = np.asarray(c["D1"], dtype=np.int64)   # 240 x 192
    if face_weights is None:
        W = np.eye(240)
        W = np.eye(240, dtype=np.int64)
    else:
        W = np.asarray(face_weights, dtype=float)
        if W.shape != (240, 240):
            raise ValueError("face_weights must be 240x240")
        if not np.allclose(W, W.T, atol=1e-12, rtol=0.0):
            raise ValueError("face_weights must be symmetric")
        if np.linalg.eigvalsh(W)[0] < -1e-12:
            raise ValueError("face_weights must be positive semidefinite")
    K = D1.T @ W @ D1                          # 192 x 192
    return {
        "complex": c,
        "D0": D0,
        "D1": D1,
        "W": W,
        "K": K,
        "dims": {"C0": 64, "C1": 192, "C2": 240},
    }


def curvature(D1, A):
    """Plaquette flux F = d1 A = D1 @ A (240-vector)."""
    return np.asarray(D1, dtype=float) @ np.asarray(A, dtype=float)


def maxwell_action(D1, W, A):
    """S[A] = 1/2 F^T W F with F = d1 A.  Gauge invariant iff K d0 = 0."""
    F = curvature(D1, A)
    return 0.5 * float(F @ np.asarray(W, float) @ F)


def gauge_transform(D0, A, lam):
    """A -> A + d0 lambda = A + D0 @ lambda."""
    return np.asarray(A, dtype=float) + np.asarray(D0, dtype=float) @ np.asarray(lam, dtype=float)


def coexact_basis_numeric(D0, tol=1e-10):
    """Orthonormal basis of ker D0^T (the 129-dim coexact sector).

    rank(D0) = 63 < 64, so the null space of D0^T has dimension
    192 - 63 = 129 and starts at row rank(D0) of Vt, not row 64.
    """
    D0t = np.asarray(D0, dtype=float).T              # 64 x 192
    _, s, vtt = np.linalg.svd(D0t)
    rank = int(np.sum(s > tol * (s[0] if s.size else 1.0)))
    return vtt[rank:]                                # (192-rank) x 192


def audit_q6_maxwell_kernel(seed=20261204, n_random=8):
    """Reproducible audit of K_Q6: exact identities + numeric cross-checks."""
    rng = np.random.default_rng(seed)
    d = build_q6_maxwell_kernel()
    D0, D1, K, W = d["D0"], d["D1"], d["K"], d["W"]

    # --- exact integer identities ---
    d1d0_zero = bool(np.all(D1 @ D0 == 0))
    K_d0_zero = bool(np.all(K @ D0 == 0))
    K_symmetric = bool(np.array_equal(K, K.T))

    # --- numeric spectra ---
    Kf = K.astype(float)
    evals_K = np.linalg.eigvalsh(Kf)
    rank_D0 = int(np.linalg.matrix_rank(D0.astype(float)))
    rank_D1 = int(np.linalg.matrix_rank(D1.astype(float)))
    rank_K = int(np.linalg.matrix_rank(Kf, tol=1e-9))
    n_zero_K = int(np.sum(evals_K < 1e-9))

    # top eigenvalue multiplicity (expect 12 with multiplicity 5)
    top = evals_K[-1]
    top_mult = int(np.sum(np.abs(evals_K - top) < 1e-8))

    # --- Hodge sectors ---
    # exact = im D0: check K(D0 lam)=0 for random lambdas (exact ints)
    lam_test = rng.integers(-3, 4, size=(64, n_random))
    gauge_zero_exact = bool(np.all(K @ D0 @ lam_test == 0))
    # harmonic = ker D1 ∩ ker D0^T: dim = 192 - rank(D0) - rank(D1) = 0
    harmonic_dim = 192 - rank_D0 - rank_D1

    # K positive definite on coexact: min eigenvalue of K restricted to
    # ker D0^T via projected matrix
    Q = coexact_basis_numeric(D0)                     # 129 x 192 rows = basis
    K_co = Q @ Kf @ Q.T                               # 129 x 129
    evals_co = np.linalg.eigvalsh(K_co)
    min_coexact = float(evals_co[0])

    # --- gauge invariance of the action (exact for integer lambda) ---
    A = rng.normal(size=192)
    lam = rng.integers(-2, 3, size=64).astype(float)
    A_g = gauge_transform(D0, A, lam)
    F0 = curvature(D1, A)
    F1 = curvature(D1, A_g)
    curvature_invariant = bool(np.allclose(F1, F0, atol=1e-12))
    S0 = maxwell_action(D1, W, A)
    S1 = maxwell_action(D1, W, A_g)
    action_invariant = abs(S1 - S0) <= 1e-9 * max(1.0, abs(S0))

    checks = {
        "d1_d0_zero_exact": d1d0_zero,
        "K_d0_zero_exact": K_d0_zero,
        "K_symmetric_exact": K_symmetric,
        "K_psd_numeric": bool(evals_K[0] > -1e-9),
        "K_kernel_dim_equals_rank_D0": n_zero_K == rank_D0,
        "gauge_directions_in_kernel": gauge_zero_exact,
        "harmonic_dimension_zero": harmonic_dim == 0,
        "K_positive_on_coexact": min_coexact > 1e-9,
        "top_eigenvalue_is_12_mult5": bool(abs(top - 12.0) < 1e-8 and top_mult == 5),
        "curvature_gauge_invariant": curvature_invariant,
        "action_gauge_invariant": action_invariant,
    }
    return {
        "audit": "Q6_MAXWELL_KERNEL_K_Q6",
        "conventions": {
            "D0": "192x64 edge-vertex incidence; d0 lambda = D0 @ lambda",
            "D1": "240x192 face-edge incidence; d1 A = D1 @ A",
            "K": "D1^T W D1, W = I_240 (unit plaquette weights)",
            "action": "S[A] = 1/2 (d1 A)^T W (d1 A)",
        },
        "dimensions": {"C0": 64, "C1": 192, "C2": 240,
                       "rank_D0": rank_D0, "rank_D1": rank_D1,
                       "rank_K": rank_K, "K_nullity": n_zero_K},
        "hodge_sectors": {
            "exact_dim": rank_D0,
            "coexact_dim": 192 - rank_D0,
            "harmonic_dim": harmonic_dim,
            "note": "beta_1 = 0: complex is acyclic; no harmonic 1-modes",
        },
        "spectrum": {
            "K_min": float(evals_K[0]),
            "K_max": float(evals_K[-1]),
            "top_eigenvalue": float(top),
            "top_multiplicity": top_mult,
            "coexact_min_eigenvalue": min_coexact,
            "coexact_max_eigenvalue": float(evals_co[-1]),
        },
        "gauge_test": {
            "seed": seed,
            "n_random": n_random,
            "curvature_invariant": curvature_invariant,
            "action_invariant": action_invariant,
            "action_values": [S0, S1],
        },
        "checks": checks,
        "all_checks_passed": bool(all(checks.values())),
        "scope": {
            "established": [
                "K = D1^T D1 symmetric PSD, K d0 = 0 exactly over Z",
                "gauge orbit = ker K = im d0 (dim 63); physical sector = "
                "coexact (dim 129); no harmonic modes",
                "K|_coexact positive definite, top eigenvalue 12 x5 = D5 modes",
                "action gauge invariance verified numerically (exact for "
                "integer lambda since d1 d0 = 0)",
            ],
            "open": [
                "continuum quotient interpretation and physical normalization "
                "of the exact finite Schur form remain open",
                "Schur-complement quotient form vs S = 32(I+U) and S^-1 "
                "(precision vs covariance) - separate exact computation",
                "continuum 4D Maxwell limit: needs refinement/scaling "
                "theorem; single finite graph proves nothing",
                "face-weight W convention: W = I chosen; alternatives "
                "(e.g. Hodge dual weights) documented but not explored",
            ],
        },
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit_q6_maxwell_kernel(), indent=2, default=float))

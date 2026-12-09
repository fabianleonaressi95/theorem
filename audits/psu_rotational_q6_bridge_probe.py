"""Kinematic PSU--Anti-Twin rotational response probe on the K'un-rooted Q6 grid.

This is an algebraic/numerical consistency audit, NOT a solution of Einstein's
field equations.  The quadratic sheet response is an explicit test
constitutive law q_± = omega_±**2; its coefficient is set to one only to test
parity, scaling, and the 49-sector projection.  No physical kappa_49 is inferred.

Q6 vertices are ordered as T x T: lexicographic triples (a,b), with the
all-zero triple as the K'un reference in each factor.  Thus P49 = P7 ⊗ P7
has rank 49.  The FEEC convention here is D0 = boundary_1.T and
D1 = boundary_2.T, so D1 @ D0 = 0.
"""
from __future__ import annotations

import json
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from audits.q6_boundary_operators import q6_boundary_operators


def trigram_projectors():
    """Return P7 and P49 in the canonical 8 and 64 dimensional bases."""
    p7 = np.diag([0.0] + [1.0] * 7)
    p49 = np.kron(p7, p7)
    return p7, p49


def project_mixed(Q):
    """Project an 8x8 sampled field to the 7x7 mixed sector."""
    p7, _ = trigram_projectors()
    Q = np.asarray(Q, dtype=float)
    if Q.shape != (8, 8):
        raise ValueError(f"expected an 8x8 T x T field, got {Q.shape}")
    return p7 @ Q @ p7


def build_quadratic_sheet_probe():
    """Build a deterministic nonzero relative rotation and quadratic response.

    The entries are a synthetic probe on the two trigram factors, not a
    physical angular-velocity profile derived from a continuum solution.
    """
    a = np.array([0, 1, -1, 1, -1, 1, -1, 1], dtype=float)
    b = np.array([0, 1, 1, -1, -1, 1, 1, -1], dtype=float)
    omega_r = np.outer(a, b)
    omega_c = np.zeros((8, 8), dtype=float)
    omega_plus = omega_c + omega_r
    omega_minus = omega_c - omega_r

    # Minimal even-in-rotation constitutive probe: q_± = omega_±².
    Q_plus = omega_plus**2
    Q_minus = omega_minus**2
    Q49_plus = project_mixed(Q_plus)
    Q49_minus = project_mixed(Q_minus)
    Q49_common = 0.5 * (Q49_plus + Q49_minus)
    Q49_relative = 0.5 * (Q49_plus - Q49_minus)
    return {
        "omega_common_norm": float(np.linalg.norm(omega_c)),
        "omega_relative_norm": float(np.linalg.norm(omega_r)),
        "Q49_plus_norm": float(np.linalg.norm(Q49_plus)),
        "Q49_minus_norm": float(np.linalg.norm(Q49_minus)),
        "Q49_common_norm": float(np.linalg.norm(Q49_common)),
        "Q49_relative_norm": float(np.linalg.norm(Q49_relative)),
        "Q49_common": Q49_common,
        "Q49_relative": Q49_relative,
        "omega_r": omega_r,
    }


def feec_gauge_probe(seed=20261207):
    """Verify D1 D0=0 and invariance of face curvature under A -> A+D0 chi."""
    ops = q6_boundary_operators()
    boundary_1 = np.asarray(ops["D1"], dtype=np.int64)  # 64 x 192
    boundary_2 = np.asarray(ops["D2"], dtype=np.int64)  # 192 x 240
    D0 = boundary_1.T                                  # 192 x 64
    D1 = boundary_2.T                                  # 240 x 192
    if D0.shape != (192, 64) or D1.shape != (240, 192):
        raise AssertionError("unexpected Q6 incidence dimensions")
    chain = D1 @ D0
    if np.any(chain):
        raise AssertionError("D1 @ D0 is not exactly zero")

    rng = np.random.default_rng(seed)
    A = rng.normal(size=192)
    chi = rng.normal(size=64)
    F = D1 @ A
    F_gauged = D1 @ (A + D0 @ chi)
    residual = float(np.linalg.norm(F_gauged - F))
    if residual > 1e-12:
        raise AssertionError(f"face curvature is not gauge invariant: {residual}")
    return {
        "vertices": 64,
        "edges": 192,
        "faces": 240,
        "D0_shape": list(D0.shape),
        "D1_shape": list(D1.shape),
        "D1D0_max_abs": int(np.max(np.abs(chain))),
        "curvature_norm": float(np.linalg.norm(F)),
        "gauge_invariance_residual": residual,
    }


def run_audit():
    p7, p49 = trigram_projectors()
    if int(round(np.trace(p7))) != 7 or int(round(np.trace(p49))) != 49:
        raise AssertionError("incorrect K'un-rooted projector ranks")
    probe = build_quadratic_sheet_probe()
    if probe["omega_common_norm"] != 0.0:
        raise AssertionError("probe must have zero common rotation")
    if probe["omega_relative_norm"] == 0.0:
        raise AssertionError("relative rotation must be nonzero")
    if probe["Q49_common_norm"] <= 1e-12:
        raise AssertionError("quadratic even response did not activate mixed sector")
    if probe["Q49_relative_norm"] > 1e-12:
        raise AssertionError("even response should be common under sheet exchange")

    # Homogeneity test: q(lambda omega) = lambda^2 q(omega).
    lam = 1.75
    Q_scaled = project_mixed((lam * probe["omega_r"]) ** 2)
    scaling_residual = float(
        np.linalg.norm(Q_scaled - lam**2 * probe["Q49_common"])
    )
    if scaling_residual > 1e-12:
        raise AssertionError("quadratic response scaling failed")

    feec = feec_gauge_probe()
    return {
        "status": "PASS",
        "epistemic_status": "KINEMATIC_NUMERICAL_PROBE_ONLY",
        "projector_ranks": {"P7": 7, "P49": 49},
        "sheet_response": {
            k: v for k, v in probe.items()
            if k not in {"Q49_common", "Q49_relative", "omega_r"}
        },
        "quadratic_scaling_residual": scaling_residual,
        "feec_gauge_probe": feec,
        "not_established": [
            "Einstein-equation solution",
            "physical value of kappa_49",
            "continuum throat regularity or Israel matching",
            "a dynamical PSU source for the quadratic response",
            "convergence of this synthetic probe to a continuum field",
        ],
    }


if __name__ == "__main__":
    print(json.dumps(run_audit(), indent=2, sort_keys=True))

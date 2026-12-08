"""A 3D cut-and-project model decorated by the 64 Q6 hexagrams.

This is a product-type 6D -> 3D model-set candidate with irrational slope
sqrt(2). It is not the canonical icosahedral projection.
"""
from __future__ import annotations
from itertools import product
from math import sqrt
import numpy as np
from src.psu_antitwin_q6_hexagram_charge import hexagram_data


def cut_project_matrices():
    """Return orthonormal 3x6 physical and internal projection matrices."""
    c, s = 1.0 / sqrt(3.0), sqrt(2.0 / 3.0)
    eye = np.eye(3)
    return np.hstack((c * eye, s * eye)), np.hstack((-s * eye, c * eye))


def q6_internal_decorations():
    """64 bounded internal shifts from Q_total, Q_delta and Q_cross."""
    d = hexagram_data()
    return np.column_stack((d["Q_total"] / 6.0,
                            d["Q_delta"] / 6.0,
                            d["Q_cross"] / 9.0)).astype(float)


def audit_cut_project_model():
    p, w = cut_project_matrices()
    q = q6_internal_decorations()
    checks = {
        "physical_rows_orthonormal": np.allclose(p @ p.T, np.eye(3), atol=1e-14),
        "internal_rows_orthonormal": np.allclose(w @ w.T, np.eye(3), atol=1e-14),
        "physical_internal_orthogonal": np.allclose(p @ w.T, np.zeros((3, 3)), atol=1e-14),
        "combined_matrix_orthogonal": np.allclose(np.vstack((p, w)) @ np.vstack((p, w)).T,
                                                   np.eye(6), atol=1e-14),
        "decoration_shape_64_by_3": q.shape == (64, 3),
        "decorations_bounded": np.max(np.abs(q)) <= 1.0 + 1e-14,
    }
    return {
        "audit": "Q6_DECORATED_6D_TO_3D_CUT_AND_PROJECT",
        "checks": checks,
        "all_checks_passed": bool(all(checks.values())),
        "slope": "tan(theta)=sqrt(2)",
        "symmetry_claim": "product/orthorhombic construction; not icosahedral",
        "exact_scope": ["orthogonal 3+3 decomposition",
                        "64 finite Q6 decoration vectors from declared observables"],
        "open_scope": ["icosahedral projection and golden-ratio module",
                       "physical calibration of Q6 decorations",
                       "experimental diffraction match",
                       "PSU/Anti-Twin spacetime interpretation"],
    }


def enumerate_q6_patch(bound=2, window_halfwidth=0.6, coupling=0.15):
    """Enumerate accepted (n,v) for n in [-bound,bound]^6.

    Acceptance: P_perp n + coupling*q6(v) belongs to the centered cube
    [-window_halfwidth,window_halfwidth]^3. This is a finite truncation.
    """
    if not isinstance(bound, int) or bound < 0:
        raise ValueError("bound must be a nonnegative integer")
    if window_halfwidth <= 0:
        raise ValueError("window_halfwidth must be positive")
    if coupling < 0:
        raise ValueError("coupling must be nonnegative")
    p, w = cut_project_matrices()
    decorations = q6_internal_decorations()
    points, labels, indices, internal = [], [], [], []
    for ntuple in product(range(-bound, bound + 1), repeat=6):
        n = np.asarray(ntuple, dtype=float)
        xpar, xperp = p @ n, w @ n
        shifted = xperp[None, :] + coupling * decorations
        mask = np.all(np.abs(shifted) <= window_halfwidth, axis=1)
        for v in np.flatnonzero(mask):
            points.append(xpar.copy())
            labels.append(int(v))
            indices.append(ntuple)
            internal.append(shifted[v].copy())
    return {
        "points": np.asarray(points, dtype=float).reshape((-1, 3)),
        "labels": np.asarray(labels, dtype=np.int64),
        "lattice_indices": np.asarray(indices, dtype=np.int64).reshape((-1, 6)),
        "internal_coordinates": np.asarray(internal, dtype=float).reshape((-1, 3)),
        "bound": bound, "window_halfwidth": float(window_halfwidth),
        "coupling": float(coupling), "finite_truncation": True,
    }


def structure_factor(points, wavevectors, weights=None):
    """Compute S(k)=|sum_j w_j exp(-i k.x_j)|^2/N."""
    x, k = np.asarray(points, dtype=float), np.asarray(wavevectors, dtype=float)
    if x.ndim != 2 or x.shape[1] != 3:
        raise ValueError("points must have shape (N,3)")
    if k.ndim == 1:
        k = k.reshape((1, -1))
    if k.ndim != 2 or k.shape[1] != 3:
        raise ValueError("wavevectors must have shape (M,3)")
    if len(x) == 0:
        raise ValueError("points must be nonempty")
    a = np.ones(len(x), dtype=complex) if weights is None else np.asarray(weights, dtype=complex)
    if a.shape != (len(x),):
        raise ValueError("weights must have one entry per point")
    amplitude = np.exp(-1j * (k @ x.T)) @ a
    return np.abs(amplitude) ** 2 / len(x)

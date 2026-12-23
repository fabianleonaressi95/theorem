"""Candidate explicit map Q6 -> S^2 via the D6 -> H3 cut-and-project.

PR #1439 (open) certifies, over Q(sqrt(5)), that the 64 sign vertices
{+-1}^6 of D6 project under the published orthogonal 6x6 matrix to two
3-spaces, giving 64 distinct radial directions on each S^2, with every
Q6 edge mapping to squared length 2 in both spaces.

This module provides the NUMERIC (floating-point) version of that
projection plus utilities to test the candidate map against real gaze
frames:

  state s (0..63, hypercube bits b_k = (s>>k)&1)
      -> sign vertex v_i = (-1)^{b_i}
      -> p = v @ P_parallel   (3-vector, unnormalised)
      -> direction p / |p|    in S^2.

IMPORTANT CORRECTION (verified numerically at 30 digits): the radial
projection is DEGENERATE -- both P_parallel and P_perp produce exactly
32 distinct directions, each hit by exactly 2 of the 64 sign vertices
(e.g. states 0 and 56 give proportional projections).  PR #1439's
certificate of "64 distinct radial directions" compared unsimplified
sympy expressions structurally, so mathematically equal directions
counted as distinct.  The candidate map is therefore 2-to-1, not
injective; it remains a CONDITIONAL/OPEN candidate only.

The identification of this S^2 with the visual/gaze sphere is a
CONDITIONAL hypothesis tested by kabsch_alignment against empirical
per-state (h,v) frames -- NOT a proved correspondence.
"""
from __future__ import annotations

import numpy as np

# Orthogonal 6x6 matrix M (rows l_i) from Al-Siyabi, Koca & Koca (2020),
# Symmetry 12, 1983, eq. (5); Q = M / sqrt(2(2+tau)), tau = (1+sqrt5)/2.
# First three columns = E_parallel, last three = E_perp (PR #1439).
_TAU = (1.0 + np.sqrt(5.0)) / 2.0
_SCALE = np.sqrt(2.0 * (2.0 + _TAU))
_M = np.array([
    [1.0, _TAU, 0.0, _TAU, -1.0, 0.0],
    [-1.0, _TAU, 0.0, -_TAU, -1.0, 0.0],
    [0.0, 1.0, _TAU, 0.0, _TAU, -1.0],
    [0.0, 1.0, -_TAU, 0.0, _TAU, 1.0],
    [_TAU, 0.0, 1.0, -1.0, 0.0, _TAU],
    [-_TAU, 0.0, 1.0, 1.0, 0.0, _TAU],
])
Q = _M / _SCALE
P_PARALLEL = Q[:, :3]
P_PERP = Q[:, 3:]


def sign_vertices(states=None) -> np.ndarray:
    """(n,6) +-1 sign vectors for state indices; bit k -> coordinate k.

    Convention: v_i = (-1)^{b_i} with b_i = (s >> i) & 1.  The
    antipodal state s^63 maps to -v (all signs flipped)."""
    if states is None:
        states = np.arange(64)
    bits = ((np.asarray(states, dtype=int)[:, None]
             >> np.arange(6)[None, :]) & 1)
    return 1.0 - 2.0 * bits   # b=0 -> +1, b=1 -> -1


def projected_points(states=None, perp: bool = False) -> np.ndarray:
    """(n,3) unnormalised projections of the sign vertices."""
    P = P_PERP if perp else P_PARALLEL
    return sign_vertices(states) @ P


def s2_directions(states=None, perp: bool = False) -> np.ndarray:
    """(n,3) unit radial directions on S^2 (the candidate Q6->S^2)."""
    p = projected_points(states, perp=perp)
    return p / np.linalg.norm(p, axis=1, keepdims=True)


def angles_to_s2(hv) -> np.ndarray:
    """(h,v) gaze angles in radians -> unit S^2 directions.

    Convention (declared): h = azimuth from forward, v = elevation.
    p = (cos v * sin h, sin v, cos v * cos h).  This is ONE choice of
    chart; the Kabsch alignment absorbs global rotations but not
    chart distortions, so a poor fit is evidence against THIS chart,
    not against every chart."""
    hv = np.asarray(hv, dtype=float)
    h, v = hv[:, 0], hv[:, 1]
    return np.stack([np.cos(v) * np.sin(h),
                     np.sin(v),
                     np.cos(v) * np.cos(h)], axis=1)


def kabsch_rotation(F: np.ndarray, D: np.ndarray) -> np.ndarray:
    """Rotation R maximising sum_i <R F_i, D_i> (F,D unit vectors,
    paired by index).  Returns R with det +1."""
    H = F.T @ D
    U, _s, Vt = np.linalg.svd(H)
    R = Vt.T @ U.T
    if np.linalg.det(R) < 0:
        Vt[-1] *= -1
        R = Vt.T @ U.T
    return R


def alignment_report(F: np.ndarray, D: np.ndarray,
                     n_perm: int = 200, seed: int = 0) -> dict:
    """Compare empirical frame directions F (64,3) with the projected
    Q6 directions D (64,3), paired by state index.

    Reports the mean cosine after optimal rigid alignment and a
    permutation null (state labels shuffled) for calibration.
    NUMERIC diagnostic -- a high aligned cosine supports (does not
    prove) the candidate map."""
    F = np.asarray(F, float)
    D = np.asarray(D, float)
    F = F / np.linalg.norm(F, axis=1, keepdims=True)
    D = D / np.linalg.norm(D, axis=1, keepdims=True)
    R = kabsch_rotation(F, D)
    cos_aligned = float(np.mean(np.sum((F @ R.T) * D, axis=1)))
    rng = np.random.default_rng(seed)
    null = np.empty(n_perm)
    for i in range(n_perm):
        perm = rng.permutation(len(D))
        Rp = kabsch_rotation(F, D[perm])
        null[i] = np.mean(np.sum((F @ Rp.T) * D[perm], axis=1))
    return {
        "mean_cos_aligned": cos_aligned,
        "null_mean": float(null.mean()),
        "null_std": float(null.std()),
        "null_max": float(null.max()),
        "z_vs_null": float((cos_aligned - null.mean())
                           / max(null.std(), 1e-12)),
        "n_states": int(len(F)),
    }

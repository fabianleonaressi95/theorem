#!/usr/bin/env python3
"""Finite Zernike modal basis and an explicit, non-forced Q6 bridge.

Convention:
  Z[n,m,c](rho,theta) = N_nm R_n^m(rho) cos(m theta)
  Z[n,m,s](rho,theta) = N_nm R_n^m(rho) sin(m theta)

The disk inner product is normalized by 1/pi. Thus every listed real mode
has unit norm. For m=0 only the cosine-labelled mode exists.

A map from the 64 Q6 states to modal coefficients is NOT inferred here:
callers must supply the measured/calibrated coefficient maps explicitly.
"""
from __future__ import annotations

from dataclasses import dataclass
from math import comb, cos, sin, sqrt
from typing import Iterable

import numpy as np


@dataclass(frozen=True, order=True)
class Mode:
    n: int
    m: int
    part: str


def radial_terms(n: int, m: int) -> dict[int, int]:
    """Exact coefficients of R_n^m(rho), keyed by radial power."""
    if n < 0 or m < 0 or m > n or (n - m) % 2:
        raise ValueError("Require n >= m >= 0 and n-m even")
    out: dict[int, int] = {}
    for k in range((n - m) // 2 + 1):
        power = n - 2 * k
        coefficient = ((-1) ** k) * comb(n - k, k) * comb(n - 2 * k, (n - m) // 2 - k)
        out[power] = coefficient
    return out


def radial_polynomial(n: int, m: int, rho: np.ndarray | float):
    """Evaluate the standard radial Zernike polynomial R_n^m."""
    result = 0.0
    for power, coefficient in radial_terms(n, m).items():
        result = result + coefficient * np.asarray(rho) ** power
    return result


def mode_list(max_order: int) -> tuple[Mode, ...]:
    if max_order < 0:
        raise ValueError("max_order must be nonnegative")
    modes = []
    for n in range(max_order + 1):
        for m in range(n % 2, n + 1, 2):
            modes.append(Mode(n, m, "c"))
            if m:
                modes.append(Mode(n, m, "s"))
    return tuple(modes)


def normalization(mode: Mode) -> float:
    return sqrt(mode.n + 1) if mode.m == 0 else sqrt(2 * (mode.n + 1))


def evaluate_mode(mode: Mode, rho, theta):
    angular = cos(mode.m * theta) if mode.part == "c" else sin(mode.m * theta)
    return normalization(mode) * radial_polynomial(mode.n, mode.m, rho) * angular


def rotation_matrix(modes: Iterable[Mode], angle: float) -> np.ndarray:
    """Coefficient action for f(rho,theta) -> f(rho,theta-angle).

    Each ordered cosine/sine pair has block
    [[cos(m a), -sin(m a)], [sin(m a), cos(m a)]].
    """
    modes = tuple(modes)
    index = {mode: i for i, mode in enumerate(modes)}
    if len(index) != len(modes):
        raise ValueError("Duplicate modes")
    R = np.zeros((len(modes), len(modes)), dtype=float)
    for i, mode in enumerate(modes):
        if mode.part == "c":
            R[i, i] = 1.0 if mode.m == 0 else cos(mode.m * angle)
            if mode.m:
                partner = Mode(mode.n, mode.m, "s")
                if partner not in index:
                    raise ValueError(f"Missing sine partner for {mode}")
                R[i, index[partner]] = -sin(mode.m * angle)
        elif mode.part == "s":
            partner = Mode(mode.n, mode.m, "c")
            if partner not in index:
                raise ValueError(f"Missing cosine partner for {mode}")
            R[i, index[partner]] = sin(mode.m * angle)
            R[i, i] = cos(mode.m * angle)
        else:
            raise ValueError("part must be 'c' or 's'")
    return R


def rotated_cross_gram(max_order: int, angle: float) -> tuple[tuple[Mode, ...], np.ndarray]:
    """Cross-Gram for identical, concentric unit pupils under rotation."""
    modes = mode_list(max_order)
    return modes, rotation_matrix(modes, angle)


def q6_state_features(left_coefficients: np.ndarray, right_coefficients: np.ndarray,
                      transport: np.ndarray) -> np.ndarray:
    """Build 64 mismatch rows e_(l,r)=a_L(l)-T a_R(r), index l+8*r.

    Coefficient maps must be supplied from data or an independently justified
    model; this function does not infer a Zernike/Q6 correspondence.
    """
    A = np.asarray(left_coefficients, dtype=float)
    B = np.asarray(right_coefficients, dtype=float)
    T = np.asarray(transport, dtype=float)
    if A.ndim != 2 or B.ndim != 2 or A.shape[0] != 8 or B.shape[0] != 8:
        raise ValueError("left/right coefficient maps must have shape 8 x K")
    if A.shape[1] != B.shape[1] or T.shape != (A.shape[1], A.shape[1]):
        raise ValueError("Incompatible modal dimensions or transport matrix")
    E = np.empty((64, A.shape[1]), dtype=float)
    for r in range(8):
        for l in range(8):
            E[l + 8 * r] = A[l] - T @ B[r]
    return E


def induced_q6_coupling(E: np.ndarray) -> np.ndarray:
    """PSD 64x64 Gram coupling K_Z=E E^T; no diagonal ansatz is imposed."""
    E = np.asarray(E, dtype=float)
    if E.ndim != 2 or E.shape[0] != 64:
        raise ValueError("E must have 64 rows in the declared Q6 state order")
    K = E @ E.T
    return 0.5 * (K + K.T)


def diagonal_projector() -> np.ndarray:
    """Rank-8 projector onto l=r, including (0,0)."""
    P = np.zeros((64, 64), dtype=float)
    for l in range(8):
        P[l + 8 * l, l + 8 * l] = 1.0
    return P


def proportionality_residual(A: np.ndarray, B: np.ndarray) -> tuple[float, float]:
    """Best Frobenius scalar-fit residual ||A-cB||_F/||A||_F and c."""
    A = np.asarray(A, dtype=float)
    B = np.asarray(B, dtype=float)
    denom = float(np.sum(B * B))
    if denom == 0.0:
        raise ValueError("Reference matrix B is zero")
    c = float(np.sum(A * B) / denom)
    norm = float(np.linalg.norm(A))
    residual = float(np.linalg.norm(A - c * B) / norm) if norm else 0.0
    return residual, c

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


# --- Zeckendorf indexing and discrete Q6 Leibniz calculus -----------------

def fibonacci_value(index: int) -> int:
    """Fibonacci convention F_0=0, F_1=1; Zeckendorf uses indices >= 2."""
    if index < 0:
        raise ValueError("Fibonacci index must be nonnegative")
    a, b = 0, 1
    for _ in range(index):
        a, b = b, a + b
    return a


def zeckendorf_indices(value: int) -> tuple[int, ...]:
    """Canonical Zeckendorf indices for value >= 0, with F_2=1,F_3=2.

    Zero is represented by the empty tuple. Returned indices are increasing
    and no two are consecutive.
    """
    if value < 0:
        raise ValueError("Zeckendorf coding requires a nonnegative integer")
    if value == 0:
        return ()
    fibs = [1, 2]
    while fibs[-1] <= value:
        fibs.append(fibs[-1] + fibs[-2])
    remainder = value
    chosen = []
    for pos in range(len(fibs) - 1, -1, -1):
        if fibs[pos] <= remainder:
            chosen.append(pos + 2)
            remainder -= fibs[pos]
    if remainder:
        raise AssertionError("Zeckendorf greedy expansion left a remainder")
    return tuple(sorted(chosen))


def decode_zeckendorf(indices: Iterable[int]) -> int:
    """Decode a nonconsecutive set of Fibonacci indices (F_2=1,F_3=2)."""
    indices = tuple(sorted(indices))
    if len(set(indices)) != len(indices):
        raise ValueError("Duplicate Fibonacci indices")
    if any(i < 2 for i in indices):
        raise ValueError("Zeckendorf indices must be at least 2")
    if any(b - a == 1 for a, b in zip(indices, indices[1:])):
        raise ValueError("Consecutive Fibonacci indices are forbidden")
    return sum(fibonacci_value(i) for i in indices)


def zernike_mode_from_rank(rank: int) -> Mode:
    """Map a 1-based shell rank to a real Zernike mode.

    Shell n contains signed angular labels m=-n,-n+2,...,n.
    Negative m denotes the sine mode; positive m denotes cosine; m=0
    denotes the axisymmetric mode. This is the canonical enumeration used
    in the Zeckendorf-Zernike audit.
    """
    if rank < 1:
        raise ValueError("Zernike rank must be positive")
    n = 0
    while rank > (n + 1) * (n + 2) // 2:
        n += 1
    offset = rank - n * (n + 1) // 2 - 1
    signed_m = -n + 2 * offset
    if signed_m == 0:
        return Mode(n, 0, "c")
    return Mode(n, abs(signed_m), "s" if signed_m < 0 else "c")


def q6_state_index(left: int, right: int) -> int:
    """Index (l,r) in F_2^3 x F_2^3 as l+8r; each input is in [0,7]."""
    if not (0 <= left < 8 and 0 <= right < 8):
        raise ValueError("left and right labels must lie in 0..7")
    return left + 8 * right


def q6_zeckendorf_zernike_label(left: int, right: int):
    """Return (Q6 positional index, Zeckendorf(rank), Zernike mode).

    The mode rank is index+1 so that the 64 states label the first 64
    admissible modes. This is a canonical indexing bijection only: it does
    not preserve XOR, Hamming adjacency, Fano incidence, or Q6 sectors.
    """
    index = q6_state_index(left, right)
    rank = index + 1
    return index, zeckendorf_indices(rank), zernike_mode_from_rank(rank)


def q6_forward_difference(values: np.ndarray, factor: str, bit: int) -> np.ndarray:
    """Forward difference D_i f(q)=f(q with bit flipped)-f(q).

    State order is q=l+8r, with l,r in 0..7. factor is 'L' or 'R';
    bit is 0,1,2. This matches the convention in audit_q6_leibniz_sectors.py.
    """
    values = np.asarray(values)
    if values.shape != (64,):
        raise ValueError("Q6 function must be a vector of length 64")
    if factor not in ("L", "R") or bit not in (0, 1, 2):
        raise ValueError("factor must be 'L'/'R' and bit must be 0,1,2")
    mask = 1 << bit
    out = np.empty_like(values)
    for right in range(8):
        for left in range(8):
            q = left + 8 * right
            flipped = ((left ^ mask) + 8 * right) if factor == "L" else (left + 8 * (right ^ mask))
            out[q] = values[flipped] - values[q]
    return out


def q6_leibniz_residual(f: np.ndarray, g: np.ndarray, factor: str, bit: int) -> float:
    """Residual for D(fg)=g Df + f Dg + (Df)(Dg), forward-difference convention."""
    f = np.asarray(f)
    g = np.asarray(g)
    if f.shape != (64,) or g.shape != (64,):
        raise ValueError("f and g must be Q6 functions of length 64")
    df = q6_forward_difference(f, factor, bit)
    dg = q6_forward_difference(g, factor, bit)
    lhs = q6_forward_difference(f * g, factor, bit)
    rhs = g * df + f * dg + df * dg
    return float(np.max(np.abs(lhs - rhs)))


def q6_leibniz_defect(f: np.ndarray, g: np.ndarray, factor: str, bit: int) -> np.ndarray:
    """Return the twisted Leibniz defect (Df)(Dg) in the Q6 state basis."""
    return (q6_forward_difference(f, factor, bit)
            * q6_forward_difference(g, factor, bit))

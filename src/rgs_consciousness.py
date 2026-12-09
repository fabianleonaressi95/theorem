"""Classical reference model for the RGS–PSU consciousness research programme.

This module implements a deliberately modest, falsifiable network model. It
does NOT compute IIT Phi, PCI, phenomenal consciousness, or a quantum effect.
Q6 is a finite mathematical test substrate, not asserted to be neural.
"""
from __future__ import annotations
from dataclasses import dataclass
from typing import Iterable
import numpy as np
from numpy.typing import NDArray

FloatArray = NDArray[np.float64]


def q6_adjacency() -> FloatArray:
    """64 x 64 adjacency of the Hamming-distance-one six-cube."""
    a = np.zeros((64, 64), dtype=float)
    for i in range(64):
        for j in range(i + 1, 64):
            if (i ^ j).bit_count() == 1:
                a[i, j] = a[j, i] = 1.0
    return a


def normalized_adjacency(adjacency: FloatArray) -> FloatArray:
    """Symmetric degree normalization; isolated vertices remain zero."""
    a = np.asarray(adjacency, dtype=float)
    if a.ndim != 2 or a.shape[0] != a.shape[1]:
        raise ValueError("adjacency must be square")
    if not np.all(np.isfinite(a)) or not np.allclose(a, a.T, atol=1e-12):
        raise ValueError("adjacency must be finite and symmetric")
    degree = a.sum(axis=1)
    inv = np.zeros_like(degree)
    mask = degree > 0
    inv[mask] = 1.0 / np.sqrt(degree[mask])
    return inv[:, None] * a * inv[None, :]


def two_sheet_operator(adjacency: FloatArray | None = None,
                       coupling: float = 0.0,
                       normalize: bool = True) -> FloatArray:
    """Exchange-symmetric block operator [[W,kI],[kI,W]]."""
    if not np.isfinite(coupling):
        raise ValueError("coupling must be finite")
    a = q6_adjacency() if adjacency is None else np.asarray(adjacency, dtype=float)
    if a.ndim != 2 or a.shape[0] != a.shape[1] or not np.allclose(a, a.T):
        raise ValueError("adjacency must be square and symmetric")
    if normalize:
        a = normalized_adjacency(a)
    n = a.shape[0]
    return np.block([[a, coupling * np.eye(n)],
                     [coupling * np.eye(n), a]])


@dataclass(frozen=True)
class Simulation:
    time: FloatArray
    activity: FloatArray
    self_model: FloatArray


def simulate(operator: FloatArray, *, steps: int = 500, dt: float = 0.02,
             gain: float = 1.0, feedback: float = 0.25,
             memory_tau: float = 0.5,
             initial: Iterable[float] | None = None,
             input_series: FloatArray | None = None) -> Simulation:
    r"""Euler integrate dx=-x+tanh(g W x+lambda m+u), dm=(x-m)/tau."""
    w = np.asarray(operator, dtype=float)
    if w.ndim != 2 or w.shape[0] != w.shape[1] or not np.all(np.isfinite(w)):
        raise ValueError("operator must be a finite square matrix")
    if steps < 1 or dt <= 0 or memory_tau <= 0:
        raise ValueError("steps, dt and memory_tau must be positive")
    if not all(np.isfinite(v) for v in (gain, feedback, dt, memory_tau)):
        raise ValueError("parameters must be finite")
    n = w.shape[0]
    x0 = np.zeros(n) if initial is None else np.asarray(initial, dtype=float)
    if x0.shape != (n,) or not np.all(np.isfinite(x0)):
        raise ValueError("initial must be a finite vector matching operator")
    u = np.zeros((steps, n)) if input_series is None else np.asarray(input_series, dtype=float)
    if u.shape != (steps, n) or not np.all(np.isfinite(u)):
        raise ValueError("input_series must have shape (steps,n) and be finite")
    x = np.zeros((steps + 1, n))
    m = np.zeros_like(x)
    x[0] = x0
    m[0] = x0
    for k in range(steps):
        dx = -x[k] + np.tanh(gain * (w @ x[k]) + feedback * m[k] + u[k])
        dm = (x[k] - m[k]) / memory_tau
        x[k + 1] = x[k] + dt * dx
        m[k + 1] = m[k] + dt * dm
    return Simulation(np.arange(steps + 1) * dt, x, m)


def exchange_sectors(vector: FloatArray) -> tuple[FloatArray, FloatArray]:
    """Orthogonal exchange-even/odd coordinates."""
    x = np.asarray(vector, dtype=float)
    if x.ndim != 1 or x.size % 2:
        raise ValueError("vector length must be even")
    n = x.size // 2
    return (x[:n] + x[n:]) / np.sqrt(2), (x[:n] - x[n:]) / np.sqrt(2)


def participation_ratio(samples: FloatArray) -> float:
    """Effective covariance rank; differentiation proxy, not IIT Phi."""
    x = np.asarray(samples, dtype=float)
    if x.ndim != 2 or x.shape[0] < 2 or not np.all(np.isfinite(x)):
        raise ValueError("samples must be finite 2D data with >=2 rows")
    y = x - x.mean(axis=0, keepdims=True)
    eig = np.clip(np.linalg.eigvalsh(y.T @ y / (x.shape[0] - 1)), 0, None)
    total = eig.sum()
    return 0.0 if total <= np.finfo(float).eps else float(total**2 / (eig @ eig))


def recurrence(samples: FloatArray, lag: int = 1) -> float:
    """Mean node-wise lag correlation; constant channels are omitted."""
    x = np.asarray(samples, dtype=float)
    if x.ndim != 2 or lag < 1 or lag >= x.shape[0]:
        raise ValueError("invalid samples or lag")
    a, b = x[:-lag].copy(), x[lag:].copy()
    a -= a.mean(axis=0, keepdims=True)
    b -= b.mean(axis=0, keepdims=True)
    den = np.sqrt((a*a).sum(axis=0) * (b*b).sum(axis=0))
    valid = den > np.finfo(float).eps
    if not np.any(valid):
        return 0.0
    return float(np.mean(((a*b).sum(axis=0)[valid]) / den[valid]))


def perturbational_spread(operator: FloatArray, *, node: int,
                          horizon: int = 20, threshold: float = 1e-3,
                          gain: float = 1.0) -> float:
    """Linear impulse-spread proxy; explicitly NOT the published PCI."""
    w = np.asarray(operator, dtype=float)
    if w.ndim != 2 or w.shape[0] != w.shape[1]:
        raise ValueError("operator must be square")
    n = w.shape[0]
    if not 0 <= node < n or horizon < 1 or threshold < 0:
        raise ValueError("invalid node, horizon or threshold")
    state = np.zeros(n)
    state[node] = 1.0
    peak = np.abs(state)
    for _ in range(horizon):
        state = -state + gain * (w @ state)
        peak = np.maximum(peak, np.abs(state))
    return float(np.count_nonzero(peak > threshold) / n)

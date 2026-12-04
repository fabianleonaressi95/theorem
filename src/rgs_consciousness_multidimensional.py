"""Multidimensional extension of the RGS–PSU classical reference model.

Operational channels are not phenomenal qualities. The optional phenomenal
coordinate is deliberately not simulated or inferred from these observables.
"""
from __future__ import annotations
from dataclasses import dataclass
import numpy as np
from numpy.typing import NDArray

FloatArray = NDArray[np.float64]

CHANNELS = (
    "sensorimotor", "affective_homeostatic", "semantic",
    "social", "temporal_memory", "metacognitive_monitor", "executive_control",
)


@dataclass(frozen=True)
class MultiSimulation:
    time: FloatArray
    state: FloatArray       # (time, sheet, node, channel)
    memory: FloatArray      # leaky first-order state trace
    monitor: FloatArray     # leaky prediction-error monitor; not phenomenal


def simulate_multidimensional(
    within_sheet: FloatArray,
    *,
    steps: int = 300,
    dt: float = 0.01,
    gain: float = 1.0,
    sheet_coupling: float = 0.0,
    channel_coupling: FloatArray | None = None,
    memory_feedback: float = 0.2,
    memory_tau: float = 0.5,
    monitor_gain: float = 0.1,
    monitor_tau: float = 0.25,
    drive: FloatArray | None = None,
    initial: FloatArray | None = None,
) -> MultiSimulation:
    """Euler model with two exchange-symmetric sheets and D operational channels.

    xdot[s,n,a] = -x + tanh(g W x + k x[1-s] + x K^T
                             + lambda m + u)
    mdot = (x-m)/tau_m
    qdot = (|x-m|-q)/tau_q

    q is a prediction-error monitor, not a validated self-model or measure
    of awareness. K is an explicit cross-channel coupling matrix.
    """
    w = np.asarray(within_sheet, dtype=float)
    if w.ndim != 2 or w.shape[0] != w.shape[1] or not np.all(np.isfinite(w)):
        raise ValueError("within_sheet must be finite and square")
    if steps < 1 or dt <= 0 or memory_tau <= 0 or monitor_tau <= 0:
        raise ValueError("steps, dt and time constants must be positive")
    pars = (gain, sheet_coupling, memory_feedback, monitor_gain, dt,
            memory_tau, monitor_tau)
    if not all(np.isfinite(v) for v in pars):
        raise ValueError("parameters must be finite")
    n = w.shape[0]
    d = len(CHANNELS)
    k = np.zeros((d, d)) if channel_coupling is None else np.asarray(channel_coupling, dtype=float)
    if k.shape != (d, d) or not np.all(np.isfinite(k)):
        raise ValueError(f"channel_coupling must have shape ({d},{d}) and be finite")
    x0 = np.zeros((2, n, d)) if initial is None else np.asarray(initial, dtype=float)
    if x0.shape != (2, n, d) or not np.all(np.isfinite(x0)):
        raise ValueError("initial must have shape (2,n,channels) and be finite")
    u = np.zeros((steps, 2, n, d)) if drive is None else np.asarray(drive, dtype=float)
    if u.shape != (steps, 2, n, d) or not np.all(np.isfinite(u)):
        raise ValueError("drive must have shape (steps,2,n,channels) and be finite")
    x = np.zeros((steps + 1, 2, n, d)); x[0] = x0
    m = np.zeros_like(x); m[0] = x0
    q = np.zeros_like(x)
    for t in range(steps):
        within = np.einsum("ij,sjd->sid", w, x[t])
        cross_sheet = x[t, ::-1]
        cross_channel = np.einsum("sna,ba->snb", x[t], k)
        error = x[t] - m[t]
        dx = -x[t] + np.tanh(gain * within + sheet_coupling * cross_sheet
                             + cross_channel + memory_feedback * m[t]
                             + monitor_gain * q[t] + u[t])
        dm = error / memory_tau
        dq = (np.abs(error) - q[t]) / monitor_tau
        x[t + 1] = x[t] + dt * dx
        m[t + 1] = m[t] + dt * dm
        q[t + 1] = q[t] + dt * dq
    return MultiSimulation(np.arange(steps + 1) * dt, x, m, q)


def exchange_residual(state: FloatArray) -> float:
    """Maximum residual under simultaneous exchange of the two sheets."""
    x = np.asarray(state, dtype=float)
    if x.ndim != 4 or x.shape[1] != 2:
        raise ValueError("state must have shape (time,2,n,channels)")
    return float(np.max(np.abs(x[:, 0] - x[:, 1])))


def phenomenal_bridge_status() -> str:
    """No operational observable in this module identifies phenomenal experience."""
    return "OPEN: no phenomenal variable is inferred from operational channels"

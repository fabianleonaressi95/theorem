"""Reproducible toy simulator for a ball in flight coupled to the 64-state Q6 graph.

The aerodynamic trajectory is a standard point-mass model. The Q6 transport is
an explicitly labelled exploratory, norm-preserving graph evolution driven by
the normalized canonical-vesica chord. It is NOT a derived physical law.
"""
from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp

N_STATES = 64
BASE = 0
PSU = np.array([a * 8 for a in range(1, 8)], dtype=int)
ANTI_TWIN = np.array([b for b in range(1, 8)], dtype=int)
MIXED = np.array([a * 8 + b for a in range(1, 8) for b in range(1, 8)], dtype=int)
SECTORS = (np.array([BASE]), PSU, ANTI_TWIN, MIXED)


@dataclass(frozen=True)
class Ball:
    radius: float = 0.11             # m
    mass: float = 0.43               # kg
    drag_coefficient: float = 0.47   # dimensionless
    air_density: float = 1.225       # kg m^-3
    magnus_coefficient: float = 0.0  # N / ((rad s^-1)(m s^-1)); phenomenological
    spin: tuple[float, float, float] = (0.0, 0.0, 0.0)  # rad s^-1
    wind: tuple[float, float, float] = (0.0, 0.0, 0.0)  # m s^-1


def vesica_chord(radius: float, center_distance: float) -> float:
    """Common chord length of two equal circles; zero when disjoint."""
    if radius <= 0 or center_distance < 0:
        raise ValueError("radius must be positive and distance nonnegative")
    if center_distance >= 2.0 * radius:
        return 0.0
    return 2.0 * np.sqrt(max(0.0, radius**2 - center_distance**2 / 4.0))


def normalized_vesica_weight(radius: float, center_distance: float) -> float:
    """Chord normalized by its canonical value sqrt(3)*R at d=R."""
    if radius <= 0 or center_distance < 0:
        raise ValueError("radius must be positive and distance nonnegative")
    return vesica_chord(radius, center_distance) / (np.sqrt(3.0) * radius)


def q6_sector_indices() -> tuple[np.ndarray, ...]:
    """Return disjoint indices with cardinalities (1, 7, 7, 49)."""
    return tuple(s.copy() for s in SECTORS)


def q6_skew_generator() -> np.ndarray:
    """Oriented 6-cube adjacency generator; skew-symmetric, 192 edges.

    State index is 8*a+b, where a,b are three-bit trigram labels.
    Each edge flips exactly one of the six bits. Orient each edge from bit 0
    to bit 1; the resulting real matrix K obeys K.T == -K.
    """
    K = np.zeros((N_STATES, N_STATES), dtype=float)
    for state in range(N_STATES):
        a, b = divmod(state, 8)
        bits = [0, 1, 2]
        for bit in bits:
            na = a ^ (1 << bit)
            nb = b ^ (1 << bit)
            for neighbor, bit_value in ((8 * na + b, (a >> bit) & 1),
                                        (8 * a + nb, (b >> bit) & 1)):
                if bit_value == 0:
                    K[neighbor, state] = 1.0
                    K[state, neighbor] = -1.0
    return K


def _ball_rhs(ball: Ball):
    g = np.array([0.0, 0.0, -9.80665])
    wind = np.asarray(ball.wind, dtype=float)
    spin = np.asarray(ball.spin, dtype=float)
    area = np.pi * ball.radius**2

    def rhs(_t, y):
        velocity = y[3:6]
        relative = velocity - wind
        speed = np.linalg.norm(relative)
        drag = (-0.5 * ball.air_density * ball.drag_coefficient * area
                * speed * relative)
        magnus = ball.magnus_coefficient * np.cross(spin, relative)
        acceleration = g + (drag + magnus) / ball.mass
        return np.concatenate((velocity, acceleration))
    return rhs


def simulate(
    duration: float = 1.5,
    sample_rate: float = 100.0,
    initial_position=(0.0, 0.0, 0.0),
    initial_velocity=(20.0, 0.0, 8.0),
    ball: Ball = Ball(),
    lag_seconds: float | None = None,
    q6_coupling: float = 1.0,
):
    """Simulate flight, lagged vesica geometry, and driven 64-state Q6 transport.

    The default lag R/|v0| makes the initial center displacement approximately
    one ball radius (canonical q=1). Q6 starts in the reference basis state.
    """
    if duration <= 0 or sample_rate <= 0 or q6_coupling < 0:
        raise ValueError("duration/sample_rate must be positive; coupling nonnegative")
    r0 = np.asarray(initial_position, dtype=float)
    v0 = np.asarray(initial_velocity, dtype=float)
    if r0.shape != (3,) or v0.shape != (3,) or np.linalg.norm(v0) == 0:
        raise ValueError("initial position and nonzero velocity must be 3-vectors")

    dt = 1.0 / sample_rate
    times = np.arange(0.0, duration + 0.5 * dt, dt)
    y0 = np.concatenate((r0, v0))
    flight = solve_ivp(_ball_rhs(ball), (0.0, duration), y0, t_eval=times,
                       rtol=1e-9, atol=1e-11, method="DOP853")
    if not flight.success:
        raise RuntimeError(f"flight integration failed: {flight.message}")
    positions = flight.y[:3].T
    velocities = flight.y[3:6].T

    if lag_seconds is None:
        lag_seconds = ball.radius / np.linalg.norm(v0)
    if lag_seconds <= 0:
        raise ValueError("lag_seconds must be positive")
    lag = float(lag_seconds)
    q = np.zeros(len(times))
    chord = np.zeros(len(times))
    # Compare each sample with the later configuration t + lag. This keeps
    # the initial pair canonical (q≈1 for the default lag) instead of
    # fabricating a zero-separation prehistory at t=0.
    for i, t in enumerate(times):
        future_t = min(duration, t + lag)
        future_pos = np.array([np.interp(future_t, times, positions[:, j]) for j in range(3)])
        d = np.linalg.norm(future_pos - positions[i])
        q[i] = d / ball.radius
        chord[i] = vesica_chord(ball.radius, d)

    weights = np.array([normalized_vesica_weight(ball.radius, d)
                        for d in q * ball.radius])
    K = q6_skew_generator()
    psi0 = np.zeros(N_STATES)
    psi0[BASE] = 1.0

    def q6_rhs(t, psi):
        w = float(np.interp(t, times, weights))
        return q6_coupling * w * (K @ psi)

    q6 = solve_ivp(q6_rhs, (times[0], times[-1]), psi0, t_eval=times,
                   rtol=1e-9, atol=1e-11, method="DOP853")
    if not q6.success:
        raise RuntimeError(f"Q6 integration failed: {q6.message}")
    amplitudes = q6.y.T
    sector_norms = np.column_stack([
        np.sum(amplitudes[:, idx] ** 2, axis=1) for idx in SECTORS
    ])
    return {
        "time_s": times,
        "position_m": positions,
        "velocity_m_s": velocities,
        "q": q,
        "vesica_chord_m": chord,
        "vesica_weight": weights,
        "q6_amplitudes": amplitudes,
        "q6_sector_norms": sector_norms,
        "lag_s": np.full(len(times), lag),
        "q6_generator": K,
    }


def write_csv(result, output: str | Path) -> None:
    """Write scalar/vector observables and four sector norms to CSV."""
    path = Path(output)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream)
        writer.writerow([
            "time_s", "x_m", "y_m", "z_m", "vx_m_s", "vy_m_s", "vz_m_s",
            "q=d_over_R", "vesica_chord_m", "vesica_weight",
            "norm_ref", "norm_psu7", "norm_antitwin7", "norm_mixed49",
            "total_norm_squared",
        ])
        for i, t in enumerate(result["time_s"]):
            norms = result["q6_sector_norms"][i]
            writer.writerow([
                t, *result["position_m"][i], *result["velocity_m_s"][i],
                result["q"][i], result["vesica_chord_m"][i],
                result["vesica_weight"][i], *norms, np.sum(norms),
            ])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--duration", type=float, default=1.5)
    parser.add_argument("--sample-rate", type=float, default=100.0)
    parser.add_argument("--speed", type=float, default=20.0)
    parser.add_argument("--vertical-speed", type=float, default=8.0)
    parser.add_argument("--spin", type=float, nargs=3, default=(0.0, 0.0, 0.0),
                        metavar=("WX", "WY", "WZ"), help="spin in rad/s")
    parser.add_argument("--magnus", type=float, default=0.0,
                        help="phenomenological Magnus coefficient")
    parser.add_argument("--coupling", type=float, default=1.0,
                        help="dimensionless exploratory Q6 coupling")
    parser.add_argument("--output", default="q6_vesica_flight.csv")
    args = parser.parse_args()
    ball = Ball(spin=tuple(args.spin), magnus_coefficient=args.magnus)
    result = simulate(
        duration=args.duration, sample_rate=args.sample_rate,
        initial_velocity=(args.speed, 0.0, args.vertical_speed),
        ball=ball, q6_coupling=args.coupling,
    )
    write_csv(result, args.output)
    print(f"samples={len(result['time_s'])}")
    print(f"Q6 states={result['q6_amplitudes'].shape[1]}; "
          f"sector sizes={[len(s) for s in SECTORS]}")
    print(f"Q6 edges={int(np.count_nonzero(np.triu(result['q6_generator'], 1)))}")
    print(f"initial q={result['q'][0]:.6f}; canonical target=1")
    print(f"max norm drift={np.max(np.abs(np.sum(result['q6_amplitudes']**2, axis=1)-1)):.3e}")
    print(f"CSV: {args.output}")


if __name__ == "__main__":
    main()

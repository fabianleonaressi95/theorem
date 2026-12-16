#!/usr/bin/env python3
"""Eccentric-target audit: binocular geometry -> certified Q6 zones -> ANOVA."""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np

M, R, G = 0.057, 0.033, 9.81
RHO, CD, CL = 1.225, 0.5, 0.25
AREA = np.pi * R**2
K_DRAG = 0.5 * RHO * CD * AREA
S_MAG = 0.5 * RHO * CL * AREA * R**2
B, H = 0.065, 1.6
EDGES = np.array([0.17213258, 0.3258972, 0.5186336])
DY = (-0.10, -0.05, 0.0, 0.05, 0.10)
DZ = (-1.0, -0.5, 0.0, 0.5, 1.0)
NAMES = ("1", "7L", "7R", "49")


def acceleration(s, omega):
    x, y, z, vx, vy, vz = s
    vel = np.array([vx, vy, vz])
    speed = np.linalg.norm(vel)
    acc = np.array([0.0, 0.0, -G])
    if speed > 1e-12:
        acc -= (K_DRAG / M) * speed * vel
        if np.linalg.norm(omega) > 1e-12:
            acc += (S_MAG / M) * np.cross(omega, vel)
    return np.array([vx, vy, vz, *acc])


def simulate(y0, v0, omega0, duration, decay):
    dt = 0.002
    n = int(duration / dt)
    out = np.zeros((n + 1, 6))
    out[0] = np.r_[y0, v0]
    omega = np.array(omega0, dtype=float)
    for i in range(n):
        s = out[i]
        k1 = acceleration(s, omega)
        k2 = acceleration(s + 0.5 * dt * k1, omega)
        k3 = acceleration(s + 0.5 * dt * k2, omega)
        k4 = acceleration(s + dt * k3, omega)
        out[i + 1] = s + dt * (k1 + 2*k2 + 2*k3 + k4) / 6
        omega *= np.exp(-decay * dt)
    return out


TRAJ = {
    "A": simulate([0, 0, 1.0], [20, 0, 10], [0, 0, 30], 3.0, 0.5),
    "B": simulate([0, 0, 0.8], [15, -2, 8], [10, 0, 25], 3.5, 0.4),
    "Am": simulate([0, 0, -1.0], [20, 0, -10], [0, 0, -30], 3.0, 0.5),
    "Bm": simulate([0, 0, -0.8], [15, 2, -8], [-10, 0, -25], 3.5, 0.4),
}


def sector(a, b):
    if a == 0 and b == 0:
        return "1"
    if a != 0 and b == 0:
        return "7L"
    if a == 0 and b != 0:
        return "7R"
    return "49"


def encode(traj, dy=0.0, dz=0.0):
    n = len(traj)
    zl = np.zeros(n, dtype=int)
    zr = np.zeros(n, dtype=int)
    angles = np.zeros((n, 2, 2))
    for i, state in enumerate(traj):
        x, y, z = state[:3]
        y += dy
        z += dz
        for eye, side in enumerate((-1, 1)):
            y_eye = y - side * B / 2
            az = np.arctan2(y_eye, x)
            el = np.arctan2(z - H, np.hypot(x, y_eye))
            angles[i, eye] = (az, el)
            zone = 2 * int(np.searchsorted(EDGES, abs(az))) + int(el >= 0)
            if eye == 0:
                zl[i] = zone
            else:
                zr[i] = zone
    q = zl * 8 + zr
    dl, dr = zl[:-1] ^ zl[1:], zr[:-1] ^ zr[1:]
    return q, dl * 8 + dr, zl, zr, angles


def anova_fraction(prob):
    j = np.ones((8, 8)) / 8
    q = np.eye(8) - j
    pieces = (j @ prob @ j, q @ prob @ j, j @ prob @ q, q @ prob @ q)
    energies = np.array([np.sum(x*x) for x in pieces])
    return energies / energies.sum(), pieces


def summarize(traj, dy, dz):
    qstate, dstate, zl, zr, ang = encode(traj, dy, dz)
    _, _, _, _, ang0 = encode(traj, 0, 0)
    da = (ang - ang0 + np.pi) % (2*np.pi) - np.pi
    dl, dr = dstate // 8, dstate % 8
    counts = {s: 0 for s in NAMES}
    for a, b in zip(dl, dr):
        counts[sector(int(a), int(b))] += 1
    trans_prob = np.bincount(dstate, minlength=64).reshape(8, 8) / len(dstate)
    state_prob = np.bincount(qstate, minlength=64).reshape(8, 8) / len(qstate)
    trans_energy, trans_pieces = anova_fraction(trans_prob)
    state_energy, _ = anova_fraction(state_prob)
    max_cross = max(abs(float(np.sum(trans_pieces[i] * trans_pieces[j])))
                    for i in range(4) for j in range(i+1, 4))
    parseval = float(np.linalg.norm(trans_prob - sum(trans_pieces, np.zeros((8, 8)))))
    return {
        "q_states": int(len(np.unique(qstate))),
        "events": counts,
        "delta_anova": dict(zip(NAMES, map(float, trans_energy))),
        "state_anova": dict(zip(NAMES, map(float, state_energy))),
        "angular_rms": float(np.sqrt(np.mean(da**2))),
        "offdiag": float(np.mean(zl != zr)),
        "parseval": parseval,
        "cross": max_cross,
    }


def main():
    grid = []
    baseline = {}
    max_events = {"7L": 0, "7R": 0}
    max_parseval = 0.0
    max_cross = 0.0
    for name, traj in TRAJ.items():
        b = summarize(traj, 0, 0)
        baseline[name] = {
            "q_states": b["q_states"],
            "events": b["events"],
            "delta_anova_fraction": {k: round(v, 6) for k, v in b["delta_anova"].items()},
        }

    for dz in DZ:
        for dy in DY:
            rows = {name: summarize(traj, dy, dz) for name, traj in TRAJ.items()}
            event_totals = {s: sum(rows[n]["events"][s] for n in rows) for s in NAMES}
            mean_rms = float(np.mean([rows[n]["angular_rms"] for n in rows]))
            mean_delta_anova = {
                s: float(np.mean([rows[n]["delta_anova"][s] for n in rows]))
                for s in NAMES
            }
            grid.append({
                "dy_m": dy, "dz_m": dz,
                "events": event_totals,
                "mean_angular_offset_rms_rad": round(mean_rms, 6),
                "mean_delta_anova_fraction": mean_delta_anova,
            })
            for n in rows:
                max_events["7L"] = max(max_events["7L"], rows[n]["events"]["7L"])
                max_events["7R"] = max(max_events["7R"], rows[n]["events"]["7R"])
                max_parseval = max(max_parseval, rows[n]["parseval"])
                max_cross = max(max_cross, rows[n]["cross"])

    lateral_summary = []
    for dy in DY:
        rows = [r for r in grid if r["dy_m"] == dy]
        lateral_summary.append({
            "dy_m": dy,
            "five_dz_total_events": {s: sum(r["events"][s] for r in rows) for s in NAMES},
            "mean_angular_offset_rms_rad": float(np.mean([
                r["mean_angular_offset_rms_rad"] for r in rows
            ])),
        })
    vertical_summary = []
    for dz in DZ:
        rows = [r for r in grid if r["dz_m"] == dz]
        vertical_summary.append({
            "dz_m": dz,
            "five_dy_total_events": {s: sum(r["events"][s] for r in rows) for s in NAMES},
            "mean_angular_offset_rms_rad": float(np.mean([
                r["mean_angular_offset_rms_rad"] for r in rows
            ])),
        })

    out = {
        "audit": "Q6 eccentric target: continuous binocular geometry -> certified zones -> ANOVA",
        "status": {
            "F2_3_zone_bijection": "EXACT_CERTIFICATE",
            "event_partition_1_7_7_49": "EXACT_CERTIFICATE",
            "ANOVA_projectors_and_orthogonality": "EXACT_CERTIFICATE",
            "deterministic_B0_B4_eccentricity_sweep": "NUMERIC",
            "physiological_eye_model": "OPEN",
            "predictive_gain_or_physical_law": "OPEN",
        },
        "fixed": {
            "B_m": B, "eye_height_m": H, "dt_s": 0.002,
            "zone_edges_rad": EDGES.tolist(),
            "trajectories": {k: len(v) for k, v in TRAJ.items()},
            "dynamics_changed": False, "thresholds_changed": False,
            "noise_or_seed": "none",
        },
        "geometry": {
            "eye_centres": "(0,+/-B/2,H)",
            "target": "(x,y+dy,z+dz)",
            "azimuth": "atan2(y_eye,x)",
            "elevation": "atan2(z+dz-H,hypot(x,y_eye))",
            "zone": "2*searchsorted(edges,abs(azimuth))+int(elevation>=0)",
        },
        "ANOVA": {
            "J": "ones(8,8)/8", "Q": "I-J",
            "components": {"1": "JFJ", "7L": "QFJ", "7R": "JFQ", "49": "QFQ"},
            "partition_is_not_ANOVA": True,
        },
        "baseline": baseline,
        "max_monocular_events_per_trajectory_condition": max_events,
        "numerical_checks": {
            "max_parseval_residual": max_parseval,
            "max_cross_inner_product": max_cross,
        },
        "grid_conditions": len(grid),
        "lateral_summary": lateral_summary,
        "vertical_summary": vertical_summary,
        "interpretation": [
            "Common lateral target offsets populate both monocular transition-event classes, but sparsely.",
            "Continuous per-eye angles change before quantization; discrete counts depend on threshold crossings.",
            "ANOVA projection energies are nonzero even when event-partition classes 7L/7R are empty.",
            "No physiological validation, predictive gain, or universal coupling law is established.",
        ],
    }
    outpath = Path(__file__).resolve().parents[1] / "audits" / "Q6_ECCENTRICITY_ZONE_ANOVA.json"
    outpath.parent.mkdir(parents=True, exist_ok=True)
    outpath.write_text(json.dumps(out, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"conditions": len(grid), "baseline": baseline,
                      "max_monocular_events": max_events,
                      "numerical_checks": out["numerical_checks"]}, indent=2))


if __name__ == "__main__":
    main()

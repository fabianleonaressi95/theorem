"""Nine-loop Jitterbug circuit: one driven primary plus eight triangular loops.

The receiver conductors are explicitly idealized as N coincident turns along
the perimeter of each actual rigid Jitterbug triangle. All 9x9 self and mutual
inductances use the same regularized polygonal Neumann kernel. The primary is
voltage-driven and its current is solved together with the eight receiver
currents; it is not prescribed independently.
"""Nine-loop Jitterbug circuit with explicitly separated filament winding layers.

Each receiver turn follows the perimeter of an actual rigid Jitterbug triangle;
turns are stacked at a declared pitch along the panel normal. The primary uses
the same construction along its axis. All 9x9 self and mutual inductances use
one regularized polygonal Neumann kernel. Finite wire cross-section, leads and
crossover routing remain outside this model.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from audits.jitterbug_gray_kinematics import (
    cuboctahedron, tetrahedral_group, orbit_data, jitterbug_path, configs,
    cuboctahedron, tetrahedral_group, orbit_data, jitterbug_path_collapse_safe, configs,
    rigid_triangles,
)
from audits.jitterbug_actual_field_dn import circular_source_segments

MU0 = 4.0e-7 * np.pi


def subdivided_polygon(vertices, subdivisions_per_edge=8):
    """Sample a closed polygon with equal straight subsegments per edge."""
    p = np.asarray(vertices, dtype=float)
    if p.ndim != 2 or p.shape[1] != 3 or len(p) < 3:
        raise ValueError("vertices must have shape (n>=3,3)")
    if subdivisions_per_edge < 1:
        raise ValueError("subdivisions_per_edge must be positive")
    pieces = []
    for i in range(len(p)):
        a, b = p[i], p[(i + 1) % len(p)]
        for q in range(subdivisions_per_edge):
            pieces.append(a + (q / subdivisions_per_edge) * (b - a))
    points = np.asarray(pieces)
    return points, np.roll(points, -1, axis=0) - points


def triangle_winding(vertices, subdivisions_per_edge=8, outward=True):
    """Ideal N-turn winding following the perimeter of one actual triangle.

    The vertex order is made outward-facing relative to the triangle centroid.
    N turns are coincident in this first geometric model; finite winding-pack
    spacing, leads, insulation and crossover routing are not represented.
    """
    tri = np.asarray(vertices, dtype=float).copy()
    if tri.shape != (3, 3):
        raise ValueError("triangle vertices must have shape (3,3)")
    area_vector = 0.5 * np.cross(tri[1] - tri[0], tri[2] - tri[0])
    if outward and np.dot(area_vector, tri.mean(axis=0)) < 0:
        tri[[1, 2]] = tri[[2, 1]]
    return subdivided_polygon(tri, subdivisions_per_edge)


def regularized_neumann(loop_i, loop_j, turns_i, turns_j, core_radius_m):
    """Symmetric midpoint-quadrature Neumann integral with common core radius."""
    if core_radius_m <= 0 or turns_i < 1 or turns_j < 1:
        raise ValueError("positive core radius and turn counts are required")
def stacked_loop_pack(loop, turns, pitch_m, normal):
    """Expand one loop into separated parallel filament layers.

    The pitch is centre-to-centre spacing along the supplied normal. The
    arrays retain turns on a leading dimension; the Neumann sum then includes
    every turn-turn interaction without a coincident-turn multiplier.
    """
    points, segments = loop
    nturns = int(turns)
    pitch = float(pitch_m)
    axis = np.asarray(normal, dtype=float)
    if nturns < 1 or pitch < 0 or not np.isfinite(pitch):
        raise ValueError("turns must be positive and pitch must be finite/nonnegative")
    if axis.shape != (3,) or not np.all(np.isfinite(axis)):
        raise ValueError("normal must be a finite 3-vector")
    norm = float(np.linalg.norm(axis))
    if norm <= 0:
        raise ValueError("normal must be nonzero")
    axis = axis / norm
    offsets = (np.arange(nturns) - 0.5 * (nturns - 1)) * pitch
    packed_points = [np.asarray(points, dtype=float) + offset * axis
                     for offset in offsets]
    packed_segments = [np.asarray(segments, dtype=float) for _ in offsets]
    return np.stack(packed_points, axis=0), np.stack(packed_segments, axis=0)


def _regularized_pair(loop_i, loop_j, core_radius_m):
    ri, dli = loop_i
    rj, dlj = loop_j
    mi = ri + 0.5 * dli
    mj = rj + 0.5 * dlj
    delta = mi[:, None, :] - mj[None, :, :]
    distance = np.sqrt(np.sum(delta * delta, axis=2) + core_radius_m**2)
    dot = dli @ dlj.T
    return float(MU0 * turns_i * turns_j / (4 * np.pi)
                 * np.sum(dot / distance))
    return float(MU0 / (4 * np.pi) * np.sum(dot / distance))


def regularized_neumann(loop_i, loop_j, turns_i, turns_j, core_radius_m):
    """Sum midpoint Neumann integrals over explicit filament turns."""
    if core_radius_m <= 0 or turns_i < 1 or turns_j < 1:
        raise ValueError("positive core radius and turn counts are required")
    pi, di = loop_i
    pj, dj = loop_j
    if pi.ndim == 2:
        return float(turns_i * turns_j * _regularized_pair(loop_i, loop_j, core_radius_m))
    if pi.ndim != 3 or pj.ndim not in (2, 3):
        raise ValueError("loop packs must have shape (turns, segments, 3)")
    if pj.ndim == 2:
        pj, dj = pj[None, ...], dj[None, ...]
    total = 0.0
    for a in range(pi.shape[0]):
        for b in range(pj.shape[0]):
            total += _regularized_pair((pi[a], di[a]), (pj[b], dj[b]), core_radius_m)
    return total


def _stack_self_integral(pack, core_radius_m):
    """Sum a uniformly translated stack self-term once per distinct offset."""
    points, segments = pack
    nturns = points.shape[0]
    if nturns == 1:
        return _regularized_pair((points[0], segments[0]), (points[0], segments[0]), core_radius_m)
    shift = points[1, 0] - points[0, 0]
    base = (points[0], segments[0])
    total = 0.0
    for offset in range(-(nturns - 1), nturns):
        translated = (points[0] + offset * shift, segments[0])
        total += (nturns - abs(offset)) * _regularized_pair(base, translated, core_radius_m)
    return total


def build_inductance_matrix(loops, turns, core_radius_m):
    """Build the full symmetric matrix, including all diagonal self terms."""
    n = len(loops)
    if len(turns) != n:
        raise ValueError("one turn count is required per loop")
    L = np.zeros((n, n), dtype=float)
    for i in range(n):
        for j in range(i + 1):
            value = regularized_neumann(
                loops[i], loops[j], int(turns[i]), int(turns[j]),
                core_radius_m)
            L[i, j] = L[j, i] = value
    return L


            if i == j and np.asarray(loops[i][0]).ndim == 3:
                value = _stack_self_integral(loops[i], core_radius_m)
            else:
                value = regularized_neumann(loops[i], loops[j], int(turns[i]), int(turns[j]), core_radius_m)
            L[i, j] = L[j, i] = value
    return L

def solve_voltage_driven_coupled_rl(Lseq, voltage_mid, times, resistance,
                                    initial_current=None):
    """Implicit midpoint solve of d(L i)/dt + R i = v(t)."""
    Lseq = np.asarray(Lseq, dtype=float)
    v = np.asarray(voltage_mid, dtype=float)
    t = np.asarray(times, dtype=float)
    R = np.asarray(resistance, dtype=float)
    nframe, nloop, _ = Lseq.shape
    if v.shape != (nframe - 1, nloop) or R.shape != (nloop, nloop):
        raise ValueError("incompatible L, voltage or resistance dimensions")
    if np.any(np.diff(t) <= 0) or not np.all(np.isfinite(Lseq)):
        raise ValueError("times must increase and L must be finite")
    currents = np.zeros((nframe, nloop))
    if initial_current is not None:
        initial = np.asarray(initial_current, dtype=float)
        if initial.shape != (nloop,):
            raise ValueError("initial_current has wrong shape")
        currents[0] = initial
    for k, dt in enumerate(np.diff(t)):
        L0, L1 = Lseq[k], Lseq[k + 1]
        Lmid = 0.5 * (L0 + L1)
        dL = (L1 - L0) / dt
        lhs = Lmid / dt + 0.5 * dL + 0.5 * R
        rhs = (Lmid / dt - 0.5 * dL - 0.5 * R) @ currents[k] + v[k]
        currents[k + 1] = np.linalg.solve(lhs, rhs)
    return currents


def receiver_triangles_at_frames(edge_length_m=0.1, ds=0.12):
    V0 = cuboctahedron()
    T = tetrahedral_group()
    A, Qs = orbit_data(V0, T)
    path = jitterbug_path(V0, A, Qs, ds=ds)
    path = jitterbug_path_collapse_safe(V0, A, Qs, ds=ds)
    Wcfg = configs(path, A) * float(edge_length_m)
    tris = rigid_triangles(V0)
    labels = list(tris.keys())
    times = np.concatenate(([0.0], np.cumsum(
        np.linalg.norm(np.diff(path, axis=0), axis=1)
        * float(edge_length_m))))
    return Wcfg, tris, labels, times


def build_nine_loop_run(
    edge_length_m=0.1, speed_m_s=0.02, ds=0.12,
    source_radius_m=0.20, source_height_m=0.25, source_segments=192,
    source_turns=200, receiver_turns=40,
    subdivisions_per_triangle_edge=8, core_radius_m=2e-4,
    source_resistance_ohm=2.0, receiver_resistance_ohm=8.0,
    source_voltage_peak_V=12.0, source_frequency_hz=5.0,
    source_turn_pitch_m=1.0e-4, receiver_turn_pitch_m=1.0e-4,
    include_inductance_matrices=False,
):
    """Solve the driven primary and eight moving triangular receiver loops."""
    scalars = [edge_length_m, speed_m_s, source_radius_m, source_height_m,
               core_radius_m, source_resistance_ohm, receiver_resistance_ohm,
               source_voltage_peak_V, source_frequency_hz]
               source_voltage_peak_V, source_frequency_hz,
               source_turn_pitch_m, receiver_turn_pitch_m]
    if not np.all(np.isfinite(scalars)):
        raise ValueError("all scalar parameters must be finite")
    if min(edge_length_m, speed_m_s, source_radius_m, source_height_m,
           core_radius_m, source_resistance_ohm, receiver_resistance_ohm) <= 0:
        raise ValueError("lengths, speed, core and resistances must be positive")
    if source_segments < 32 or source_turns < 1 or receiver_turns < 1:
        raise ValueError("invalid segment or turn count")
    if source_frequency_hz <= 0 or subdivisions_per_triangle_edge < 1:
        raise ValueError("frequency and subdivisions must be positive")
    if (source_frequency_hz <= 0 or subdivisions_per_triangle_edge < 1
            or source_turn_pitch_m < 0 or receiver_turn_pitch_m < 0):
        raise ValueError("frequency/subdivisions must be positive and turn pitches nonnegative")

    Wcfg, tris, labels, arclength = receiver_triangles_at_frames(
        edge_length_m, ds)
    times = arclength / speed_m_s
    source_center = np.array([0.0, 0.0, source_height_m])
    source_points, source_dl = circular_source_segments(
        source_radius_m, source_center, np.array([0.0, 0.0, 1.0]),
        int(source_segments))
    source_loop = (source_points, source_dl)
    source_loop = stacked_loop_pack(
        (source_points, source_dl), source_turns, source_turn_pitch_m,
        np.array([0.0, 0.0, 1.0]))

    nframe, nreceiver = len(times), len(labels)
    Lseq = np.empty((nframe, nreceiver + 1, nreceiver + 1))
    min_eigenvalue = np.inf
    reciprocity_residual = 0.0
    for k, frame in enumerate(Wcfg):
        loops = [source_loop]
        for label in labels:
            loops.append(triangle_winding(
                frame[tris[label]], subdivisions_per_triangle_edge))
        L = build_inductance_matrix(
            loops, [int(source_turns)] + [int(receiver_turns)] * nreceiver,
            core_radius_m)
            triangle = frame[tris[label]]
            base_loop = triangle_winding(
                triangle, subdivisions_per_triangle_edge)
            normal = np.cross(triangle[1] - triangle[0],
                              triangle[2] - triangle[0])
            loops.append(stacked_loop_pack(
                base_loop, receiver_turns, receiver_turn_pitch_m, normal))
        # Each packed loop already contains all individual turn filaments.
        L = build_inductance_matrix(loops, [1] * (nreceiver + 1),
                                    core_radius_m)
        Lseq[k] = L
        reciprocity_residual = max(
            reciprocity_residual, float(np.max(np.abs(L - L.T))))
        min_eigenvalue = min(min_eigenvalue,
                             float(np.linalg.eigvalsh(L).min()))

    midtimes = 0.5 * (times[:-1] + times[1:])
    voltage = np.zeros((len(midtimes), nreceiver + 1))
    voltage[:, 0] = source_voltage_peak_V * np.sin(
        2 * np.pi * source_frequency_hz * midtimes)
    Rdiag = [source_resistance_ohm] + [receiver_resistance_ohm] * nreceiver
    R = np.diag(Rdiag)
    currents = solve_voltage_driven_coupled_rl(Lseq, voltage, times, R)

    # Discrete full-circuit energy identity for the implicit midpoint scheme.
    source_work = joule_heat = magnetic_change = mechanical_work = 0.0
    balance_residual = 0.0
    for k, dt in enumerate(np.diff(times)):
        i0, i1 = currents[k], currents[k + 1]
        im = 0.5 * (i0 + i1)
        dL = Lseq[k + 1] - Lseq[k]
        delta_i = i1 - i0
        W0 = 0.5 * float(i0 @ Lseq[k] @ i0)
        W1 = 0.5 * float(i1 @ Lseq[k + 1] @ i1)
        dW = W1 - W0
        qj = float(im @ R @ im) * dt
        win = float(im @ voltage[k]) * dt
        wmech = float(0.5 * im @ dL @ im
                      - 0.125 * delta_i @ dL @ delta_i)
        residual = win - dW - qj - wmech
        source_work += win
        joule_heat += qj
        magnetic_change += dW
        mechanical_work += wmech
        balance_residual += residual

    rel_resid = abs(balance_residual) / max(
        abs(source_work), abs(joule_heat) + abs(magnetic_change)
        + abs(mechanical_work), 1e-30)
    mutual_source = Lseq[:, 0, 1:]
    return {
    result = {
        "model": "one voltage-driven circular primary plus eight moving triangular-perimeter receiver windings",
        "status": "conditional regularized-Neumann circuit model; no measured apparatus validation",
        "winding_definition": {
            "receiver_path": "perimeter of each actual rigid Jitterbug triangle",
            "turn_model": "coincident ideal turns; finite winding-pack spacing and leads omitted",
            "triangle_edge_subdivisions": int(subdivisions_per_triangle_edge),
            "source_path": "fixed circular polygonal filament",
            "turn_model": "separate parallel polygonal filament layers; finite conductor cross-section, leads and crossovers omitted",
            "source_turn_pitch_m": float(source_turn_pitch_m),
            "receiver_turn_pitch_m": float(receiver_turn_pitch_m),
            "source_pack_axial_span_m": float((source_turns - 1) * source_turn_pitch_m),
            "receiver_pack_normal_span_m": float((receiver_turns - 1) * receiver_turn_pitch_m),
            "triangle_edge_subdivisions": int(subdivisions_per_triangle_edge),
            "source_path": "fixed circular polygonal filament stack along source axis",
            "source_turns": int(source_turns),
            "receiver_turns_per_panel": int(receiver_turns),
        },
        "geometry": {
            "edge_length_m": float(edge_length_m),
            "source_radius_m": float(source_radius_m),
            "source_height_m": float(source_height_m),
            "core_radius_m": float(core_radius_m),
            "frames": int(nframe),
            "receiver_loops": int(nreceiver),
            "duration_s": float(times[-1]),
        },
        "drive": {
            "type": "voltage-driven sinusoidal primary",
            "peak_voltage_V": float(source_voltage_peak_V),
            "frequency_hz": float(source_frequency_hz),
            "source_resistance_ohm": float(source_resistance_ohm),
            "receiver_resistance_ohm": float(receiver_resistance_ohm),
        },
        "matrix": {
            "dimension": 9,
            "max_reciprocity_residual_H": reciprocity_residual,
            "minimum_eigenvalue_H": min_eigenvalue,
            "source_to_receiver_mutual_H_min": mutual_source.min(axis=0).tolist(),
            "source_to_receiver_mutual_H_max": mutual_source.max(axis=0).tolist(),
        },
        "energy": {
            "source_electrical_work_J": float(source_work),
            "receiver_and_source_joule_heat_J": float(joule_heat),
            "magnetic_energy_change_J": float(magnetic_change),
            "mechanical_work_to_geometry_J": float(mechanical_work),
            "balance_residual_J": float(balance_residual),
            "relative_balance_residual": float(rel_resid),
            "interpretation": "discrete identity for the declared nine-loop circuit; mechanical work is an imposed-kinematics port, not a solved actuator",
        },
        "currents": {
            "max_abs_primary_current_A": float(np.max(np.abs(currents[:, 0]))),
            "max_abs_receiver_current_A": float(np.max(np.abs(currents[:, 1:]))),
        },
        "classification": {
            "triangle geometry": "EXACT at each supplied Jitterbug configuration",
            "loop mutual inductance": "NUMERICAL regularized polygonal Neumann quadrature",
            "matrix reciprocity": "EXACT by symmetric assembly",
            "matrix passivity": "NUMERICALLY CHECKED by minimum eigenvalue; not presumed",
            "circuit evolution": "NUMERICAL implicit-midpoint solution",
            "energy balance": "EXACT discrete midpoint identity up to floating-point roundoff",
            "winding realism": "OPEN: coincident turns, leads and finite pack not modeled",
            "actuator dynamics": "OPEN: prescribed Gray path and constant speed",
        },
    }
            "winding geometry": "CONDITIONAL: separated filament layers with declared pitch",
            "finite conductor and routing": "OPEN: cross-section, insulation, leads and crossovers not modeled",
            "actuator dynamics": "OPEN: prescribed Gray path and constant speed",
        },
    }
    if include_inductance_matrices:
        result["inductance_matrices_H"] = Lseq.tolist()
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=None)
    parser.add_argument("--ds", type=float, default=0.12)
    parser.add_argument("--source-segments", type=int, default=192)
    parser.add_argument("--core-radius-m", type=float, default=2e-4)
    args = parser.parse_args()
    report = build_nine_loop_run(
        ds=args.ds, source_segments=args.source_segments,
        core_radius_m=args.core_radius_m)
    rendered = json.dumps(report, indent=2)
    if args.output:
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)


if __name__ == "__main__":
    main()

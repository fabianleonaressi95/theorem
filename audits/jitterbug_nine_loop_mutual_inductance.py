"""Nine-loop Jitterbug circuit with explicitly separated filament winding layers.

The model couples one voltage-driven circular primary to eight moving
triangular receiver packs. Each pack is built from parallel filament layers
at a declared pitch. The Neumann kernel is regularized and evaluated by
midpoint quadrature. Leads, insulation, conductor cross-section and actuator
dynamics remain outside this model.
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
    cuboctahedron, tetrahedral_group, orbit_data,
    jitterbug_path_collapse_safe, configs, rigid_triangles,
)
from audits.jitterbug_actual_field_dn import circular_source_segments
from audits.jitterbug_near_diagonal_quadrature import (
    regularized_segment_pair_integral, segment_segment_distance,
    ridge_regularized_segment_pair_integral,
    analytic_reduced_segment_pair_integral,
)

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
    """Return one oriented filament following an actual rigid triangle."""
    tri = np.asarray(vertices, dtype=float).copy()
    if tri.shape != (3, 3):
        raise ValueError("triangle vertices must have shape (3,3)")
    area_vector = 0.5 * np.cross(tri[1] - tri[0], tri[2] - tri[0])
    if outward and np.dot(area_vector, tri.mean(axis=0)) < 0:
        tri[[1, 2]] = tri[[2, 1]]
    return subdivided_polygon(tri, subdivisions_per_edge)


def stacked_loop_pack(loop, turns, pitch_m, normal):
    """Translate a loop into equally spaced filament layers along normal."""
    points, segments = loop
    nturns = int(turns)
    pitch = float(pitch_m)
    axis = np.asarray(normal, dtype=float)
    if nturns < 1 or pitch < 0 or not np.isfinite(pitch):
        raise ValueError("turns must be positive and pitch finite/nonnegative")
    if axis.shape != (3,) or not np.all(np.isfinite(axis)):
        raise ValueError("normal must be a finite 3-vector")
    norm = float(np.linalg.norm(axis))
    if norm <= 0:
        raise ValueError("normal must be nonzero")
    axis = axis / norm
    offsets = (np.arange(nturns) - 0.5 * (nturns - 1)) * pitch
    packed_points = np.stack(
        [np.asarray(points, dtype=float) + offset * axis for offset in offsets]
    )
    packed_segments = np.broadcast_to(
        np.asarray(segments, dtype=float), packed_points.shape
    ).copy()
    return packed_points, packed_segments


def _regularized_pair(loop_i, loop_j, core_radius_m, *,
                      accurate_self_quadrature=False,
                      accurate_near_mutual_quadrature=False):
    ri, dli = loop_i
    rj, dlj = loop_j
    mi = ri + 0.5 * dli
    mj = rj + 0.5 * dlj
    delta = mi[:, None, :] - mj[None, :, :]
    distance = np.sqrt(np.sum(delta * delta, axis=2) + core_radius_m**2)
    dot = dli @ dlj.T
    total = float(np.sum(dot / distance))
    identical_loop = (ri.shape == rj.shape and dli.shape == dlj.shape
                      and np.array_equal(ri, rj) and np.array_equal(dli, dlj))
    if identical_loop and accurate_self_quadrature:
        nseg = len(dli)
        pairs = {(i, i) for i in range(nseg)}
        adjacent = {tuple(sorted((i, (i + 1) % nseg)))
                    for i in range(nseg)}
        # Store each unordered adjacent pair once. The previous directed
        # wrap-around insertion also stored (n-1, 0) beside (0, n-1),
        # causing the closing edge pair to receive the factor-of-two
        # reciprocity correction twice.
        pairs.update(adjacent)
        for i in range(nseg):
            for j in range(i + 1, nseg):
                if (i, j) in adjacent:
                    continue
                threshold = max(
                    1.5 * max(np.linalg.norm(dli[i]), np.linalg.norm(dli[j])),
                    2.0 * core_radius_m)
                if segment_segment_distance(
                        ri[i], ri[i] + dli[i], ri[j], ri[j] + dlj[j]) <= threshold:
                    pairs.add((i, j))
        for i, j in sorted(pairs):
            old = dot[i, j] / distance[i, j]
            if i == j:
                # The coincident segment has a closed-form integral.
                new = regularized_segment_pair_integral(
                    ri[i], ri[i] + dli[i], rj[j], rj[j] + dlj[j],
                    core_radius_m, rtol=1e-8, atol=1e-14,
                    order=12, initial_panels=1, max_panels=16)
            else:
                # Adjacent self segments meet at a polygon vertex: their
                # near field is an endpoint layer. Integrating one parameter
                # analytically removes the 2-D endpoint peak and avoids the
                # non-convergence of tensor-product composite Gauss.
                new = analytic_reduced_segment_pair_integral(
                    ri[i], ri[i] + dli[i], rj[j], rj[j] + dlj[j],
                    core_radius_m, rtol=1e-7, atol=1e-14)
            total += new - old
            if i != j:
                total += new - old
    elif accurate_near_mutual_quadrature and not identical_loop:
        lengths_i = np.linalg.norm(dli, axis=1)
        lengths_j = np.linalg.norm(dlj, axis=1)
        threshold = max(1.5 * max(float(lengths_i.max()),
                                  float(lengths_j.max())),
                        2.0 * core_radius_m)
        # A midpoint-distance bound cheaply rejects pairs that cannot be near:
        # any point on either segment lies within half its length of midpoint.
        cutoff = threshold + 0.5 * (lengths_i[:, None] + lengths_j[None, :])
        candidate = np.sum(delta * delta, axis=2) <= cutoff * cutoff
        for i, j in zip(*np.nonzero(candidate)):
            distance_ij = segment_segment_distance(
                ri[i], ri[i] + dli[i], rj[j], rj[j] + dlj[j])
            if distance_ij > threshold:
                continue
            old = dot[i, j] / distance[i, j]
            if distance_ij <= 4.0 * core_radius_m:
                segment_i = dli[i]
                segment_j = dlj[j]
                sine = float(np.linalg.norm(np.cross(segment_i, segment_j)) /
                             (np.linalg.norm(segment_i) * np.linalg.norm(segment_j)))
                if sine <= 0.05:
                    # Near-parallel pairs have a ridge-shaped near field.
                    # Integrate the longitudinal coordinate analytically and
                    # resolve only the common transverse/ridge coordinate.
                    try:
                        new = ridge_regularized_segment_pair_integral(
                            ri[i], ri[i] + segment_i, rj[j], rj[j] + segment_j,
                            core_radius_m, rtol=1e-8, atol=1e-14)
                    except RuntimeError as exc:
                        raise RuntimeError(
                            "ridge-coordinate mutual near-pair failed for "
                            f"segment pair ({i}, {j}) at distance "
                            f"{distance_ij:.6g} m: {exc}"
                        ) from exc
                else:
                    # Integrate one segment parameter analytically. This covers
                    # interior, endpoint and residual near-parallel minima
                    # without a midpoint fallback for eligible close pairs.
                    try:
                        new = analytic_reduced_segment_pair_integral(
                            ri[i], ri[i] + dli[i], rj[j], rj[j] + dlj[j],
                            core_radius_m, rtol=1e-7, atol=1e-14)
                    except RuntimeError as exc:
                        raise RuntimeError(
                            "analytic-reduced mutual near-pair failed for segment "
                            f"pair ({i}, {j}) at centreline distance "
                            f"{distance_ij:.6g} m: {exc}"
                        ) from exc
            else:
                try:
                    new = regularized_segment_pair_integral(
                        ri[i], ri[i] + dli[i], rj[j], rj[j] + dlj[j],
                        core_radius_m, rtol=1e-5, atol=1e-14,
                        order=12, initial_panels=1, max_panels=32)
                except RuntimeError as exc:
                    raise RuntimeError(
                        "adaptive mutual near-pair failed for segment pair "
                        f"({i}, {j}) at centreline distance {distance_ij:.6g} m: {exc}"
                    ) from exc
            total += new - old
    return float(MU0 / (4 * np.pi) * total)

def regularized_neumann(loop_i, loop_j, turns_i, turns_j, core_radius_m, *,
                        accurate_near_mutual_quadrature=False):
    """Sum regularized midpoint Neumann integrals over all filament pairs."""
    if (not np.isfinite(core_radius_m) or core_radius_m <= 0
            or int(turns_i) < 1 or int(turns_j) < 1):
        raise ValueError("positive core radius and turn counts are required")
    pi, di = (np.asarray(loop_i[0]), np.asarray(loop_i[1]))
    pj, dj = (np.asarray(loop_j[0]), np.asarray(loop_j[1]))
    if pi.ndim == 2 and pj.ndim == 2:
        return float(int(turns_i) * int(turns_j)
                     * _regularized_pair((pi, di), (pj, dj), core_radius_m,
                                           accurate_near_mutual_quadrature=accurate_near_mutual_quadrature))
    if pi.ndim == 2:
        pi, di = pi[None, ...], di[None, ...]
    if pj.ndim == 2:
        pj, dj = pj[None, ...], dj[None, ...]
    if pi.ndim != 3 or pj.ndim != 3 or di.shape != pi.shape or dj.shape != pj.shape:
        raise ValueError("loop packs must have shape (turns, segments, 3)")
    total = 0.0
    for a in range(pi.shape[0]):
        for b in range(pj.shape[0]):
            total += _regularized_pair(
                (pi[a], di[a]), (pj[b], dj[b]), core_radius_m,
                accurate_near_mutual_quadrature=accurate_near_mutual_quadrature,
            )
    return float(total)


def _stack_self_integral(pack, core_radius_m, *, accurate_self_quadrature=False):
    """Sum a uniformly translated stack self-term once per distinct offset."""
    points, segments = pack
    nturns = points.shape[0]
    if nturns == 1:
        return _regularized_pair((points[0], segments[0]), (points[0], segments[0]), core_radius_m, accurate_self_quadrature=accurate_self_quadrature)
    shift = points[1, 0] - points[0, 0]
    base = (points[0], segments[0])
    total = 0.0
    for offset in range(-(nturns - 1), nturns):
        translated = (points[0] + offset * shift, segments[0])
        total += (nturns - abs(offset)) * _regularized_pair(
            base, translated, core_radius_m,
            accurate_self_quadrature=(accurate_self_quadrature and offset == 0))
    return total


def build_inductance_matrix(loops, turns, core_radius_m, *,
                            accurate_self_quadrature=False,
                            accurate_near_mutual_quadrature=False):
    """Build the full symmetric matrix, including all diagonal self terms."""
    n = len(loops)
    if len(turns) != n:
        raise ValueError("one turn count is required per loop")
    L = np.zeros((n, n), dtype=float)
    for i in range(n):
        for j in range(i + 1):
            if i == j and np.asarray(loops[i][0]).ndim == 3:
                value = _stack_self_integral(loops[i], core_radius_m, accurate_self_quadrature=accurate_self_quadrature)
            else:
                value = regularized_neumann(
                    loops[i], loops[j], int(turns[i]), int(turns[j]),
                    core_radius_m,
                    accurate_near_mutual_quadrature=accurate_near_mutual_quadrature,
                )
            L[i, j] = L[j, i] = value
    return L

def solve_voltage_driven_coupled_rl(Lseq, voltage_mid, times, resistance,
                                    initial_current=None):
    """Implicit-midpoint solve of d(L i)/dt + R i = v(t)."""
    Lseq = np.asarray(Lseq, dtype=float)
    v = np.asarray(voltage_mid, dtype=float)
    t = np.asarray(times, dtype=float)
    R = np.asarray(resistance, dtype=float)
    if Lseq.ndim != 3 or Lseq.shape[1] != Lseq.shape[2]:
        raise ValueError("Lseq must have shape (nframe,nloop,nloop)")
    nframe, nloop, _ = Lseq.shape
    if v.shape != (nframe - 1, nloop) or R.shape != (nloop, nloop):
        raise ValueError("incompatible L, voltage or resistance dimensions")
    if (t.shape != (nframe,) or np.any(np.diff(t) <= 0)
            or not np.all(np.isfinite(Lseq))):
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
    """Generate the collapse-safe Jitterbug path and its eight rigid panels."""
    V0 = cuboctahedron()
    T = tetrahedral_group()
    A, Qs = orbit_data(V0, T)
    path = jitterbug_path_collapse_safe(V0, A, Qs, ds=ds)
    Wcfg = configs(path, A) * float(edge_length_m)
    tris = rigid_triangles(V0)
    labels = list(tris.keys())
    times = np.concatenate((
        [0.0],
        np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1)
                  * float(edge_length_m)),
    ))
    return Wcfg, tris, labels, times


def build_nine_loop_run(
    edge_length_m=0.1, speed_m_s=0.02, ds=0.12,
    source_radius_m=0.20, source_height_m=0.25, source_segments=192,
    source_turns=200, receiver_turns=40,
    subdivisions_per_triangle_edge=8, core_radius_m=2e-4,
    source_resistance_ohm=2.0, receiver_resistance_ohm=8.0,
    source_voltage_peak_V=12.0, source_frequency_hz=5.0,
    source_turn_pitch_m=1e-4, receiver_turn_pitch_m=1e-4,
    include_inductance_matrices=False, accurate_self_quadrature=False,
    accurate_near_mutual_quadrature=False,
):
    """Solve one driven primary coupled to eight moving receiver winding packs."""
    scalars = [
        edge_length_m, speed_m_s, ds, source_radius_m, source_height_m,
        core_radius_m, source_resistance_ohm, receiver_resistance_ohm,
        source_voltage_peak_V, source_frequency_hz, source_turn_pitch_m,
        receiver_turn_pitch_m,
    ]
    if not np.all(np.isfinite(scalars)):
        raise ValueError("all scalar parameters must be finite")
    if min(edge_length_m, speed_m_s, source_radius_m, source_height_m,
           core_radius_m, source_resistance_ohm, receiver_resistance_ohm) <= 0:
        raise ValueError("lengths, speed, core and resistances must be positive")
    if (source_segments < 32 or source_turns < 1 or receiver_turns < 1
            or subdivisions_per_triangle_edge < 1 or source_frequency_hz <= 0
            or source_turn_pitch_m < 0 or receiver_turn_pitch_m < 0):
        raise ValueError("invalid segment, turn, frequency, subdivision or pitch")

    Wcfg, tris, labels, arclength = receiver_triangles_at_frames(
        edge_length_m, ds
    )
    times = arclength / speed_m_s
    source_center = np.array([0.0, 0.0, source_height_m])
    source_points, source_dl = circular_source_segments(
        source_radius_m, source_center, np.array([0.0, 0.0, 1.0]),
        int(source_segments)
    )
    source_loop = stacked_loop_pack(
        (source_points, source_dl), source_turns, source_turn_pitch_m,
        np.array([0.0, 0.0, 1.0])
    )

    nframe, nreceiver = len(times), len(labels)
    Lseq = np.empty((nframe, nreceiver + 1, nreceiver + 1))
    min_eigenvalue = np.inf
    reciprocity_residual = 0.0
    for k, frame in enumerate(Wcfg):
        loops = [source_loop]
        for label in labels:
            triangle = frame[tris[label]]
            base_loop = triangle_winding(
                triangle, subdivisions_per_triangle_edge
            )
            normal = np.cross(triangle[1] - triangle[0],
                              triangle[2] - triangle[0])
            loops.append(stacked_loop_pack(
                base_loop, receiver_turns, receiver_turn_pitch_m, normal
            ))
        L = build_inductance_matrix(
            loops, [1] * (nreceiver + 1), core_radius_m,
            accurate_self_quadrature=accurate_self_quadrature,
            accurate_near_mutual_quadrature=accurate_near_mutual_quadrature,
        )
        Lseq[k] = L
        reciprocity_residual = max(
            reciprocity_residual, float(np.max(np.abs(L - L.T))
        ))
        min_eigenvalue = min(min_eigenvalue,
                             float(np.linalg.eigvalsh(L).min()))

    midtimes = 0.5 * (times[:-1] + times[1:])
    voltage = np.zeros((len(midtimes), nreceiver + 1))
    voltage[:, 0] = source_voltage_peak_V * np.sin(
        2 * np.pi * source_frequency_hz * midtimes
    )
    resistance = np.diag(
        [source_resistance_ohm] + [receiver_resistance_ohm] * nreceiver
    )
    currents = solve_voltage_driven_coupled_rl(
        Lseq, voltage, times, resistance
    )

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
        qj = float(im @ resistance @ im) * dt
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
        + abs(mechanical_work), 1e-30
    )
    mutual_source = Lseq[:, 0, 1:]
    result = {
        "model": "one voltage-driven circular primary plus eight moving triangular-perimeter receiver winding packs",
        "status": "conditional regularized-Neumann circuit model; no measured apparatus validation",
        "winding_definition": {
            "receiver_path": "perimeter of each actual rigid Jitterbug triangle",
            "turn_model": "separate parallel polygonal filament layers at declared pitch",
            "triangle_edge_subdivisions": int(subdivisions_per_triangle_edge),
            "source_path": "fixed circular polygonal filament stack along source axis",
            "source_turns": int(source_turns),
            "receiver_turns_per_panel": int(receiver_turns),
            "source_turn_pitch_m": float(source_turn_pitch_m),
            "receiver_turn_pitch_m": float(receiver_turn_pitch_m),
            "source_pack_axial_span_m": float((source_turns - 1) * source_turn_pitch_m),
            "receiver_pack_normal_span_m": float((receiver_turns - 1) * receiver_turn_pitch_m),
            "finite_conductor_cross_section": "not modeled",
            "leads_and_crossovers": "not modeled",
        },
        "geometry": {
            "edge_length_m": float(edge_length_m),
            "source_radius_m": float(source_radius_m),
            "source_height_m": float(source_height_m),
            "core_radius_m": float(core_radius_m),
            "frames": int(nframe),
            "receiver_loops": int(nreceiver),
            "duration_s": float(times[-1]),
            "kinematics": "collapse-safe pseudo-arclength continuation",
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
            "loop mutual inductance": ("NUMERICAL regularized polygonal Neumann quadrature; adaptive self and/or geometrically near mutual pairs enabled" if (accurate_self_quadrature or accurate_near_mutual_quadrature) else "NUMERICAL regularized polygonal Neumann midpoint quadrature"),
            "matrix reciprocity": "EXACT by symmetric assembly",
            "matrix passivity": "NUMERICALLY CHECKED by minimum eigenvalue; not presumed",
            "circuit evolution": "NUMERICAL implicit-midpoint solution",
            "energy balance": "EXACT discrete midpoint identity up to floating-point roundoff",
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
        core_radius_m=args.core_radius_m
    )
    rendered = json.dumps(report, indent=2)
    if args.output:
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)


if __name__ == "__main__":
    main()

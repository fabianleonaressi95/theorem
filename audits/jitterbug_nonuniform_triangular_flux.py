"""Nonuniform finite-source magnetic flux through actual Jitterbug triangles.

The source is an ideal fixed circular filament, discretized into straight
segments. Receiver flux is integrated on the actual triangular panel surfaces
using barycentric quadrature. This is a conditional numerical model, not a
calibrated stator or measured generator.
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
    rigid_triangles,
)
from audits.jitterbug_actual_field_dn import (
    circular_source_segments, biot_savart_polygon,
)


def triangle_quadrature(vertices, order=7):
    """Return physical quadrature points and area weights on one triangle.

    order=3 is the degree-2 symmetric rule; order=7 is the degree-5 Dunavant
    rule. Weights sum to the triangle's physical area.
    """
    p = np.asarray(vertices, dtype=float)
    if p.shape != (3, 3) or not np.all(np.isfinite(p)):
        raise ValueError("vertices must be a finite (3,3) array")
    avec = 0.5*np.cross(p[1]-p[0], p[2]-p[0])
    area = float(np.linalg.norm(avec))
    if area <= 1e-15:
        raise ValueError("degenerate triangle")
    if order == 3:
        bary = np.array([[2/3, 1/6, 1/6],
                         [1/6, 2/3, 1/6],
                         [1/6, 1/6, 2/3]], dtype=float)
        weights = np.full(3, 1/3)
    elif order == 7:
        bary = [[1/3, 1/3, 1/3]]
        weights = [0.225]
        a, b, w = 0.059715871789770, 0.470142064105115, 0.132394152788506
        for i in range(3):
            row = [b, b, b]
            row[i] = a
            bary.append(row)
            weights.append(w)
        a, b, w = 0.797426985353087, 0.101286507323456, 0.125939180544827
        for i in range(3):
            row = [b, b, b]
            row[i] = a
            bary.append(row)
            weights.append(w)
        bary, weights = np.asarray(bary), np.asarray(weights)
    else:
        raise ValueError("quadrature order must be 3 or 7")
    return bary @ p, area*weights, avec


def deterministic_jitterbug_path(V0, A, Qs, ds=0.01, max_steps=20000,
                              collapse_tol=0.03):
    """Constrained continuation with canonical tangent and collapse event search.

    The raw SVD null vector has arbitrary sign. In addition, checking the
    collapse threshold only at accepted endpoints can let a coarse step jump
    over a near-collision. We therefore canonicalize the initial tangent and
    monitor 16 corrected substeps inside each arclength step, bisecting the
    first threshold crossing.
    """
    def F(w):
        return np.array([w @ Qs[0] @ w - 1, w @ Qs[1] @ w - 1])

    def Jf(w):
        return np.array([2*w @ Qs[0], 2*w @ Qs[1]])

    def correct(w_start, tangent, step, alpha):
        w = w_start + (alpha*step)*tangent
        for _ in range(60):
            matrix = np.vstack([Jf(w), tangent])
            dw = np.linalg.lstsq(
                matrix, np.concatenate([-F(w), [0.0]]), rcond=None)[0]
            w = w + dw
            if np.linalg.norm(dw) < 1e-13:
                break
        return w

    def minimum_pair_distance(w):
        positions = np.asarray([M @ w for M in A])
        distances = np.linalg.norm(
            positions[:, None, :] - positions[None, :, :], axis=-1)
        np.fill_diagonal(distances, np.inf)
        return float(distances.min())

    w = np.asarray(V0[0], dtype=float).copy()
    _, _, vt = np.linalg.svd(Jf(w))
    tangent = vt[-1]
    nz = np.flatnonzero(np.abs(tangent) > 1e-12)
    if len(nz) and tangent[nz[0]] < 0:
        tangent = -tangent
    path = [w.copy()]
    for _ in range(max_steps):
        previous_alpha = 0.0
        event_bracket = None
        candidate = None
        for alpha in np.linspace(1.0/16.0, 1.0, 16):
            probe = correct(w, tangent, float(ds), float(alpha))
            if minimum_pair_distance(probe) < collapse_tol:
                event_bracket = (previous_alpha, float(alpha))
                break
            previous_alpha = float(alpha)
            candidate = probe
        if event_bracket is not None:
            low, high = event_bracket
            for _ in range(40):
                mid = 0.5*(low+high)
                probe = correct(w, tangent, float(ds), mid)
                if minimum_pair_distance(probe) < collapse_tol:
                    high = mid
                else:
                    low = mid
            w = correct(w, tangent, float(ds), low)
            path.append(w.copy())
            break
        if candidate is None:
            break
        w = candidate
        path.append(w.copy())
        _, _, vtn = np.linalg.svd(Jf(w))
        next_tangent = vtn[-1]
        if next_tangent @ tangent < 0:
            next_tangent = -next_tangent
        tangent = next_tangent
    return np.asarray(path)


def source_current(times, dc_current_A, ac_amplitude_A=0.0,
                   frequency_hz=0.0, phase_rad=0.0):
    t = np.asarray(times, dtype=float)
    vals = float(dc_current_A) + float(ac_amplitude_A)*np.cos(
        2*np.pi*float(frequency_hz)*t + float(phase_rad))
    return vals


def _flux_for_positions(points, weights, area_vector, source_points,
                        source_dl, current_A, turns):
    B = biot_savart_polygon(points, source_points, source_dl, current_A)
    return float(turns*np.sum(weights*(B @ area_vector)))


def build_nonuniform_panel_flux_run(
    edge_length_m=0.1, speed_m_s=0.01, turns=100,
    ds=0.08, source_radius_m=0.20, source_segments=256,
    source_dc_current_A=1.0, source_ac_amplitude_A=0.0,
    source_frequency_hz=0.0, source_phase_rad=0.0,
    quadrature_order=7,
):
    """Integrate source-coil B(x,t) over the eight actual moving triangles.

    The interval flux increment is split symmetrically into (i) panel motion
    through the spatial field gradient and (ii) source-current/time variation.
    The two increments sum algebraically to the full endpoint flux change.
    """
    scalars = [edge_length_m, speed_m_s, source_radius_m,
               source_dc_current_A, source_ac_amplitude_A,
               source_frequency_hz, source_phase_rad]
    if not np.all(np.isfinite(scalars)):
        raise ValueError("all scalar parameters must be finite")
    if edge_length_m <= 0 or speed_m_s <= 0 or source_radius_m <= 0:
        raise ValueError("length, speed and source radius must be positive")
    if turns < 1 or int(turns) != turns:
        raise ValueError("turns must be a positive integer")
    if source_segments < 32:
        raise ValueError("source_segments must be at least 32")
    if source_frequency_hz < 0 or quadrature_order not in (3, 7):
        raise ValueError("invalid frequency or quadrature order")
    if abs(source_ac_amplitude_A) > abs(source_dc_current_A):
        raise ValueError("AC source amplitude must not exceed absolute DC bias")

    V0 = cuboctahedron()
    T = tetrahedral_group()
    A, Qs = orbit_data(V0, T)
    path = deterministic_jitterbug_path(V0, A, Qs, ds=ds)
    Wcfg = configs(path, A)*float(edge_length_m)
    tris = rigid_triangles(V0)
    labels = list(tris.keys())
    times = np.concatenate(([0.0], np.cumsum(
        np.linalg.norm(np.diff(path, axis=0), axis=1)
        *float(edge_length_m)/float(speed_m_s))))
    source_pts, source_dl = circular_source_segments(
        source_radius_m, np.zeros(3), np.array([0., 0., 1.]),
        int(source_segments))
    currents = source_current(times, source_dc_current_A,
                              source_ac_amplitude_A, source_frequency_hz,
                              source_phase_rad)
    if np.any(np.abs(currents) < 1e-12):
        # Zero is allowed physically; it is not a singularity. Keep explicit.
        pass

    nframes, npanels = len(times), len(labels)
    flux = np.zeros((nframes, npanels))
    panel_areas = np.zeros((nframes, npanels))
    edge_residual = 0.0
    for k, frame in enumerate(Wcfg):
        for j, label in enumerate(labels):
            vertices = frame[tris[label]]
            points, weights, avec = triangle_quadrature(
                vertices, quadrature_order)
            panel_areas[k, j] = np.linalg.norm(avec)
            edge_lengths = [np.linalg.norm(vertices[1]-vertices[0]),
                            np.linalg.norm(vertices[2]-vertices[1]),
                            np.linalg.norm(vertices[0]-vertices[2])]
            edge_residual = max(edge_residual,
                                float(np.max(np.abs(np.asarray(edge_lengths)
                                                    - edge_length_m))))
            flux[k, j] = _flux_for_positions(
                points, weights, avec, source_pts, source_dl,
                currents[k], int(turns))

    dphi_motion = np.zeros((nframes-1, npanels))
    dphi_source = np.zeros_like(dphi_motion)
    for k in range(nframes-1):
        for j, label in enumerate(labels):
            p0 = Wcfg[k][tris[label]]
            p1 = Wcfg[k+1][tris[label]]
            q0, w0, a0 = triangle_quadrature(p0, quadrature_order)
            q1, w1, a1 = triangle_quadrature(p1, quadrature_order)
            if not np.allclose(a0, a1, rtol=0, atol=1e-12):
                raise ArithmeticError("panel area vector changed along path")
            # Same barycentric quadrature nodes on the two endpoint surfaces.
            f00 = _flux_for_positions(q0, w0, a0, source_pts, source_dl,
                                      currents[k], int(turns))
            f10 = _flux_for_positions(q1, w1, a1, source_pts, source_dl,
                                      currents[k], int(turns))
            f01 = _flux_for_positions(q0, w0, a0, source_pts, source_dl,
                                      currents[k+1], int(turns))
            f11 = _flux_for_positions(q1, w1, a1, source_pts, source_dl,
                                      currents[k+1], int(turns))
            dphi_motion[k, j] = 0.5*((f10-f00)+(f11-f01))
            dphi_source[k, j] = 0.5*((f01-f00)+(f11-f10))

    dphi_total = np.diff(flux, axis=0)
    dt = np.diff(times)[:, None]
    emf_motion = -dphi_motion/dt
    emf_source = -dphi_source/dt
    emf_total = -dphi_total/dt
    split_resid = float(np.max(np.abs(
        dphi_total-dphi_motion-dphi_source)))
    return {
        "model": "finite circular source filament; flux integrated over actual eight Jitterbug triangular panels",
        "status": "conditional Biot-Savart/quadrature model; not a calibrated stator or measured apparatus",
        "source": {
            "geometry": "fixed circular filament in xy-plane, centered at origin",
            "radius_m": float(source_radius_m),
            "segments": int(source_segments),
            "field": "polygonal Biot-Savart midpoint-segment approximation",
            "current": {
                "law_A": "I_dc + I_ac*cos(2*pi*f*t + phase)",
                "dc_A": float(source_dc_current_A),
                "ac_amplitude_A": float(source_ac_amplitude_A),
                "frequency_hz": float(source_frequency_hz),
                "phase_rad": float(source_phase_rad),
            },
        },
        "receiver": {
            "surfaces": "eight actual rigid triangles from rigid_triangles on Gray/Jitterbug configurations",
            "turns_per_panel": int(turns),
            "quadrature_order": int(quadrature_order),
            "quadrature": "barycentric Dunavant triangle rule",
        },
        "kinematic_clock": {
            "path_parameter": "pseudo-arclength",
            "time_conversion": "constant supplied physical arclength speed",
            "edge_length_m": float(edge_length_m),
            "speed_m_s": float(speed_m_s),
            "duration_s": float(times[-1]),
        },
        "counts": {"frames": int(nframes), "panels": int(npanels),
                   "vertices": 12, "source_segments": int(source_segments)},
        "max_panel_edge_length_residual_m": float(edge_residual),
        "max_panel_area_variation_m2": float(np.max(np.abs(
            panel_areas-panel_areas[0:1]))),
        "max_abs_flux_linkage_Wb_turn": float(np.max(np.abs(flux))),
        "max_abs_emf_total_V": float(np.max(np.abs(emf_total))),
        "max_abs_emf_from_panel_motion_through_gradient_V": float(
            np.max(np.abs(emf_motion))),
        "max_abs_emf_from_source_time_variation_V": float(
            np.max(np.abs(emf_source))),
        "max_flux_increment_split_residual_Wb_turn": split_resid,
        "max_emf_split_residual_V": float(np.max(np.abs(
            emf_total-emf_motion-emf_source))),
        "classification": {
            "triangle geometry": "EXACT at each supplied configuration",
            "finite-source field": "NUMERICALLY APPROXIMATED by polygonal Biot-Savart segments",
            "surface flux": "NUMERICALLY APPROXIMATED by stated triangle quadrature",
            "motion/source split": "EXACT symmetric endpoint identity for the computed endpoint fluxes",
            "continuous-time and quadrature convergence": "OPEN until refinement study",
        },
        "flux_linkage_Wb_turn": flux.tolist(),
        "emf_total_V": emf_total.tolist(),
        "emf_panel_motion_V": emf_motion.tolist(),
        "emf_source_time_variation_V": emf_source.tolist(),
        "times_s": times.tolist(),
    }


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output", type=Path, default=None)
    p.add_argument("--ds", type=float, default=0.08)
    p.add_argument("--quadrature-order", type=int, choices=(3, 7), default=7)
    p.add_argument("--source-segments", type=int, default=256)
    p.add_argument("--source-dc-current-A", type=float, default=1.0)
    p.add_argument("--source-ac-amplitude-A", type=float, default=0.0)
    p.add_argument("--source-frequency-hz", type=float, default=0.0)
    args = p.parse_args()
    report = build_nonuniform_panel_flux_run(
        ds=args.ds, quadrature_order=args.quadrature_order,
        source_segments=args.source_segments,
        source_dc_current_A=args.source_dc_current_A,
        source_ac_amplitude_A=args.source_ac_amplitude_A,
        source_frequency_hz=args.source_frequency_hz)
    rendered = json.dumps(report, indent=2)
    if args.output:
        args.output.write_text(rendered+"\n", encoding="utf-8")
    print(rendered)


if __name__ == "__main__":
    main()

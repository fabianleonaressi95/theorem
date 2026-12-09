"""Rotating-field flux through the actual eight triangular Jitterbug panels."""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from audits.jitterbug_gray_kinematics import cuboctahedron, rigid_triangles, tetrahedral_group, orbit_data, jitterbug_path, configs

def triangle_area_vector(vertices):
    p = np.asarray(vertices, dtype=float)
    if p.shape != (3, 3) or not np.all(np.isfinite(p)):
        raise ValueError("triangle vertices must be a finite (3,3) array")
    area_vector = 0.5 * np.cross(p[1] - p[0], p[2] - p[0])
    if np.linalg.norm(area_vector) <= 1e-15:
        raise ValueError("degenerate triangular panel")
    return area_vector

def rotating_three_phase_field(times, phase_peak_tesla, omega, phase=0.0, phase_sequence=1):
    t = np.asarray(times, dtype=float)
    bp, omega, phase = float(phase_peak_tesla), float(omega), float(phase)
    if t.ndim != 1 or not np.all(np.isfinite(t)):
        raise ValueError("times must be a finite one-dimensional array")
    if not np.isfinite(bp) or bp < 0 or not np.isfinite(omega) or omega < 0:
        raise ValueError("field amplitude and omega must be finite and non-negative")
    if not np.isfinite(phase) or phase_sequence not in (-1, 1):
        raise ValueError("phase must be finite and phase_sequence must be +/-1")
    theta = omega * t + phase
    amplitude = 1.5 * bp
    return amplitude * np.column_stack((np.cos(theta), phase_sequence*np.sin(theta), np.zeros_like(theta)))

def decompose_flux_emf(area_vectors, field, times, turns):
    A, B, t = np.asarray(area_vectors, float), np.asarray(field, float), np.asarray(times, float)
    if A.ndim != 3 or A.shape[2] != 3 or B.shape != (A.shape[0], 3):
        raise ValueError("area_vectors must be (frames,panels,3), field (frames,3)")
    if len(t) != A.shape[0] or len(t) < 2 or np.any(np.diff(t) <= 0):
        raise ValueError("times must be strictly increasing and match frames")
    if isinstance(turns, bool) or int(turns) != turns or int(turns) < 1:
        raise ValueError("turns must be a positive integer")
    n = int(turns)
    flux = n * np.einsum("fpi,fi->fp", A, B)
    dt = np.diff(t)[:, None]
    dA, dB = np.diff(A, axis=0), np.diff(B, axis=0)
    Amid, Bmid = 0.5*(A[1:]+A[:-1]), 0.5*(B[1:]+B[:-1])
    emf_motion = -n*np.einsum("fpi,fi->fp", dA, Bmid)/dt
    emf_field = -n*np.einsum("fpi,fi->fp", Amid, dB)/dt
    emf_total = -np.diff(flux, axis=0)/dt
    return flux, emf_motion, emf_field, emf_total

def build_actual_panel_flux_run(edge_length_m=0.1, speed_m_s=0.01, turns=100,
        phase_peak_tesla=0.1, electrical_frequency_hz=50.0, phase=0.0,
        phase_sequence=1, ds=0.08):
    if edge_length_m <= 0 or speed_m_s <= 0:
        raise ValueError("edge_length_m and speed_m_s must be positive")
    if electrical_frequency_hz < 0 or not np.isfinite(electrical_frequency_hz):
        raise ValueError("electrical_frequency_hz must be finite and non-negative")
    V0 = cuboctahedron()
    T = tetrahedral_group()
    A_group, Qs = orbit_data(V0, T)
    path = jitterbug_path(V0, A_group, Qs, ds=ds)
    Wcfg = configs(path, A_group) * float(edge_length_m)
    triangles = rigid_triangles(V0)
    labels = list(triangles.keys())
    nframes, npanels = len(Wcfg), len(labels)
    times = np.concatenate(([0.0], np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1)*edge_length_m/speed_m_s)))
    field = rotating_three_phase_field(times, phase_peak_tesla, 2*np.pi*electrical_frequency_hz, phase, phase_sequence)
    area_vectors = np.empty((nframes, npanels, 3), dtype=float)
    edge_residuals = []
    for k, frame in enumerate(Wcfg):
        for j, label in enumerate(labels):
            points = frame[triangles[label]]
            area_vectors[k, j] = triangle_area_vector(points)
            lengths = [np.linalg.norm(points[1]-points[0]), np.linalg.norm(points[2]-points[1]), np.linalg.norm(points[0]-points[2])]
            edge_residuals.extend(np.abs(np.asarray(lengths)-edge_length_m))
    flux, emf_motion, emf_field, emf_total = decompose_flux_emf(area_vectors, field, times, turns)
    areas = np.linalg.norm(area_vectors, axis=2)
    normals = area_vectors / areas[:, :, None]
    max_area_vector_change = float(np.max(np.abs(area_vectors-area_vectors[0:1])))
    max_normal_change = float(np.max(np.abs(normals-normals[0:1])))
    return {
        "model": "eight ideal N-turn windings spanning actual Gray/Jitterbug triangular panel surfaces",
        "status": "conditional kinematic-electromagnetic model; no measured apparatus validation",
        "geometry_source": "cuboctahedron -> tetrahedral symmetry orbit -> jitterbug_path -> configs -> rigid_triangles",
        "panel_labels": [list(x) for x in labels],
        "counts": {"frames": nframes, "panels": npanels, "vertices": 12, "rigid_struts": 24},
        "kinematic_clock": {"path_parameter": "pseudo-arclength", "time_conversion": "constant physical arclength speed supplied by model", "edge_length_m": float(edge_length_m), "speed_m_s": float(speed_m_s), "duration_s": float(times[-1])},
        "field": {"model": "uniform balanced three-phase Ferraris fundamental", "phase_peak_tesla": float(phase_peak_tesla), "resultant_peak_tesla": float(1.5*phase_peak_tesla), "electrical_frequency_hz": float(electrical_frequency_hz), "phase_rad": float(phase), "phase_sequence": int(phase_sequence)},
        "turns_per_panel": int(turns),
        "max_panel_edge_length_residual_m": float(max(edge_residuals)),
        "max_panel_area_vector_change_m2": max_area_vector_change,
        "max_panel_normal_change": max_normal_change,
        "min_panel_area_m2": float(areas.min()), "max_panel_area_m2": float(areas.max()),
        "max_abs_flux_linkage_Wb_turn": float(np.max(np.abs(flux))),
        "max_abs_emf_total_V": float(np.max(np.abs(emf_total))),
        "max_abs_emf_from_panel_motion_V": float(np.max(np.abs(emf_motion))),
        "max_abs_emf_from_rotating_field_V": float(np.max(np.abs(emf_field))),
        "max_emf_decomposition_residual_V": float(np.max(np.abs(emf_total-emf_motion-emf_field))),
        "area_vectors_m2": area_vectors.tolist(), "panel_normals": normals.tolist(),
        "flux_linkage_Wb_turn": flux.tolist(), "emf_total_V": emf_total.tolist(),
        "emf_panel_motion_V": emf_motion.tolist(), "emf_rotating_field_V": emf_field.tolist(),
        "times_s": times.tolist(),
    }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=None)
    parser.add_argument("--ds", type=float, default=0.08)
    parser.add_argument("--edge-length-m", type=float, default=0.1)
    parser.add_argument("--speed-m-s", type=float, default=0.01)
    parser.add_argument("--turns", type=int, default=100)
    parser.add_argument("--phase-peak-tesla", type=float, default=0.1)
    parser.add_argument("--frequency-hz", type=float, default=50.0)
    parser.add_argument("--phase-sequence", type=int, choices=(-1, 1), default=1)
    args = parser.parse_args()
    report = build_actual_panel_flux_run(edge_length_m=args.edge_length_m, speed_m_s=args.speed_m_s, turns=args.turns, phase_peak_tesla=args.phase_peak_tesla, electrical_frequency_hz=args.frequency_hz, ds=args.ds, phase_sequence=args.phase_sequence)
    rendered = json.dumps(report, indent=2)
    if args.output:
        args.output.write_text(rendered+"\n", encoding="utf-8")
    print(rendered)
if __name__ == "__main__":
    main()

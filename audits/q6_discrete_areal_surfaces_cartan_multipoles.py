"""Discrete areal surfaces and Cartan multipoles on the T163 spatial slice."""
from __future__ import annotations

import json
from pathlib import Path
import numpy as np
from scipy.spatial import ConvexHull, QhullError

try:
    from scripts.audit_q6_lorentzian_sl2c_cartan import (
        build_lorentzian_links, q6_square_faces, face_holonomy,
        random_sl2c_gauges, lorentz_vector_representation, ETA, I4,
    )
except ModuleNotFoundError:
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from scripts.audit_q6_lorentzian_sl2c_cartan import (
        build_lorentzian_links, q6_square_faces, face_holonomy,
        random_sl2c_gauges, lorentz_vector_representation, ETA, I4,
    )


def triangle_area(a, b, c):
    return 0.5 * float(np.linalg.norm(np.cross(b - a, c - a)))


def hull_surface(points):
    hull = ConvexHull(points)
    triangles = np.asarray(hull.simplices, dtype=int)
    area = sum(triangle_area(*points[tri]) for tri in triangles)
    edges = {
        tuple(sorted((int(tri[i]), int(tri[(i + 1) % 3]))))
        for tri in triangles for i in range(3)
    }
    vertex_ids = set(int(i) for tri in triangles for i in tri)
    euler = len(vertex_ids) - len(edges) + len(triangles)
    return {
        "area": float(area),
        "triangles": triangles,
        "hull": hull,
        "vertex_count": len(vertex_ids),
        "edge_count": len(edges),
        "face_count": int(len(triangles)),
        "euler_characteristic": int(euler),
        "all_shell_points_are_hull_vertices": len(vertex_ids) == len(points),
    }


def weighted_angular_multipoles(directions, values):
    directions = np.asarray(directions, dtype=float)
    values = np.asarray(values, dtype=float)
    weights = np.abs(values)
    denom = float(weights.sum())
    if denom <= 1e-15:
        return {"defined": False, "reason": "all weights vanish"}
    signed = values / denom
    dipole = np.einsum("n,ni->i", signed, directions)
    raw_quad = np.einsum("n,ni,nj->ij", signed, directions, directions)
    quad = raw_quad - np.eye(3) * np.trace(raw_quad) / 3.0
    return {
        "defined": True,
        "normalization": "signed observable weights divided by sum(abs(weights))",
        "dipole_l1": dipole.tolist(),
        "quadrupole_l2_stf": quad.tolist(),
        "dipole_norm": float(np.linalg.norm(dipole)),
        "quadrupole_frobenius_norm": float(np.linalg.norm(quad)),
        "weighted_monopole": float(signed.sum()),
    }


def cartan_face_data(data, links=None, coframes=None):
    links = data["links"] if links is None else links
    coframes = data["coframes"] if coframes is None else coframes
    coords = data["coordinates"]
    rows = []
    for face in q6_square_faces():
        base, vi, vij, vj = face
        loop = (base, vi, vij, vj, base)
        P = I4.copy()
        tau = np.zeros(4)
        for u, v in zip(loop[:-1], loop[1:]):
            tau += np.linalg.inv(P) @ coframes[(u, v)]
            P = links[(u, v)] @ P
        center = np.mean(coords[[base, vi, vij, vj], 1:], axis=0)
        radius = float(np.linalg.norm(center))
        direction = center / radius if radius > 1e-14 else np.zeros(3)
        rows.append({
            "face": face,
            "radius": radius,
            "direction": direction,
            "holonomy_trace_defect": float(4.0 - np.trace(P)),
            "torsion_minkowski_square": float(tau @ ETA @ tau),
        })
    return rows


def gauge_invariance_residual(data, rows):
    gauges = random_sl2c_gauges(seed=20261130)
    gauge_L = [lorentz_vector_representation(S) for S in gauges]
    links_g, coframes_g = {}, {}
    for (g, h), A in data["spin_links"].items():
        Ag = gauges[h] @ A @ np.linalg.inv(gauges[g])
        links_g[(g, h)] = lorentz_vector_representation(Ag)
        coframes_g[(g, h)] = gauge_L[g] @ data["coframes"][(g, h)]
    rows_g = cartan_face_data(data, links_g, coframes_g)
    trace_res = max(abs(a["holonomy_trace_defect"] - b["holonomy_trace_defect"])
                    for a, b in zip(rows, rows_g))
    torsion_res = max(abs(a["torsion_minkowski_square"] - b["torsion_minkowski_square"])
                      for a, b in zip(rows, rows_g))
    return float(trace_res), float(torsion_res)


def build_areal_surface_report():
    data = build_lorentzian_links()
    spatial = np.asarray(data["coordinates"][:, 1:], dtype=float)
    radii = np.linalg.norm(spatial, axis=1)
    rounded = np.round(radii, 12)
    shell_radii, shell_ids, shell_counts = np.unique(
        rounded, return_inverse=True, return_counts=True
    )
    surfaces = []
    hulls = []
    for shell_index, radius in enumerate(shell_radii):
        ids = np.flatnonzero(shell_ids == shell_index)
        points = spatial[ids]
        surface = hull_surface(points)
        hulls.append(surface["hull"])
        area = surface["area"]
        surface_record = {
            "shell_index": int(shell_index),
            "vertex_radius": float(radius),
            "input_vertex_count": int(len(ids)),
            "hull_vertex_count": surface["vertex_count"],
            "triangulated_edge_count": surface["edge_count"],
            "triangle_count": surface["face_count"],
            "euler_characteristic": surface["euler_characteristic"],
            "all_shell_points_are_hull_vertices": surface["all_shell_points_are_hull_vertices"],
            "area_spatial_coframe_units_squared": area,
            "areal_radius_spatial_coframe_units": float(np.sqrt(area / (4.0 * np.pi))),
            "triangles": surface["triangles"].tolist(),
        }
        surfaces.append(surface_record)

    nested = []
    for i in range(len(hulls) - 1):
        # ConvexHull.equations encode outward half-spaces: n.x + b <= 0 inside.
        inner_points = spatial[np.flatnonzero(shell_ids == i)]
        outer_hull = hulls[i + 1]
        max_violation = float(np.max(inner_points @ outer_hull.equations[:, :3].T
                                     + outer_hull.equations[:, 3]))
        nested.append({
            "inner_shell": i,
            "outer_shell": i + 1,
            "maximum_outer_halfspace_violation": max_violation,
            "inner_vertices_inside_outer_hull": max_violation <= 1e-9,
        })

    face_rows = cartan_face_data(data)
    assignments = np.asarray([
        int(np.argmin(np.abs(shell_radii - row["radius"]))) for row in face_rows
    ])
    shell_cartan = []
    for i, radius in enumerate(shell_radii):
        selected = [row for row, assignment in zip(face_rows, assignments) if assignment == i]
        directions = np.asarray([row["direction"] for row in selected])
        trace_values = np.asarray([row["holonomy_trace_defect"] for row in selected])
        torsion_values = np.asarray([row["torsion_minkowski_square"] for row in selected])
        shell_cartan.append({
            "nearest_vertex_shell_index": i,
            "vertex_shell_radius": float(radius),
            "associated_face_count": len(selected),
            "face_centroid_radius_min_max": [
                float(min(row["radius"] for row in selected)),
                float(max(row["radius"] for row in selected)),
            ] if selected else None,
            "holonomy_trace_defect_multipoles": weighted_angular_multipoles(directions, trace_values),
            "torsion_minkowski_square_multipoles": weighted_angular_multipoles(directions, torsion_values),
        })

    trace_gauge, torsion_gauge = gauge_invariance_residual(data, face_rows)
    areas = [item["area_spatial_coframe_units_squared"] for item in surfaces]
    areal_radii = [item["areal_radius_spatial_coframe_units"] for item in surfaces]
    report = {
        "status": "FINITE_Q6_DISCRETE_AREAL_SURFACES_AND_CARTAN_MULTIPOLES",
        "epistemic_status": "NUMERICALLY_VERIFIED_FINITE_FIXED_SLICE_CONSTRUCTION",
        "construction": {
            "carrier": "64 T163 projected vertices, grouped by the four existing spatial radial shells",
            "surface_definition": "convex hull of each shell's vertices, triangulated by scipy.spatial.ConvexHull",
            "spatial_metric": "Euclidean metric on the selected T163 global spatial slice; edge/chord vectors are endpoint differences, equivalently path integrals of the exact coordinate coframe",
            "area": "sum of Euclidean triangle areas from cross products",
            "areal_radius": "sqrt(area/(4*pi)); not calibrated to physical length",
            "face_assignment": "each Q6 square face assigned to nearest vertex-shell radius by its spatial centroid radius",
        },
        "radial_shells": [
            {"radius": float(r), "count": int(c)}
            for r, c in zip(shell_radii, shell_counts)
        ],
        "surfaces": surfaces,
        "surface_nesting": nested,
        "area_monotonicity": {
            "areas_strictly_increasing": bool(all(a < b for a, b in zip(areas, areas[1:]))),
            "areal_radii_strictly_increasing": bool(all(a < b for a, b in zip(areal_radii, areal_radii[1:]))),
        },
        "cartan_face_multipoles": shell_cartan,
        "gauge_invariance": {
            "face_holonomy_trace_defect_max_residual": trace_gauge,
            "face_torsion_minkowski_square_max_residual": torsion_gauge,
        },
        "checks": {
            "four_shells": len(surfaces) == 4,
            "all_hulls_closed_spherical_topology": all(s["euler_characteristic"] == 2 for s in surfaces),
            "positive_areas": all(a > 0.0 for a in areas),
            "positive_areal_radii": all(r > 0.0 for r in areal_radii),
            "all_shell_points_are_hull_vertices": all(s["all_shell_points_are_hull_vertices"] for s in surfaces),
            "nested_shell_hulls": all(item["inner_vertices_inside_outer_hull"] for item in nested),
            "strictly_increasing_areas": all(a < b for a, b in zip(areas, areas[1:])),
            "gauge_invariant_face_trace": trace_gauge < 1e-8,
            "gauge_invariant_minkowski_torsion_square": torsion_gauge < 1e-8,
        },
        "limits": [
            "areas are fixed-slice convex-hull areas, not areas of a derived dynamical two-surface",
            "the spatial metric uses the T163 preferred global observer/time slicing and is not claimed invariant under arbitrary local boosts",
            "nearest-shell face assignment is a declared diagnostic binning, not a canonical foliation",
            "Cartan multipoles are finite diagnostics, not continuum curvature multipoles",
            "no lapse, mass, field equations, Schwarzschild matching, or Kruskal extension is derived",
            "T163/T166 branching and continuum-limit obstructions remain open",
        ],
    }
    if not all(report["checks"].values()):
        raise AssertionError(f"areal-surface checks failed: {report['checks']}")
    return report


def main():
    report = build_areal_surface_report()
    output = Path("results/json/q6_discrete_areal_surfaces_cartan_multipoles_2026-11-30.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()

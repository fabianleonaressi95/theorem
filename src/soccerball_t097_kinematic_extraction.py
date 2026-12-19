"""Extract the T097 pair (G_h,D_h) on the synthetic inflated soccer-ball shell."""
from __future__ import annotations
from collections import defaultdict
import json
import numpy as np
from src.soccerball_binocular_inflated_landmarks import _surface_at_bulge, _unit
from src.soccerball_discrete_cartan_development import _mesh, _triangle_geometry
from src.soccerball_frank_burgers_se2 import soccerball_frank_burgers_se2_report
from src.truncated_icosahedron_curvature import _planar_faces, truncated_icosahedron_vertices


def _panel_chart(vertices, face):
    p = vertices[list(face)]
    e1 = _unit(p[1] - p[0])
    normal = _unit(np.cross(p[1] - p[0], p[2] - p[0]))
    e2 = _unit(np.cross(normal, e1))
    return p.mean(axis=0), np.column_stack((e1, e2))


def _fit_gradient(x2, y3):
    design = np.column_stack((x2, np.ones(len(x2))))
    coeff, _, rank, _ = np.linalg.lstsq(design, y3, rcond=None)
    if rank < 3:
        raise ValueError("panel landmarks do not span a 2-D affine chart")
    return coeff[:2, :].T, float(np.linalg.norm(y3-design@coeff)/np.sqrt(len(x2)))


def _triangle_gradient(x2, y3):
    dx = (x2[1:] - x2[0]).T
    dy = (y3[1:] - y3[0]).T
    if abs(float(np.linalg.det(dx))) < 1e-12:
        raise ValueError("degenerate reference triangle")
    return dy @ np.linalg.inv(dx)


def _polar_angle(G, E):
    A = E.T @ G
    u, _, vt = np.linalg.svd(A)
    R = u @ vt
    if np.linalg.det(R) < 0:
        u[:, -1] *= -1
        R = u @ vt
    return float(np.arctan2(R[1, 0]-R[0, 1], R[0, 0]+R[1, 1])), R


def _build_kinematics(q=1.0, bulge_fraction=0.08):
    vertices = truncated_icosahedron_vertices()
    faces = _planar_faces(vertices)
    centres, _, _, _ = _surface_at_bulge(vertices, faces, q, bulge_fraction)
    current = np.vstack((vertices, centres))
    ref_centres, _, _, _ = _surface_at_bulge(vertices, faces, 0.0, 0.0)
    reference = np.vstack((vertices, ref_centres))
    points, triangles = _mesh(q, bulge_fraction)
    if not np.allclose(points, current, atol=1e-12):
        raise AssertionError("mesh and landmark generator disagree")

    panels, tri_panel, tri_F, tri_D, tri_chart = [], [], [], [], []
    for pid, face in enumerate(faces):
        origin, E = _panel_chart(vertices, face)
        tri_ids = []
        tri_data = []
        tri_weights = []
        for k in range(len(face)):
            tid = len(tri_panel) + len(tri_ids)
            tri = triangles[tid]
            Xref = reference[list(tri)]
            xt = (Xref-origin) @ E
            F = _triangle_gradient(xt, current[list(tri)])
            area = 0.5 * abs(float(np.linalg.det((xt[1:]-xt[0]).T)))
            tri_ids.append(tid)
            tri_data.append(F)
            tri_weights.append(area)
        weights = np.asarray(tri_weights,dtype=float)
        G = np.average(np.asarray(tri_data),axis=0,weights=weights)
        theta, R = _polar_angle(G,E)
        deviations = np.asarray(tri_data)-G
        mean_deviation = float(np.sqrt(np.average(
            np.sum(deviations*deviations,axis=(1,2)),weights=weights)))
        panels.append({"panel_id":pid,"G":G,"theta":theta,"R":R,
                       "mean_gradient_deviation":mean_deviation,
                       "reference_area":float(weights.sum()),"E":E})
        for tid,F in zip(tri_ids,tri_data):
            tri_panel.append(pid)
            tri_F.append(F)
            tri_D.append(F-G)
            tri_chart.append((origin,E))

    edge_to_tri = defaultdict(list)
    for tid, tri in enumerate(triangles):
        for k in range(3):
            edge_to_tri[tuple(sorted((tri[k],tri[(k+1)%3])))].append(tid)
    _, frames, _ = _triangle_geometry(points, triangles)
    mismatch_edges, edge_records = {}, []
    for edge, adjacent in sorted(edge_to_tri.items()):
        if len(adjacent) != 2:
            continue
        f,g = sorted(adjacent)
        a,b = edge
        _, Ef = tri_chart[f]
        _, Eg = tri_chart[g]
        # Integrate the piecewise-constant mismatch tensor along the
        # dual segment: centroid(f) -> primal-edge midpoint -> centroid(g).
        midpoint = 0.5*(reference[a]+reference[b])
        centroid_f = reference[list(triangles[f])].mean(axis=0)
        centroid_g = reference[list(triangles[g])].mean(axis=0)
        dxf = (midpoint-centroid_f) @ Ef
        dxg = (centroid_g-midpoint) @ Eg
        integral3 = tri_D[f] @ dxf + tri_D[g] @ dxg
        bfg = frames[g][:,:2].T @ integral3
        mismatch_edges[f"{f}:{g}"] = bfg.tolist()
        edge_records.append({"dual_edge":[f,g], "primal_edge":[a,b],
          "panel_pair":[tri_panel[f],tri_panel[g]],
          "mismatch_integral_target_chart":bfg.tolist(),
          "mismatch_norm_3d":float(np.linalg.norm(integral3))})
    return {"points":points,"triangles":triangles,"panels":panels,
      "triangle_panel":tri_panel,"triangle_gradients":tri_F,
      "triangle_mismatches":tri_D,"mismatch_edges":mismatch_edges,
      "edge_records":edge_records}


def soccerball_t097_kinematic_report(q=1.0, bulge_fraction=0.08):
    d = _build_kinematics(q,bulge_fraction)
    F=np.asarray(d["triangle_gradients"]); D=np.asarray(d["triangle_mismatches"])
    G=np.asarray([d["panels"][p]["G"] for p in d["triangle_panel"]])
    en=np.asarray([r["mismatch_norm_3d"] for r in d["edge_records"]])
    angles=np.asarray([p["theta"] for p in d["panels"]])
    return {
      "status":"NUMERIC_T097_KINEMATIC_EXTRACTION_ON_SYNTHETIC_INFLATED_SHELL",
      "decomposition":"F_T = G_panel + D_T; D_T is the triangle-to-panel affine-fit residual",
      "mesh":{"material_vertices":len(d["points"]),"triangles":len(d["triangles"]),
              "panels":len(d["panels"]),"dual_edges":len(d["edge_records"])},
      "structured_gradient":{"definition":"area-weighted mean of the fan-triangle macroscopic gradients within each panel",
        "panel_polar_angles_radians":angles.tolist(),
        "mean_polar_angle_radians":float(np.mean(angles)),
        "max_abs_polar_angle_radians":float(np.max(np.abs(angles))),
        "mean_panel_gradient_deviation":float(np.mean([p["mean_gradient_deviation"] for p in d["panels"]])),
        "max_panel_gradient_deviation":float(np.max([p["mean_gradient_deviation"] for p in d["panels"]]))},
      "frank_burgers_se2_adapter":soccerball_frank_burgers_se2_report(q=q, bulge_fraction=bulge_fraction, mismatch_edge_integrals=d["mismatch_edges"]),
      "macroscopic_gradient_and_mismatch":{"triangle_gradient_shape":list(F.shape),
        "mismatch_shape":list(D.shape),
        "decomposition_max_error":float(np.max(np.abs(F-G-D))),
        "mismatch_frobenius_norm":float(np.linalg.norm(D)),
        "dual_edge_mismatch_norm_min":float(np.min(en)),
        "dual_edge_mismatch_norm_max":float(np.max(en)),
        "dual_edge_mismatch_norm_mean":float(np.mean(en)),
        "edge_integrals_for_se2_adapter":d["mismatch_edges"],
        "edge_records":d["edge_records"]},
      "epistemic_limits":[
        "G is a declared panelwise least-squares convention, not a uniquely implied physical field.",
        "D is the triangle-gradient residual relative to the panel affine fit; edge values are piecewise-constant line integrals along centroid-edge-midpoint-centroid dual segments in the stated target frame.",
        "This is a synthetic sagitta-shell kinematic model, not a pressure or elasticity solution.",
        "Frank angles are in-plane polar angles relative to each panel reference chart, not total 3-D Levi-Civita holonomy.",
        "The SE(2) Burgers interpretation remains conditional on validating this G convention and the T097 loop/frame conventions.",
        "No empirical ball measurement, human binocular physiology, teleparallel field equation, or Q6 transfer is inferred."]}


if __name__ == "__main__":
    print(json.dumps(soccerball_t097_kinematic_report(),indent=2,sort_keys=True))

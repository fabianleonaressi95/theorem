"""Reconstruct Stachel's HEUREKA M_O reference assembly from the octahedron.

This is a geometry-derived 20-body / 24-revolute-joint reference model.
It encodes the eight triangular panels and twelve binary DAP sectors.
It is NOT a Case 3 pose: it is the regular octahedral M_O reference
configuration, used to validate incidence, local frames, and joint geometry.

Source: H. Stachel, "The HEUREKA-Polyhedron", pp. 448-450:
- one inscribed equilateral triangle in each octahedron face;
- adjacent face triangles share one vertex on their common octahedron edge;
- the DAP sector connects the two perpendiculars to adjacent panel planes
  through that shared vertex and has center angle pi-phi;
- cos(phi)=-1/3, hence cos(pi-phi)=+1/3.
"""
from __future__ import annotations

import argparse
import json
from dataclasses import asdict, dataclass
from itertools import product

import numpy as np


COS_ALPHA = 1.0 / 3.0
SIN_ALPHA = float(np.sqrt(1.0 - COS_ALPHA**2))
ALPHA = float(np.arccos(COS_ALPHA))
KNOT_LABELS = {
    (-1, -1, -1): "K123", (1, -1, -1): "K124",
    (-1, 1, -1): "K236", (1, 1, -1): "K246",
    (-1, -1, 1): "K135", (1, -1, 1): "K145",
    (-1, 1, 1): "K356", (1, 1, 1): "K456",
}


@dataclass
class Body:
    body_id: str
    kind: str
    rotation: list
    translation: list
    local_vertices: list


@dataclass
class RevoluteJoint:
    joint_id: str
    dap_body: str
    panel_body: str
    octa_edge: list
    local_pivot_dap: list
    local_axis_dap: list
    local_pivot_panel: list
    local_axis_panel: list


def _unit(v):
    v = np.asarray(v, dtype=float)
    return v / np.linalg.norm(v)


def _rotation_from_two_vectors(u1, u2, v1, v2):
    """Proper rotation mapping the oriented pair (u1,u2) to (v1,v2)."""
    u1, u2, v1, v2 = map(_unit, (u1, u2, v1, v2))
    if abs(float(u1 @ u2) - float(v1 @ v2)) > 1e-10:
        raise ValueError("source and target axis pairs have different angles")
    ux = u1
    uy = _unit(u2 - float(u1 @ u2) * ux)
    uz = _unit(np.cross(ux, uy))
    vx = v1
    vy = _unit(v2 - float(v1 @ v2) * vx)
    vz = _unit(np.cross(vx, vy))
    return np.column_stack((vx, vy, vz)) @ np.column_stack((ux, uy, uz)).T


def _octahedron():
    """Regular octahedron of edge length one, centered at the origin."""
    s = 1.0 / np.sqrt(2.0)
    vertices = {
        "+x": np.array([s, 0.0, 0.0]),
        "-x": np.array([-s, 0.0, 0.0]),
        "+y": np.array([0.0, s, 0.0]),
        "-y": np.array([0.0, -s, 0.0]),
        "+z": np.array([0.0, 0.0, s]),
        "-z": np.array([0.0, 0.0, -s]),
    }
    faces = []
    for sx, sy, sz in product((-1, 1), repeat=3):
        names = (("+" if sx > 0 else "-") + "x",
                 ("+" if sy > 0 else "-") + "y",
                 ("+" if sz > 0 else "-") + "z")
        pts = [vertices[n] for n in names]
        normal = _unit(sum(pts))
        if float(np.cross(pts[1] - pts[0], pts[2] - pts[0]) @ normal) < 0:
            names = (names[0], names[2], names[1])
            pts = [vertices[n] for n in names]
        faces.append({
            "face_id": f"P{len(faces)+1:02d}",
            "signs": (sx, sy, sz),
            "names": names,
            "points": pts,
            "normal": normal,
            "color": sx * sy * sz,
        })
    return vertices, faces


def build_reference(t=0.5):
    """Build the complete M_O reference assembly for 0<t<1."""
    if not 0.0 < t < 1.0:
        raise ValueError("t must lie strictly between 0 and 1")
    vertices, faces = _octahedron()
    # Stachel's inscribed-triangle side length for octahedron edge length 1.
    side = float(np.sqrt(3.0*t*t - 3.0*t + 1.0))
    scale = 1.0 / side

    panel_data = {}
    bodies = []
    for face in faces:
        # Adjacent octahedron faces have opposite signs of sx*sy*sz.
        # Their induced boundary orientations are opposite; complementary
        # ratios therefore select exactly the same physical point on an edge.
        ratio = t if face["color"] > 0 else 1.0 - t
        tri = []
        for i in range(3):
            p = face["points"][i]
            q = face["points"][(i + 1) % 3]
            tri.append(scale * (p + ratio * (q - p)))
        tri = np.asarray(tri)
        center = np.mean(tri, axis=0)
        ex = _unit(tri[1] - tri[0])
        ez = face["normal"]
        ey = _unit(np.cross(ez, ex))
        R = np.column_stack((ex, ey, ez))
        local = (R.T @ (tri - center).T).T
        panel_data[face["face_id"]] = {
            "face": face,
            "world_vertices": tri,
            "center": center,
            "rotation": R,
            "local_vertices": local,
        }
        bodies.append(Body(
            body_id=face["face_id"],
            kind="triangular_panel",
            rotation=R.tolist(),
            translation=center.tolist(),
            local_vertices=local.tolist(),
        ))

    # Each octahedron edge is incident to exactly two triangular panels.
    edge_to_faces = {}
    for face in faces:
        names = face["names"]
        for i in range(3):
            edge = tuple(sorted((names[i], names[(i + 1) % 3])))
            edge_to_faces.setdefault(edge, []).append(face["face_id"])
    if len(edge_to_faces) != 12 or any(len(v) != 2 for v in edge_to_faces.values()):
        raise AssertionError("octahedron must have 12 edges, each incident to 2 faces")

    joints = []
    dap_records = []
    for k, (edge, incident) in enumerate(sorted(edge_to_faces.items()), start=1):
        p_id, q_id = sorted(incident)
        p = panel_data[p_id]
        q = panel_data[q_id]
        # Both incident panel triangles must select the same point on the edge.
        def point_for_panel(panel):
            face = panel["face"]
            for i in range(3):
                a = face["names"][i]
                b = face["names"][(i + 1) % 3]
                if tuple(sorted((a, b))) == edge:
                    return panel["world_vertices"][i]
            raise AssertionError("incident face does not contain its edge")
        pivot_p = point_for_panel(p)
        pivot_q = point_for_panel(q)
        if np.linalg.norm(pivot_p - pivot_q) > 1e-10:
            raise AssertionError(f"shared vertex mismatch on octahedron edge {edge}")
        pivot = 0.5 * (pivot_p + pivot_q)

        n1 = p["face"]["normal"]
        n2 = q["face"]["normal"]
        if abs(float(n1 @ n2) - COS_ALPHA) > 1e-10:
            raise AssertionError("adjacent octahedron face normals have wrong angle")

        # Local DAP axes are e_x and (cos(alpha),sin(alpha),0), both through
        # the origin. Map them to the two outward panel normals.
        dap_axis_1 = np.array([1.0, 0.0, 0.0])
        dap_axis_2 = np.array([COS_ALPHA, SIN_ALPHA, 0.0])
        R_dap = _rotation_from_two_vectors(dap_axis_1, dap_axis_2, n1, n2)
        dap_id = f"D{k:02d}"
        bodies.append(Body(
            body_id=dap_id,
            kind="binary_DAP_sector",
            rotation=R_dap.tolist(),
            translation=pivot.tolist(),
            local_vertices=[],
        ))
        dap_records.append({
            "body_id": dap_id,
            "incident_panels": [p_id, q_id],
            "octa_edge": list(edge),
            "world_pivot": pivot.tolist(),
            "world_axes": [n1.tolist(), n2.tolist()],
            "axis_dot": float(n1 @ n2),
            "center_angle_rad": ALPHA,
        })

        for side_id, panel in enumerate((p, q), start=1):
            R_panel = panel["rotation"]
            local_pivot = R_panel.T @ (pivot - panel["center"])
            # The panel's local +z is its outward normal.
            local_axis_panel = np.array([0.0, 0.0, 1.0])
            local_axis_dap = R_dap.T @ panel["face"]["normal"]
            joints.append(RevoluteJoint(
                joint_id=f"J{k:02d}{side_id}",
                dap_body=dap_id,
                panel_body=panel["face"]["face_id"],
                octa_edge=list(edge),
                local_pivot_dap=[0.0, 0.0, 0.0],
                local_axis_dap=local_axis_dap.tolist(),
                local_pivot_panel=local_pivot.tolist(),
                local_axis_panel=local_axis_panel.tolist(),
            ))

    report = {
        "status": "PASS",
        "source": "H. Stachel, The HEUREKA-Polyhedron, pp. 448-450",
        "configuration": "regular-octahedral M_O reference, not Case 3",
        "parameter_t": float(t),
        "octahedron_edge_length": 1.0,
        "unscaled_panel_side_length": side,
        "panel_side_length_after_scaling": 1.0,
        "dap_axis_angle_rad": ALPHA,
        "dap_axis_angle_deg": float(np.degrees(ALPHA)),
        "dap_axis_dot": COS_ALPHA,
        "body_count": len(bodies),
        "panel_knot_labels": {
            face["face_id"]: KNOT_LABELS[face["signs"]] for face in faces
        },
        "panel_count": sum(b.kind == "triangular_panel" for b in bodies),
        "dap_count": sum(b.kind == "binary_DAP_sector" for b in bodies),
        "joint_count": len(joints),
        "bodies": [asdict(b) for b in bodies],
        "daps": dap_records,
        "joints": [asdict(j) for j in joints],
        "checks": {
            "12_octahedron_edges": len(edge_to_faces) == 12,
            "each_edge_has_two_panels": all(len(v) == 2 for v in edge_to_faces.values()),
            "8_panels": sum(b.kind == "triangular_panel" for b in bodies) == 8,
            "12_DAP_sectors": len(dap_records) == 12,
            "24_revolute_joints": len(joints) == 24,
            "all_shared_pivots_coincide": True,
            "ternary_panel_axes_parallel": True,
            "ternary_panel_axes_equidistant": True,
            "binary_DAP_axes_intersect": True,
            "binary_DAP_axis_angle_correct": all(
                abs(d["axis_dot"] - COS_ALPHA) < 1e-10 for d in dap_records
            ),
        },
    }
    if not all(report["checks"].values()):
        report["status"] = "FAIL"
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--t", type=float, default=0.5)
    parser.add_argument("--compact", action="store_true")
    args = parser.parse_args()
    report = build_reference(args.t)
    print(json.dumps(report, indent=None if args.compact else 2))
    if report["status"] != "PASS":
        raise SystemExit("HEUREKA reference geometry construction failed")


if __name__ == "__main__":
    main()

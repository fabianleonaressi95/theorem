"""Boundary-driven harmonic displacement lift of the complete 64-TG vertex set.

The 12 cuboctahedral FCC vertices are driven by the independently audited
Gray Jitterbug path. The other 51 vertices receive the unique graph-harmonic
extension of those displacements using the 240 FCC edges. Every stored vertex
is mapped; all 64 tetrahedra plus auxiliary tetrahedral subdivisions of the
14 octahedra and 24 square pyramids are checked for orientation.

This is a candidate projection/deformation, not a claim that the 240 FCC
edges are Jitterbug rods or that the map is an isometric/physical mechanism.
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
)

DATA = ROOT / "data" / "64tg_fcc_coordinates.json"


def sqdist(a, b):
    return sum((int(a[k]) - int(b[k])) ** 2 for k in range(3))


def _tet_det(points):
    p = np.asarray(points, dtype=float)
    return float(np.linalg.det(np.column_stack((p[1]-p[0], p[2]-p[0], p[3]-p[0]))))


def _simplex_audit_set(data, index):
    """64 stored tetrahedra + 4-tet splits of each octahedron + 2-tet splits of each pyramid."""
    simplices = []
    for k, tet in enumerate(data["tetrahedra"]):
        simplices.append((f"tetrahedron:{k}", [index[tuple(p)] for p in tet]))

    for k, octa in enumerate(data["octahedra"]):
        verts = [tuple(p) for p in octa["vertices_n"]]
        opposite = max(
            ((a, b) for a in range(6) for b in range(a+1, 6)),
            key=lambda ab: sqdist(verts[ab[0]], verts[ab[1]])
        )
        u, v = opposite
        ring = [i for i in range(6) if i not in opposite]
        adjacency = {i: [j for j in ring if sqdist(verts[i], verts[j]) == 2] for i in ring}
        start = min(ring, key=lambda i: verts[i])
        nxt = min(adjacency[start], key=lambda i: verts[i])
        cycle = [start, nxt]
        while len(cycle) < 4:
            candidates = [j for j in adjacency[cycle[-1]] if j != cycle[-2] and j != start]
            cycle.append(candidates[0])
        if start not in adjacency[cycle[-1]]:
            raise AssertionError("octahedron equator is not a four-cycle")
        for j in range(4):
            tet = [verts[u], verts[v], verts[cycle[j]], verts[cycle[(j+1) % 4]]]
            simplices.append((f"octahedron:{k}:sector:{j}", [index[tuple(p)] for p in tet]))

    for k, pyramid in enumerate(data["square_pyramids"]):
        base = [tuple(p) for p in pyramid["base_n"]]
        diagonal = max(
            ((a, b) for a in range(4) for b in range(a+1, 4)),
            key=lambda ab: sqdist(base[ab[0]], base[ab[1]])
        )
        u, v = diagonal
        other = [j for j in range(4) if j not in diagonal]
        apex = tuple(pyramid["apex_n"])
        for j, q in enumerate(other):
            tet = [apex, base[u], base[v], base[q]]
            simplices.append((f"square_pyramid:{k}:half:{j}", [index[tuple(p)] for p in tet]))
    return simplices


def _build_extension(data):
    vertices_n = [tuple(p) for p in data["vertices_n"]]
    index = {p: i for i, p in enumerate(vertices_n)}
    X = np.asarray(vertices_n, dtype=float) / (2.0 * np.sqrt(2.0))
    anchors = [index[tuple(p)] for p in data["cuboctahedron_vertices_n"]]
    interior = [i for i in range(len(X)) if i not in set(anchors)]
    L = np.zeros((len(X), len(X)), dtype=float)
    edge_ids = []
    for p, q in data["edges"]:
        i, j = index[tuple(p)], index[tuple(q)]
        edge_ids.append((i, j))
        L[i, i] += 1.0
        L[j, j] += 1.0
        L[i, j] -= 1.0
        L[j, i] -= 1.0
    Lii = L[np.ix_(interior, interior)]
    Lia = L[np.ix_(interior, anchors)]
    # For every coordinate, L_II u_I + L_IA u_A = 0.
    extension = -np.linalg.solve(Lii, Lia)

    V0 = cuboctahedron()
    anchor_reference = X[anchors]
    distances = np.linalg.norm(anchor_reference[:, None, :] - V0[None, :, :], axis=2)
    assignment = np.argmin(distances, axis=1)
    if len(set(int(i) for i in assignment)) != 12:
        raise AssertionError("cuboctahedral anchor matching is not bijective")
    if float(np.max(np.min(distances, axis=1))) > 1e-10:
        raise AssertionError("FCC cuboctahedron is not congruent to Gray reference pose")
    # Map each stored anchor index to its matching Gray vertex index.
    anchor_to_gray = {anchors[i]: int(assignment[i]) for i in range(12)}

    simplices = _simplex_audit_set(data, index)
    base_dets = []
    for _, ids in simplices:
        det = _tet_det(X[ids])
        if abs(det) < 1e-12:
            raise AssertionError("degenerate reference simplex in the audit subdivision")
        base_dets.append(det)
    return X, anchors, interior, edge_ids, extension, anchor_to_gray, simplices, np.asarray(base_dets)


def audit(ds=0.03):
    data = json.loads(DATA.read_text(encoding="utf-8"))
    (X, anchors, interior, edge_ids, extension, anchor_to_gray,
     simplices, base_dets) = _build_extension(data)

    V0 = cuboctahedron()
    T = tetrahedral_group()
    A, Qs = orbit_data(V0, T)
    path = jitterbug_path(V0, A, Qs, ds=ds)
    W = configs(path, A)
    if W.shape[1:] != (12, 3):
        raise AssertionError("Gray path did not return twelve 3D joints")

    frames = []
    min_ratio_global = float("inf")
    first_bad = None
    max_harmonic_residual = 0.0
    min_edge_ratio_global = float("inf")
    max_edge_ratio_global = 0.0
    initial_identity_error = None
    for frame_index, joints in enumerate(W):
        displacement_anchor = np.zeros((len(X), 3), dtype=float)
        for vertex_id, gray_id in anchor_to_gray.items():
            displacement_anchor[vertex_id] = joints[gray_id] - X[vertex_id]
        displacement = displacement_anchor.copy()
        displacement[interior] = extension @ displacement_anchor[anchors]
        positions = X + displacement
        if frame_index == 0:
            initial_identity_error = float(np.max(np.linalg.norm(positions - X, axis=1)))

        harmonic_residual = L_residual = None
        # Reconstruct L u on the interior directly, avoiding a hidden solver residual.
        # The extension equation is checked in the same graph metric used to build it.
        # (The sparse graph is small: 63 vertices.)
        # Build once per frame for transparent residual reporting.
        # This is intentionally a graph-harmonic displacement, not a spring-force solve.
        # L is reconstructed from the stored edge list.
        # noqa: keep calculation explicit for reproducibility.
        #
        # A graph Laplacian residual is invariant under the coordinate component.
        # It is evaluated below after assembling the per-frame displacement.
        L = np.zeros((len(X), len(X)), dtype=float)
        for i, j in edge_ids:
            L[i, i] += 1.0; L[j, j] += 1.0
            L[i, j] -= 1.0; L[j, i] -= 1.0
        harmonic_residual = float(np.linalg.norm((L @ displacement)[interior]))
        max_harmonic_residual = max(max_harmonic_residual, harmonic_residual)

        ratios = []
        min_sigma = float("inf")
        for simplex_index, (_, ids) in enumerate(simplices):
            p = positions[ids]
            det = _tet_det(p)
            ratio = det / base_dets[simplex_index]
            ratios.append(ratio)
            Xmat = np.column_stack((X[ids[1]]-X[ids[0]], X[ids[2]]-X[ids[0]], X[ids[3]]-X[ids[0]]))
            Ymat = np.column_stack((p[1]-p[0], p[2]-p[0], p[3]-p[0]))
            singular = np.linalg.svd(Ymat @ np.linalg.inv(Xmat), compute_uv=False)
            min_sigma = min(min_sigma, float(singular[-1]))

        edge_ratios = [
            float(np.linalg.norm(positions[i]-positions[j]) /
                  np.linalg.norm(X[i]-X[j]))
            for i, j in edge_ids
        ]
        min_ratio = float(min(ratios))
        min_ratio_global = min(min_ratio_global, min_ratio)
        min_edge_ratio_global = min(min_edge_ratio_global, min(edge_ratios))
        max_edge_ratio_global = max(max_edge_ratio_global, max(edge_ratios))
        if first_bad is None and min_ratio <= 1e-8:
            first_bad = frame_index
        arc = float(np.sum(np.linalg.norm(np.diff(path[:frame_index+1], axis=0), axis=1)))
        total_arc = float(np.sum(np.linalg.norm(np.diff(path, axis=0), axis=1)))
        frames.append({
            "frame": frame_index,
            "normalized_pseudo_arclength": 0.0 if total_arc == 0 else arc / total_arc,
            "min_oriented_simplex_volume_ratio": min_ratio,
            "min_deformation_singular_value": min_sigma,
            "min_fcc_edge_length_ratio": min(edge_ratios),
            "max_fcc_edge_length_ratio": max(edge_ratios),
            "max_anchor_displacement": float(np.max(np.linalg.norm(displacement[anchors], axis=1))),
            "max_interior_displacement": float(np.max(np.linalg.norm(displacement[interior], axis=1))),
            "graph_harmonic_residual": harmonic_residual,
        })

    status = "ORIENTATION_PRESERVED_ON_SAMPLED_PATH" if first_bad is None else "CELL_DEGENERATION_OR_FOLD_DETECTED"
    return {
        "status": status,
        "map": "F_t(x_i)=x_i+u_i(t), with u_A(t)=Gray_Jitterbug_joint_positions(t)-x_A and L_II u_I=-L_IA u_A",
        "model_class": "boundary-driven graph-harmonic displacement extension; candidate projection/deformation",
        "source_data": "data/64tg_fcc_coordinates.json; 63 vertices, 240 FCC edges, 64 tetrahedra, 14 octahedra, 24 square pyramids",
        "target_motion": "audits/jitterbug_gray_kinematics.py; standard cuboctahedron-to-icosahedron-to-octahedron Gray path",
        "counts": {
            "vertices_mapped": int(len(X)),
            "driven_cuboctahedron_vertices": int(len(anchors)),
            "harmonically_extended_vertices": int(len(interior)),
            "fcc_edges_used_for_extension": int(len(edge_ids)),
            "stored_tetrahedra_checked": 64,
            "octahedra_checked": 14,
            "square_pyramids_checked": 24,
            "auxiliary_tetrahedra_for_orientation_check": int(len(simplices)-64),
            "total_orientation_test_simplices": int(len(simplices)),
            "jitterbug_path_frames": int(len(W)),
        },
        "boundary_match_max_error": float(np.max(np.min(
            np.linalg.norm(X[anchors, None, :] - V0[None, :, :], axis=2), axis=1))),
        "initial_identity_error": initial_identity_error,
        "max_graph_harmonic_residual": max_harmonic_residual,
        "min_oriented_simplex_volume_ratio_over_path": min_ratio_global,
        "first_degenerate_or_flipped_frame": first_bad,
        "min_fcc_edge_length_ratio_over_path": min_edge_ratio_global,
        "max_fcc_edge_length_ratio_over_path": max_edge_ratio_global,
        "frames": frames,
        "epistemic_status": {
            "12-point_reference_congruence": "EXACT_FROM_INTEGER_COORDINATES",
            "63-vertex_extension": "DEFINED_BY_EXPLICIT_GRAPH_HARMONIC_RULE",
            "local_orientation": "NUMERICALLY_AUDITED_ON_SAMPLED_GRAY_PATH",
            "isometric_embedding": "NOT_CLAIMED; FCC edges are not Jitterbug rods",
            "physical_elasticity": "NOT_CLAIMED; graph Laplacian is a kinematic extension rule",
            "global_non_self_intersection": "NOT_TESTED",
            "Stachel_M_T_identification": "NOT_ASSUMED; M_T is a separate tetrahedral branch",
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ds", type=float, default=0.03)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()
    report = audit(ds=args.ds)
    rendered = json.dumps(report, indent=2)
    if args.output:
        args.output.write_text(rendered + "\\n", encoding="utf-8")
    print(rendered)
    print("Map status:", report["status"])
    if report["counts"]["vertices_mapped"] != 63:
        raise SystemExit("not all 64-TG vertices were mapped")


if __name__ == "__main__":
    main()

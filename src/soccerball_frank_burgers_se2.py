"""SE(2) Frank--Burgers adapter on the inflated soccer-ball dual mesh.

The SO(2) factor is the discrete Levi-Civita link from PR #1476.
The translation factor is Burgers only when supplied as a T097
structured-gradient mismatch integral in the target link frame.
"""
from __future__ import annotations
from collections import defaultdict
import json
import numpy as np
from src.soccerball_discrete_cartan_development import (
    _mesh, _triangle_geometry, _link_transport, _ordered_triangle_cycle, _corner_angle,
)

def se2_compose(g2, g1):
    """Return g2*g1 for (R,b): x -> R x + b."""
    R2, b2 = g2
    R1, b1 = g1
    R2, b2, R1, b1 = (np.asarray(x, dtype=float) for x in (R2, b2, R1, b1))
    if R2.shape != (2, 2) or R1.shape != (2, 2) or b2.shape != (2,) or b1.shape != (2,):
        raise ValueError("SE(2) elements must have shapes (2,2) and (2,)")
    return R2 @ R1, b2 + R2 @ b1

def se2_inverse(g):
    R, b = g
    R, b = np.asarray(R, dtype=float), np.asarray(b, dtype=float)
    return R.T, -R.T @ b

def _rotation_angle(R):
    return float(np.arctan2(R[1, 0] - R[0, 1], R[0, 0] + R[1, 1]))

def frank_burgers_report(q=1.0, bulge_fraction=0.08, mismatch_links=None):
    """Build ordered dual-loop SE(2) holonomies.

    mismatch_links maps directed (face_i, face_j) keys to the integrated
    T097 mismatch vector in the destination face frame. None means a
    zero-mismatch null control, not measured Burgers data.
    """
    points, triangles = _mesh(q, bulge_fraction)
    normals, frames, centroids = _triangle_geometry(points, triangles)
"""T092/T094/T097 SE(2) adapter for the inflated soccer-ball dual mesh.

SO(2) factors are audited Levi-Civita transports. Translation factors are
accepted only as independent T097 structured-gradient mismatch integrals.
Centroid-developed solder displacement is never substituted for Burgers.
"""
from __future__ import annotations
from collections import defaultdict
import numpy as np
from src.soccerball_discrete_cartan_development import (
    _mesh, _triangle_geometry, _link_transport, _ordered_triangle_cycle,
)

def _log_translation(theta, t):
    t = np.asarray(t, dtype=float)
    if t.shape != (2,) or not np.isfinite(t).all():
        raise ValueError("group translation must be a finite 2-vector")
    if abs(theta) < 1e-8:
        J = np.array([[0., -1.], [1., 0.]])
        V = np.eye(2) + 0.5 * theta * J
    else:
        a, b = np.sin(theta)/theta, (1.-np.cos(theta))/theta
        V = np.array([[a, -b], [b, a]])
    return np.linalg.solve(V, t)

def _prepare_mismatch(data):
    out = {}
    for key, value in (data or {}).items():
        try:
            f, g = (int(x) for x in key.split(":"))
        except Exception as exc:
            raise ValueError(f"invalid dual-edge key {key!r}; expected f:g") from exc
        b = np.asarray(value, dtype=float)
        if f >= g or b.shape != (2,) or not np.isfinite(b).all():
            raise ValueError("mismatch keys require f<g and finite 2-vector values")
        out[(f, g)] = b
    return out

def soccerball_frank_burgers_se2_report(q=1.0, bulge_fraction=0.08,
                                        mismatch_edge_integrals=None):
    """Compose LC rotations with independent T097 mismatch integrals.

    A supplied b_(f->g) is expressed in target chart g. Reverse links are
    exact SE(2) inverses: (U,b)^-1=(U.T,-U.T b).
    """
    points, triangles = _mesh(q, bulge_fraction)
    normals, frames, _ = _triangle_geometry(points, triangles)
    edge_to_triangles, vertex_to_triangles = defaultdict(list), defaultdict(list)
    for tid, tri in enumerate(triangles):
        for v in tri:
            vertex_to_triangles[v].append(tid)
        for k in range(3):
            edge_to_triangles[tuple(sorted((tri[k], tri[(k + 1) % 3])))].append(tid)

    rotations = {}
    for edge, adjacent in edge_to_triangles.items():
        if len(adjacent) == 2:
            f, g = adjacent
            U, _ = _link_transport(f, g, edge, normals, frames, points)
            rotations[(f, g)], rotations[(g, f)] = U, U.T

    translations = {}
    supplied = mismatch_links is not None
    if mismatch_links is not None:
        for key, value in mismatch_links.items():
            f, g = tuple(key)
            b = np.asarray(value, dtype=float)
            if b.shape != (2,) or not np.isfinite(b).all():
                raise ValueError("each mismatch link must be a finite 2-vector")
            if (f, g) not in rotations:
                raise ValueError(f"mismatch link {(f, g)} is not an adjacent dual link")
            translations[(f, g)] = b
            U = rotations[(f, g)]
            translations[(g, f)] = -U.T @ b

    mismatch_cochain_complete = supplied and len(translations) == len(rotations)
    loops, max_rotation_error, max_defect_error = [], 0.0, 0.0
    burgers_norms, solder_norms = [], []
    for vertex, incident in sorted(vertex_to_triangles.items()):
        cycle = _ordered_triangle_cycle(vertex, incident, edge_to_triangles)
        H_R, H_b = np.eye(2), np.zeros(2)
        solder, developed_rotation = np.zeros(2), np.eye(2)
        for k, f in enumerate(cycle):
            g = cycle[(k + 1) % len(cycle)]
            U = rotations[(f, g)]
            b = translations.get((f, g), np.zeros(2))
            H_R, H_b = se2_compose((U, b), (H_R, H_b))
            step_f = frames[f][:, :2].T @ (centroids[g] - centroids[f])
            solder += developed_rotation.T @ step_f
            developed_rotation = U @ developed_rotation

        defect = 2.0 * np.pi - sum(_corner_angle(points, triangles[t], vertex) for t in incident)
        angle = _rotation_angle(H_R)
        angle_error = min(abs(np.angle(np.exp(1j * (angle-defect)))),
                          abs(np.angle(np.exp(1j * (angle+defect)))))
        max_rotation_error = max(max_rotation_error, float(np.linalg.norm(H_R.T @ H_R - np.eye(2))))
        max_defect_error = max(max_defect_error, float(angle_error))
        burgers_norms.append(float(np.linalg.norm(H_b)))
        solder_norms.append(float(np.linalg.norm(solder)))
        loops.append({
            "vertex_id": int(vertex), "dual_cycle": [int(x) for x in cycle],
            "regge_defect_radians": float(defect),
            "frank_holonomy_angle_radians": angle,
            "frank_matches_regge_up_to_orientation": float(angle_error),
            "se2_holonomy_rotation": H_R.tolist(),
            "se2_holonomy_translation": H_b.tolist(),
            "translation_is_t097_burgers": bool(mismatch_cochain_complete),
            "solder_development_separate": solder.tolist(),
            "solder_development_is_not_burgers": True,
        })

    return {
        "status": "NUMERIC_SE2_DUAL_LOOP_AUDIT",
        "mesh": {"vertices": len(points), "triangles": len(triangles), "dual_links": len(rotations)//2},
        "convention": {
            "group_law": "(R2,b2)(R1,b1)=(R2 R1,b2+R2 b1)",
            "link_map": "source tangent coordinates to destination tangent coordinates",
            "mismatch_frame": "destination tangent frame",
            "translation_input": "T097 structured-gradient mismatch integral",
        },
        "kinematic_mismatch_supplied": bool(supplied),
        "mismatch_cochain_complete_on_all_directed_dual_links": bool(mismatch_cochain_complete),
        "classification": ("NUMERIC Frank/Regge holonomy plus supplied T097 mismatch closure"
                           if mismatch_cochain_complete else
                           ("NUMERIC Frank/Regge holonomy; partial mismatch test only, not a complete Burgers loop cochain"
                            if supplied else
                            "NUMERIC Frank/Regge holonomy; Burgers channel OPEN; zero-mismatch null control only")),
        "diagnostics": {
            "loop_count": len(loops),
            "max_rotation_orthogonality_error": max_rotation_error,
            "max_frank_vs_regge_angle_error_up_to_orientation": max_defect_error,
            "max_burgers_translation_norm": max(burgers_norms),
            "mean_burgers_translation_norm": float(np.mean(burgers_norms)),
            "max_separately_developed_solder_norm": max(solder_norms),
        },
        "loops": loops,
        "epistemic_limits": [
            "Frank channel is SO(2) Levi-Civita/Regge holonomy from PR #1476.",
            "Burgers is computed only from an explicitly supplied T097 mismatch cochain.",
            "Without exported kinematic G_h and D_h from the same material configuration, the ball has no measured Burgers data.",
            "Solder-centroid development is not the T097 mismatch integral and is never relabelled Burgers.",
            "The prescribed Morandotti two-core fixture is a convention benchmark, not an observation of this ball.",
        ],
    }

if __name__ == "__main__":
    print(json.dumps(frank_burgers_report(), indent=2, sort_keys=True))
            edge_to_triangles[tuple(sorted((tri[k], tri[(k+1)%3])))].append(tid)
    mismatch = _prepare_mismatch(mismatch_edge_integrals)
    links = {}
    valid_dual_edges = set()
    for edge, adjacent in edge_to_triangles.items():
        if len(adjacent) != 2:
            continue
        f, g = sorted(adjacent)
        valid_dual_edges.add((f, g))
        U, _ = _link_transport(f, g, edge, normals, frames, points)
        b = mismatch.get((f, g), np.zeros(2))
        links[(f, g)] = (U, b)
        links[(g, f)] = (U.T, -U.T @ b)
    unknown = sorted(set(mismatch) - valid_dual_edges)
    if unknown:
        raise ValueError(f"mismatch supplied on non-adjacent dual faces: {unknown}")
    loops = []
    for vertex, incident in sorted(vertex_to_triangles.items()):
        cycle = _ordered_triangle_cycle(vertex, incident, edge_to_triangles)
        R, t = np.eye(2), np.zeros(2)
        for f, g in zip(cycle, cycle[1:] + cycle[:1]):
            U, b = links[(f, g)]
            t, R = b + U @ t, U @ R
        theta = float(np.arctan2(R[1, 0], R[0, 0]))
        log_q = _log_translation(theta, t)
        loops.append({
            "vertex_id": int(vertex), "dual_cycle": [int(x) for x in cycle],
            "group_rotation": R.tolist(), "group_translation": t.tolist(),
            "log_rotation_theta": theta, "log_translation_q": log_q.tolist(),
            "T093_frank_component": -theta,
            "T093_burgers_component": (-log_q).tolist(),
            "translation_source": "independent T097 mismatch edge cochain",
            "centroid_development_used_as_burgers": False,
        })
    return {
        "status": "NUMERIC_SE2_COMPOSITION_WITH_EXPLICIT_MISMATCH_INPUT",
        "mesh": {"vertices": len(points), "triangles": len(triangles),
                 "dual_links": len(links)//2},
        "rotation": "discrete Levi-Civita SO(2); not automatically T097 gradient polar winding",
        "translation": "independent T097 structured-gradient mismatch integrals",
        "input_mismatch_edge_count": len(mismatch), "vertex_loop_count": len(loops),
        "loops": loops,
        "epistemic_limits": [
            "Empty mismatch is a null control, not a measured Burgers field.",
            "Group composition is exact; numerical loop values are finite-mesh computations.",
            "T093 conversion uses t=V(theta)q before applying (Frank,Burgers)=(-theta,-q).",
            "The physical ball does not yet export independently extracted G_h and D_h; measured charges remain OPEN.",
            "Centroid-developed solder displacement is not relabelled Burgers or torsion.",
        ],
    }

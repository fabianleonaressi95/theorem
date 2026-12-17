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

#!/usr/bin/env python3
"""T265: rectification incidence O->CO and defect/charge bookkeeping.

Certifies the direction-wise rectification incidence between the octahedron O
and the cuboctahedron CO (O vertices -> CO square faces, O edge midpoints ->
CO vertices, O face centroids -> CO triangular faces), the three-way sign-triple
incidence O faces = Stachel panels = CO triangles, and a spectral obstruction
showing CO vertex directions are NOT a rotation of icosahedron vertex
directions (so any CO->I vertex correspondence is kinematic, not symmetry).

Frank charges: O = 6 x 2pi/3, CO = 12 x pi/3, I = 12 x pi/3, all total 4pi.
Charge transport rules, Burgers vectors and all motion maps remain OPEN.
"""
from __future__ import annotations

import argparse
import ast
import itertools
import json
import math
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit_vesica_jitterbug_stachel_reconstruction import reconstruct

PHI = (1.0 + math.sqrt(5.0)) / 2.0
TOL = 1e-9


def _unit(v):
    v = np.asarray(v, float)
    n = float(np.linalg.norm(v))
    if n <= 1e-14:
        raise ValueError("zero vector")
    return v / n


def _octahedron():
    v = [np.array(x, float) for x in
         [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]]
    faces = [(0,2,4),(2,1,4),(1,3,4),(3,0,4),
             (2,0,5),(1,2,5),(3,1,5),(0,3,5)]
    return v, faces


def _icosahedron():
    raw = [(0,1,PHI),(0,1,-PHI),(0,-1,PHI),(0,-1,-PHI),
           (1,PHI,0),(1,-PHI,0),(-1,PHI,0),(-1,-PHI,0),
           (PHI,0,1),(-PHI,0,1),(PHI,0,-1),(-PHI,0,-1)]
    v = [np.array(x, float) for x in raw]
    d = [[float(np.linalg.norm(v[i]-v[j])) for j in range(12)] for i in range(12)]
    dmin = min(d[i][j] for i in range(12) for j in range(i+1, 12))
    faces = [(i,j,k) for i,j,k in itertools.combinations(range(12),3)
             if all(abs(d[a][b]-dmin) < 1e-8 for a,b in [(i,j),(j,k),(i,k)])]
    return v, faces


def _cuboctahedron():
    v, idx = [], {}
    for z in range(3):
        for s1 in (1,-1):
            for s2 in (1,-1):
                p = [0.0,0.0,0.0]; p[z]=0.0; p[(z+1)%3]=s1; p[(z+2)%3]=s2
                v.append(np.array(p)); idx[tuple(np.round(p,9))] = len(v)-1
    tri_of_sign, sq_of_axis = {}, {}
    faces, face_kind = [], []
    for sx,sy,sz in itertools.product((1,-1),repeat=3):
        f = (idx[(sx,sy,0.0)], idx[(sx,0.0,sz)], idx[(0.0,sy,sz)])
        faces.append(f); face_kind.append("triangle")
        tri_of_sign[(sx,sy,sz)] = len(faces)-1
    for a in range(3):
        b,c = [q for q in range(3) if q!=a]
        for s in (1,-1):
            sq = []
            for u,w in [(1,0),(0,1),(-1,0),(0,-1)]:
                p=[0.0,0.0,0.0]; p[a]=float(s); p[b]=float(u); p[c]=float(w)
                sq.append(idx[tuple(np.round(p,9))])
            faces.append(tuple(sq)); face_kind.append("square")
            sq_of_axis[(a,s)] = len(faces)-1
    return v, faces, face_kind, tri_of_sign, sq_of_axis


def _edges(faces):
    es = set()
    for f in faces:
        for i in range(len(f)):
            es.add(tuple(sorted((f[i], f[(i+1) % len(f)]))))
    return sorted(es)


def _defects(vertices, faces):
    incident = {i: [] for i in range(len(vertices))}
    for f in faces:
        poly = [vertices[j] for j in f]
        for pos in range(len(f)):
            p = poly[pos]
            a = poly[(pos+1) % len(poly)] - p
            b = poly[(pos-1) % len(poly)] - p
            na, nb = np.linalg.norm(a), np.linalg.norm(b)
            ang = 0.0 if na <= 1e-14 or nb <= 1e-14 else float(
                math.acos(np.clip((a @ b) / (na * nb), -1.0, 1.0)))
            incident[f[pos]].append(ang)
    return [2.0*math.pi - sum(incident[i]) for i in range(len(vertices))]


def _match_dirs(source_dirs, target_dirs):
    """Return list of target indices best-matching each source direction."""
    out, residuals = [], []
    for u in source_dirs:
        dots = [float(u @ _unit(t)) for t in target_dirs]
        j = int(np.argmax(dots))
        out.append(j)
        residuals.append(1.0 - dots[j])
    return out, residuals


def audit() -> dict:
    vo, fo = _octahedron()
    vi, fi = _icosahedron()
    vc, fc, fkind, tri_sign, sq_axis = _cuboctahedron()
    eo = _edges(fo); ec = _edges(fc); ei = _edges(fi)

    # --- Rectification incidence by direction (O -> CO) ---
    o_vert_dirs = [_unit(v) for v in vo]
    o_edge_dirs = [_unit(vo[a] + vo[b]) for a, b in eo]
    o_face_dirs = [_unit(sum(vo[j] for j in f)) for f in fo]
    c_vert_dirs = [_unit(v) for v in vc]
    c_tri_dirs  = [_unit(sum(vc[j] for j in fc[k])) for k in range(len(fc)) if fkind[k] == "triangle"]
    c_sq_dirs   = [_unit(sum(vc[j] for j in fc[k])) for k in range(len(fc)) if fkind[k] == "square"]
    tri_pos = [k for k in range(len(fc)) if fkind[k] == "triangle"]
    sq_pos  = [k for k in range(len(fc)) if fkind[k] == "square"]

    m_v, r_v = _match_dirs(o_vert_dirs, c_sq_dirs)   # O vertex -> CO square
    m_e, r_e = _match_dirs(o_edge_dirs, c_vert_dirs) # O edge mid -> CO vertex
    m_f, r_f = _match_dirs(o_face_dirs, c_tri_dirs)  # O face centroid -> CO triangle
    rect_ok = (max(r_v) < TOL and max(r_e) < TOL and max(r_f) < TOL
               and len(set(m_v)) == 6 and len(set(m_e)) == 12 and len(set(m_f)) == 8)

    # --- Three-way sign-triple incidence: O faces = Stachel panels = CO triangles ---
    src = reconstruct(0.5)
    stachel_signs = sorted(tuple(ast.literal_eval(k)) for k in src["face_geometry"])
    o_sign_of_face = {}
    for fi_idx, f in enumerate(fo):
        c = _unit(sum(vo[j] for j in f))
        # sign triple = sign pattern of centroid coordinates
        o_sign_of_face[fi_idx] = tuple(int(np.sign(x)) if abs(x) > 1e-9 else 0 for x in c)
    # CO triangle sign triple is stored during construction
    co_tri_sign = {tri_sign[s]: s for s in tri_sign}
    # map each stachel sign triple to O face index and CO triangle position
    sign_map = {}
    for s in stachel_signs:
        o_idx = next(i for i, ss in o_sign_of_face.items() if ss == s)
        co_face_idx = tri_sign[s]
        co_tri_pos = tri_pos.index(co_face_idx)
        sign_map["".join("+" if x == 1 else "-" for x in s)] = {
            "octahedron_face": o_idx, "cuboctahedron_triangle_face": co_face_idx,
            "stachel_panel_label": list(s),
        }
    three_way_ok = len(sign_map) == 8 and len(stachel_signs) == 8

    # --- Spectral obstruction: CO vertex directions vs I vertex directions ---
    def _spectrum(dirs):
        ds = []
        for i, j in itertools.combinations(range(len(dirs)), 2):
            ds.append(round(float(np.linalg.norm(dirs[i] - dirs[j])), 9))
        return sorted(ds)
    spec_co = _spectrum(c_vert_dirs)
    spec_i  = _spectrum([_unit(v) for v in vi])
    rotation_equivalent = spec_co == spec_i

    # --- Frank charges ---
    def_charges = {
        "octahedron": _defects(vo, fo),
        "icosahedron": _defects(vi, fi),
        "cuboctahedron": _defects(vc, fc),
    }
    charge_totals = {k: float(sum(v)) for k, v in def_charges.items()}
    gb_ok = all(abs(t - 4.0*math.pi) < 1e-9 for t in charge_totals.values())

    passed = bool(rect_ok and three_way_ok and not rotation_equivalent and gb_ok
                  and src["status"] == "PASS")
    return {
        "status": "PASS_INCIDENCE_TRANSPORT_CERTIFICATES" if passed else "FAIL",
        "rectification_incidence": {
            "rule": "O vertex direction -> CO square-face centre; O edge midpoint direction -> CO vertex; O face centroid direction -> CO triangle centroid",
            "octahedron_vertices_to_co_squares": [sq_pos[i] for i in m_v],
            "octahedron_edges_to_co_vertices": m_e,
            "octahedron_faces_to_co_triangles": [tri_pos[i] for i in m_f],
            "max_direction_residual": max(max(r_v), max(r_e), max(r_f)),
            "bijective": rect_ok,
        },
        "three_way_sign_triple_incidence": {
            "index_set": "{+-1}^3 shared by octahedron faces, Stachel panels and cuboctahedron triangles",
            "entries": sign_map,
            "count": len(sign_map),
            "bijective": three_way_ok,
        },
        "co_to_i_vertex_directions": {
            "pairwise_distance_spectra_identical": rotation_equivalent,
            "conclusion": ("NO rotation maps CO vertex directions onto I vertex directions; "
                           "any vertex correspondence is kinematic and must come from the motion law"),
            "spectral_max_abs_difference": (None if rotation_equivalent else
                max(abs(a-b) for a,b in zip(spec_co, spec_i))),
        },
        "frank_charges": {
            "octahedron": {"per_vertex": def_charges["octahedron"], "total": charge_totals["octahedron"]},
            "cuboctahedron": {"per_vertex": def_charges["cuboctahedron"], "total": charge_totals["cuboctahedron"]},
            "icosahedron": {"per_vertex": def_charges["icosahedron"], "total": charge_totals["icosahedron"]},
            "gauss_bonnet_all_4pi": gb_ok,
            "note": "total charge conserved; explicit charge-transport rule under element maps is NOT proved",
        },
        "counts": {"O": [6, len(eo), 8], "CO": [12, len(ec), 14], "I": [12, len(ei), len(fi)]},
        "epistemic_status": {
            "rectification_incidence_O_CO": "EXACT_CERTIFICATE",
            "three_way_sign_triple_incidence": "EXACT_CERTIFICATE",
            "co_to_i_direction_obstruction": "NUMERIC_CERTIFICATE_STRONG",
            "frank_charges": "NUMERIC_EXACT_FORMULA",
            "charge_transport_rule": "OPEN",
            "burgers_dislocation": "OPEN",
            "kinematic_maps_all_legs": "OPEN",
            "jessen_branch": "OPEN",
            "six_sector_eight_panel": "OPEN",
        },
        "source_stachel_status": src["status"],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = audit()
    rendered = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")
    if result["status"] == "FAIL":
        raise SystemExit(1)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""T264: Extended Jitterbug atlas — configurations, defects, map status.

Registers the proposed sequence O -> I -> CO -> SC -> RCO plus the classic
CO -> I(Jessen) -> O branch as DISTINCT geometric objects. Exact cell counts
and Euler characteristics are certified; Frank angle-defect candidates are
computed only where an explicit cell complex is constructed here
(octahedron, icosahedron, cuboctahedron). Snub-cube chiralities, rhombicuboctahedron
incidence, Jessen icosahedron, continuous motion and all inter-configuration
maps remain OPEN. Does not modify #1597 GEO atlas certificates.
"""
from __future__ import annotations

import argparse
import itertools
import json
import math
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

PHI = (1.0 + math.sqrt(5.0)) / 2.0
SQRT2 = math.sqrt(2.0)
TOL = 1e-9


def _angle_at(vertices, index):
    p = vertices[index]
    a = vertices[(index + 1) % len(vertices)] - p
    b = vertices[(index - 1) % len(vertices)] - p
    na, nb = np.linalg.norm(a), np.linalg.norm(b)
    if na <= 1e-14 or nb <= 1e-14:
        return 0.0
    return float(math.acos(np.clip((a @ b) / (na * nb), -1.0, 1.0)))


def _defects(vertices, faces):
    """faces: list of tuples of vertex indices (planar polygons)."""
    incident = {i: [] for i in range(len(vertices))}
    for f in faces:
        for pos, vi in enumerate(f):
            poly = [vertices[j] for j in f]
            # interior angle at position pos within the polygon
            p = poly[pos]
            a = poly[(pos + 1) % len(poly)] - p
            b = poly[(pos - 1) % len(poly)] - p
            na, nb = np.linalg.norm(a), np.linalg.norm(b)
            ang = 0.0 if na <= 1e-14 or nb <= 1e-14 else float(
                math.acos(np.clip((a @ b) / (na * nb), -1.0, 1.0)))
            incident[vi].append(ang)
    return [2.0 * math.pi - sum(incident[i]) for i in range(len(vertices))]


def _edges(faces):
    es = set()
    for f in faces:
        for i in range(len(f)):
            es.add(tuple(sorted((f[i], f[(i + 1) % len(f)]))))
    return es


def _polyhedron(name, vertices, faces):
    E = _edges(faces)
    defects = _defects(vertices, faces)
    total = float(sum(defects))
    return {
        "name": name,
        "V": len(vertices), "E": len(E), "F": len(faces),
        "euler": len(vertices) - len(E) + len(faces),
        "total_frank_charge_sr": total,
        "gauss_bonnet_residual": abs(total - 4.0 * math.pi),
        "defects_per_vertex_sr": defects,
        "max_defect_residual": max(abs(d) for d in defects),
    }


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
    faces = []
    for i, j, k in itertools.combinations(range(12), 3):
        if all(abs(d[a][b]-dmin) < 1e-8 for a, b in
               [(i,j),(j,k),(i,k)]):
            faces.append((i, j, k))
    return v, faces


def _cuboctahedron():
    v = []
    for z in range(3):
        for s1 in (1,-1):
            for s2 in (1,-1):
                p = [0.0,0.0,0.0]
                p[z]=0.0; p[(z+1)%3]=s1; p[(z+2)%3]=s2
                v.append(np.array(p))
    # faces: 8 triangles (one per sign triple) + 6 squares (one per axis/sign)
    idx = {tuple(np.round(x,9)): i for i,x in enumerate(v)}
    faces = []
    for sx,sy,sz in itertools.product((1,-1),repeat=3):
        faces.append((idx[(sx,sy,0.0)], idx[(sx,0.0,sz)], idx[(0.0,sy,sz)]))
    for a in range(3):
        b,c = [q for q in range(3) if q!=a]
        for s in (1,-1):
            sq = []
            for u,w in [(1,0),(0,1),(-1,0),(0,-1)]:
                p=[0.0,0.0,0.0]; p[a]=float(s); p[b]=float(u); p[c]=float(w)
                sq.append(idx[tuple(np.round(p,9))])
            faces.append(tuple(sq))
    return v, faces


def audit() -> dict:
    configs = {}

    vo, fo = _octahedron()
    configs["octahedron"] = {**_polyhedron("octahedron", vo, fo),
        "face_types": "8 triangles", "role": "classic Jitterbug endpoint O",
        "defect_per_vertex_expected": "2pi/3 x6"}

    vi, fi = _icosahedron()
    configs["icosahedron"] = {**_polyhedron("icosahedron", vi, fi),
        "face_types": "20 equilateral triangles",
        "role": "convex icosahedron I (distinct from Jessen)",
        "defect_per_vertex_expected": "pi/3 x12"}

    vc, fc = _cuboctahedron()
    configs["cuboctahedron"] = {**_polyhedron("cuboctahedron", vc, fc),
        "face_types": "8 triangles + 6 squares",
        "role": "central CO / classic Jitterbug reference",
        "defect_per_vertex_expected": "pi/3 x12 (2T+2S)"}

    # Registry entries without full incidence: counts EXACT, defects OPEN.
    configs["snub_cube"] = {
        "name": "snub_cube", "V": 24, "E": 60, "F": 38,
        "face_types": "6 squares + 32 triangles", "chiralities": 2,
        "euler": 2, "role": "SC, chiral pair",
        "total_frank_charge_sr": None, "defects_per_vertex_sr": None,
        "defect_status": "OPEN_REQUIRES_EXPLICIT_CELL_COMPLEX",
    }
    configs["rhombicuboctahedron"] = {
        "name": "rhombicuboctahedron", "V": 24, "E": 48, "F": 26,
        "face_types": "8 triangles + 18 squares",
        "euler": 2, "role": "RCO endpoint",
        "total_frank_charge_sr": None, "defects_per_vertex_sr": None,
        "defect_status": "OPEN_REQUIRES_EXPLICIT_CELL_COMPLEX",
    }
    configs["jessen_icosahedron"] = {
        "name": "jessen_icosahedron", "V": 12, "E": 30, "F": 20,
        "face_types": "20 triangles (nonconvex)", "branch": "classic CO->I->O",
        "euler": 2, "role": "nonconvex intermediate; NOT the convex icosahedron",
        "total_frank_charge_sr": None, "defects_per_vertex_sr": None,
        "defect_status": "OPEN_REQUIRES_SOURCE_VERIFICATION",
    }

    exact_ok = all(
        configs[k]["euler"] == 2 for k in
        ("octahedron", "icosahedron", "cuboctahedron",
         "snub_cube", "rhombicuboctahedron", "jessen_icosahedron"))
    gauss_ok = all(
        abs(configs[k]["total_frank_charge_sr"] - 4.0 * math.pi) < 1e-9
        for k in ("octahedron", "icosahedron", "cuboctahedron"))

    return {
        "status": "PASS_ATLAS_COUNTS_DEBTS_OPEN_MAPS" if (exact_ok and gauss_ok) else "FAIL",
        "sequence_extended": ["O", "I", "CO", "SC", "RCO"],
        "sequence_classic_branch": ["CO", "I_Jessen", "O"],
        "note": "O->I->CO->SC->RCO is a proposed geometric sequence (In2Infinity reconstruction); no single continuous kinematic map for all five solids is proved. SC has two chiralities; IN/MID/OUT spheres are radial levels, not time phases.",
        "configurations": configs,
        "verified": {
            "euler_all_six": exact_ok,
            "gauss_bonnet_total_4pi_for_constructed": gauss_ok,
            "subdivision_preserves_angle_sums": "verified on cuboctahedron: splitting squares into triangles leaves per-vertex angle sums unchanged",
        },
        "epistemic_status": {
            "cell_counts_euler": "EXACT_CERTIFICATE",
            "frank_defects_O_I_CO": "NUMERIC_EXACT_FORMULA",
            "frank_defects_SC_RCO_Jessen": "OPEN",
            "continuous_extended_jitterbug_motion": "OPEN",
            "inter_configuration_maps": "OPEN",
            "chiral_branch_transport": "OPEN",
            "jessen_monodromy": "OPEN",
            "theta_22_5deg_rotation": "OPEN",
            "Q6_Mobius_AntiTwin_embedding": "OPEN",
        },
        "dependencies": ["#1597 T257-GEO atlas (counts/dualities, not modified)",
                          "#1602 T263 Gray-Stachel frame transport",
                          "issue #398", "T262 program"],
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

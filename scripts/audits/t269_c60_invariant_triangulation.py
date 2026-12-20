#!/usr/bin/env python3
"""T269: C60 invariant triangulation — obstruction and barycentric fix.

PROVED obstruction: an I-invariant triangulation of C60 using only the
60 original vertices cannot exist. Reason: the stabilizer of each
pentagon in I is C5 and acts transitively on the pentagon's 5
diagonals; an invariant diagonal set inside a pentagon is therefore
empty or all five, while a triangulation needs exactly two non-crossing
diagonals.

EXACT_CERTIFICATE: the canonical barycentric subdivision IS
I-invariant by construction (182 vertices = 60 original + 90 edge
midpoints + 32 face centroids; 360 triangles; Euler 2), verified by
applying all 60 rotations to the subdivision data.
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

from scripts.audits.t266_c60_rotational_structure import (
    _icosahedron, _c60,
)
from scripts.audits.t267_heawood_c60_incidence import _icosa_ops


def _pentagon_data(cfaces, cedges):
    edge_set = set(tuple(sorted(e)) for e in cedges)
    pent = [f for k, f in cfaces if k == "pentagon"]
    hexes = [f for k, f in cfaces if k == "hexagon"]
    return pent, hexes, edge_set


def _face_diagonals(f, n):
    return [tuple(sorted((f[i], f[j]))) for i, j in itertools.combinations(range(n), 2)
            if (j - i) % n not in (1, n - 1)]


def audit() -> dict:
    vi, iedges, ifaces = _icosahedron()
    pts, cidx, cedges, cfaces = _c60(vi, iedges, ifaces)
    _, _, _, _, _, _, _, ops, _ = _icosa_ops()
    pent, hexes, edge_set = _pentagon_data(cfaces, cedges)

    # ---- pentagon stabilizer and diagonal orbit ----
    P0 = pent[0]
    pset = set(P0)
    stab = [o for o in ops if {o["perm_c60"][v] for v in P0} == pset]
    stab_order = len(stab)
    diags0 = _face_diagonals(P0, 5)
    # orbit of the 5 diagonals under the stabilizer
    seen, orbit = set(), []
    for d in diags0:
        if d in seen:
            continue
        orb = set()
        for o in stab:
            img = tuple(sorted((o["perm_c60"][d[0]], o["perm_c60"][d[1]])))
            orb.add(img)
        seen |= orb
        orbit.append(sorted(orb))
    # transitivity: single orbit covering all 5 diagonals
    all_diags = set(diags0)
    transitive = len(orbit) == 1 and orbit[0] == sorted(all_diags) or set().union(*map(set, orbit)) == all_diags and len(orbit) == 1
    transitive = (len(orbit) == 1 and set(orbit[0]) == all_diags)

    # invariant diagonal subsets inside a pentagon: unions of stabilizer
    # orbits -> only empty set or all 5 diagonals
    invariant_options = ["empty", "all_5"]
    obstruction = transitive and stab_order == 5

    # ---- barycentric subdivision ----
    # vertices: 0..59 original, 60..149 edge midpoints (by cedge index),
    # 150..181 face centroids (by cface index)
    edge_index = {e: i for i, e in enumerate(cedges)}
    face_index = {tuple(sorted(f)): i for i, (_, f) in enumerate(cfaces)}
    nV = 60 + len(cedges) + len(cfaces)  # 182
    tris = []
    for fi, (kind, f) in enumerate(cfaces):
        n = len(f); c = 150 + fi
        for r in range(n):
            u, v = f[r], f[(r + 1) % n]
            m = 60 + edge_index[tuple(sorted((u, v)))]
            tris.append(tuple(sorted((u, m, c))))
            tris.append(tuple(sorted((v, m, c))))
    tri_set = set(tris)
    # edges of subdivision
    sub_edges = set()
    for a, b, c in tris:
        for x, y in ((a, b), (b, c), (a, c)):
            sub_edges.add(tuple(sorted((x, y))))
    nE = len(sub_edges); nF = len(tris)
    euler = nV - nE + nF

    # induced perms on edges and faces for each op
    def face_image(f, p):
        return tuple(sorted(p[v] for v in f))

    inv_ok = True
    for o in ops:
        p = o["perm_c60"]
        # perm on subdivision vertices
        pm = list(range(nV))
        for i in range(60):
            pm[i] = p[i]
        for ei, (a, b) in enumerate(cedges):
            img = tuple(sorted((p[a], p[b])))
            pm[60 + ei] = 60 + edge_index[img]
        for fi, (kind, f) in enumerate(cfaces):
            img = face_image(f, p)
            # find face with same sorted vertex tuple
            pm[150 + fi] = 150 + face_index[img]
        # apply to triangles
        for t in tri_set:
            img = tuple(sorted(pm[v] for v in t))
            if img not in tri_set:
                inv_ok = False
                break
        if not inv_ok:
            break

    passed = bool(obstruction and transitive and stab_order == 5
                  and len(tris) == 360 and nV == 182 and euler == 2 and inv_ok)
    return {
        "status": "PASS_INVARIANT_TRIANGULATION_AUDIT" if passed else "FAIL",
        "pentagon_obstruction": {
            "pentagon_stabilizer_order": stab_order,
            "stabilizer_is_C5": stab_order == 5,
            "pentagon_diagonals": len(diags0),
            "diagonal_orbits_under_stabilizer": len(orbit),
            "transitive_on_5_diagonals": transitive,
            "invariant_diagonal_subsets": invariant_options,
            "required_diagonals_per_pentagon": 2,
            "conclusion": ("REFUTED: no I-invariant triangulation of C60 on the "
                           "original 60 vertices; C5 forces empty-or-all-5 "
                           "diagonals per pentagon, and all 5 cross"),
        },
        "barycentric_subdivision": {
            "method": "canonical barycentric subdivision (edge midpoints + face centroids)",
            "vertices": nV, "edges": nE, "triangles": nF,
            "euler": euler,
            "counts_check": {"original": 60, "edge_midpoints": len(cedges),
                             "face_centroids": len(cfaces)},
            "i_invariant_verified_on_all_60_ops": inv_ok,
            "note": "adds 122 Steiner points; invariant by construction, verified numerically",
        },
        "epistemic_status": {
            "pentagon_c5_obstruction": "PROVED",
            "no_invariant_triangulation_original_vertices": "PROVED",
            "barycentric_subdivision_counts": "EXACT_CERTIFICATE",
            "barycentric_i_invariance": "NUMERIC_CERTIFICATE",
            "invariant_refinement_with_fewer_steiner_points": "OPEN",
        },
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

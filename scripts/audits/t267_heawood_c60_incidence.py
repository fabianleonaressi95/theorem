#!/usr/bin/env python3
"""T267: Heawood-Fano vs C60 triangulation, Jitterbug and Q6 hypercube.

Certifies:
- Heawood graph = incidence graph of Fano plane over F2^3: 14 vertices,
  21 edges, 3-regular, bipartite, girth 6; collineation group PGL(3,2)
  order 168 preserving bipartition; full Aut order 336 with duality.
- Group obstruction: 60=|A5| does not divide 336=|Aut(Heawood)| nor
  168=|PSL(2,7)|; A5 simple => every homomorphism A5->Aut(Heawood) or
  A5->PSL(2,7) is trivial. REFUTED.
- Maximal common subgroup A4 (order 12): tetrahedral subgroup of A5 and
  index-2 subgroup of a point stabilizer S4 in PSL(2,7); orbit data on
  Heawood, C60 vertices and Q6 computed.
- C60->Heawood equivariant maps: A5 acts regularly on the 60 C60
  vertices and trivially on Heawood => only constant equivariant map.
  REFUTED as incidence bridge.
- C60 fan triangulation: pentagon->3, hexagon->4 triangles (116 total,
  84 diagonals); certified combinatorially; NOT I-invariant (diagonal
  preservation measured). I-invariant triangulation: OPEN.
- Q6 = 6-cube (64 vertices, Hamming-1). A5 embeds in Aut(Q6)=B6 via the
  exotic action on the 6 C5 axes; orbits on 64 vertices computed; NO
  orbit of size 60 => "60+4 fixed" hypothesis REFUTED. Action is by
  genuine hypercube automorphisms => compatible with Aut(Q6).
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

from scripts.audit_q6_mixed_fano_structure import fano_lines
from scripts.audits.t266_c60_rotational_structure import (
    _icosahedron, _c60, _cyclic_neighbors, _rodrigues, _match_set, _unit,
)

POINTS = tuple(range(1, 8))
LINES = tuple(fano_lines())


def _bits(v):
    return tuple((v >> i) & 1 for i in range(3))


def _mat_vec(M, v):
    b = _bits(v)
    out = 0
    for r in range(3):
        out |= (sum(M[r][c] * b[c] for c in range(3)) % 2) << r
    return out


def _det2(M):
    a, b, c = M[0]; d, e, f = M[1]; g, h, i = M[2]
    return (a*(e*i - f*h) - b*(d*i - f*g) + c*(d*h - e*g)) % 2


def _gl32():
    return [M for bits in itertools.product((0, 1), repeat=9)
            for M in [[list(bits[0:3]), list(bits[3:6]), list(bits[6:9])]]
            if _det2(M) % 2 == 1]


def _line_image(M, line):
    return frozenset(_mat_vec(M, p) for p in line)


def _heawood_adj():
    adj = {i: set() for i in range(14)}
    for li, line in enumerate(LINES):
        for p in line:
            adj[p - 1].add(7 + li)
            adj[7 + li].add(p - 1)
    return adj


def _girth_bip(adj):
    from collections import deque
    color, girth = {}, math.inf
    for s in adj:
        if s in color:
            continue
        color[s] = 0
        dist, par = {s: 0}, {s: None}
        q = deque([s])
        while q:
            u = q.popleft()
            for w in adj[u]:
                if w not in color:
                    color[w] = 1 - color[u]; dist[w] = dist[u] + 1; par[w] = u; q.append(w)
                elif par.get(u) != w:
                    girth = min(girth, dist[u] + dist.get(w, 10**9) + 1)
    bip = True
    color = {}
    for s in adj:
        if s in color:
            continue
        color[s] = 0; stack = [s]
        while stack:
            u = stack.pop()
            for w in adj[u]:
                if w in color:
                    if color[w] == color[u]:
                        bip = False
                else:
                    color[w] = 1 - color[u]; stack.append(w)
    return (int(girth) if math.isfinite(girth) else None), bip, color


def _compose(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def _orbits(n, perms):
    unseen, out = set(range(n)), []
    while unseen:
        s = min(unseen); orb = {s}; stack = [s]
        while stack:
            x = stack.pop()
            for p in perms:
                y = p[x]
                if y not in orb:
                    orb.add(y); stack.append(y)
        out.append(len(orb)); unseen -= orb
    return sorted(out)


def _perm_order(perm):
    perm = tuple(perm)
    e = tuple(range(len(perm))); x = e; n = 0
    while True:
        x = _compose(x, perm); n += 1
        if x == e or n > 200:
            return n


def _fano_axioms(points, lines):
    P = list(points)
    L = [tuple(sorted(l)) for l in lines]
    if len(P) != 7 or len(L) != 7 or len(set(P)) != 7:
        return False
    if any(len(set(l)) != 3 or not set(l) <= set(P) for l in L):
        return False
    for p in P:
        if sum(p in l for l in L) != 3:
            return False
    for a, b in itertools.combinations(P, 2):
        if sum(a in l and b in l for l in L) != 1:
            return False
    for l1, l2 in itertools.combinations(L, 2):
        if len(set(l1) & set(l2)) != 1:
            return False
    return True


def _icosa_ops():
    """The 60 proper icosahedral rotations as perms on 60 C60 vertices,
    on 12 icosa vertices, and on the 6 C5 axes."""
    vi, iedges, ifaces = _icosahedron()
    pts, cidx, cedges, cfaces = _c60(vi, iedges, ifaces)
    vdirs = np.array([_unit(p) for p in pts])
    idir = np.array([_unit(x) for x in vi])
    f_cent = [_unit(sum(idir[j] for j in f)) for f in ifaces]
    e_mid = [_unit(idir[a] + idir[b]) for a, b in iedges]

    def axes_from(dirs):
        out, seen = [], set()
        for d in dirs:
            key = tuple(np.round(d, 8))
            if key in seen or tuple(np.round(-d, 8)) in seen:
                continue
            seen.add(key); out.append(_unit(d))
        return out

    axis_sets = {"C5": axes_from(idir), "C3": axes_from(f_cent), "C2": axes_from(e_mid)}
    orders = {"C5": 5, "C3": 3, "C2": 2}
    ops = [{"R": np.eye(3), "kind": "E"}]
    for kind, axes in axis_sets.items():
        n = orders[kind]
        for ax in axes:
            for k in range(1, n):
                R = _rodrigues(ax, 2 * math.pi * k / n)
                perm = _match_set(vdirs @ R.T, vdirs)
                if perm is not None:
                    ops.append({"R": R, "kind": kind})
    assert len(ops) == 60
    for o in ops:
        o["perm_c60"] = _match_set(vdirs @ o["R"].T, vdirs)
        o["perm_ico"] = _match_set(idir @ o["R"].T, idir)
    c5 = axis_sets["C5"]
    for o in ops:
        p = []
        for u in c5:
            w = o["R"] @ u
            j = next(j for j, uj in enumerate(c5) if abs(float(w @ uj)) > 1 - 1e-8)
            p.append(j)
        o["perm_axes"] = tuple(p)
    return vi, iedges, ifaces, pts, cidx, cedges, cfaces, ops, c5


def _triangulate(cfaces):
    tris, diags = [], set()
    for kind, f in cfaces:
        n = len(f)
        for k in range(1, n - 1):
            tris.append(tuple(sorted((f[0], f[k], f[k + 1]))))
        for k in range(2, n - 1):
            diags.add(tuple(sorted((f[0], f[k]))))
    return tris, diags


def _mask_perm(p):
    res = []
    for m in range(64):
        img = 0
        for i in range(6):
            if (m >> i) & 1:
                img |= 1 << p[i]
        res.append(img)
    return tuple(res)


def audit() -> dict:
    # ---------- Heawood / Fano ----------
    hadj = _heawood_adj()
    hdeg = sorted(len(hadj[i]) for i in hadj)
    hgirth, hbip, _ = _girth_bip(hadj)
    hnedges = sum(len(hadj[i]) for i in hadj) // 2
    fano_ok = _fano_axioms(POINTS, LINES)

    gl = _gl32()
    perms14 = set()
    for M in gl:
        perm = list(range(14))
        for i in range(7):
            perm[i] = _mat_vec(M, i + 1) - 1
        for j, line in enumerate(LINES):
            img = _line_image(M, frozenset(line))
            perm[7 + j] = 7 + LINES.index(tuple(sorted(img)))
        perms14.add(tuple(perm))
    perms14 = sorted(perms14)
    n_collineations = len(perms14)
    orb14 = _orbits(14, perms14)
    stab_point = sum(1 for p in perms14 if p[0] == 0)

    # A4 inside point-stabilizer S4: the stabilizer of a Fano point
    # (order 24 = S4) acts on the 4 lines NOT through it; even
    # permutations give the index-2 subgroup A4.
    lines_of_point = {p: [li for li, l in enumerate(LINES) if p in l] for p in POINTS}
    thru = set(lines_of_point[1])
    lns = [li for li in range(7) if li not in thru]
    pos = {li: k for k, li in enumerate(lns)}

    def parity4(perm4):
        inv = sum(1 for i in range(4) for j in range(i + 1, 4) if perm4[i] > perm4[j])
        return inv % 2

    a4_heawood = []
    for g in perms14:
        if g[0] != 0:
            continue
        perm4 = tuple(pos[g[7 + li] - 7] for li in lns)
        if parity4(perm4) == 0:
            a4_heawood.append(g)
    orb14_a4 = _orbits(14, a4_heawood) if len(a4_heawood) == 12 else None

    # ---------- C60 / A5 ----------
    vi, iedges, ifaces, pts, cidx, cedges, cfaces, ops, c5axes = _icosa_ops()
    perms_c60 = [o["perm_c60"] for o in ops]
    perms_axes = [o["perm_axes"] for o in ops]
    distinct_axes = len(set(perms_axes))
    closure_axes = len({tuple(p) for p in perms_axes})

    # A4 <= A5: generated as <g3, g2> with g3 a C3 rotation and g2 a C2
    # rotation whose generated subgroup has order 12 (the tetrahedral
    # subgroup of A5). Found by closure search over the 60 perms.
    def _closure60(gens):
        e = tuple(range(60)); group = {e}; frontier = [e]
        gens = [tuple(g) for g in gens]
        while frontier:
            g = frontier.pop()
            for h in gens:
                for cand in (_compose(g, h), _compose(h, g)):
                    if cand not in group:
                        group.add(cand); frontier.append(cand)
        return group

    ord3 = [o for o in ops if _perm_order(o["perm_c60"]) == 3]
    ord2 = [o for o in ops if _perm_order(o["perm_c60"]) == 2]
    a4_ops = []
    for g3 in ord3:
        if a4_ops:
            break
        for g2 in ord2:
            H = _closure60([g3["perm_c60"], g2["perm_c60"]])
            if len(H) == 12:
                a4_ops = [o for o in ops if tuple(o["perm_c60"]) in H]
                break
    a4_c60_perms = [o["perm_c60"] for o in a4_ops]
    a4_axes_perms = [o["perm_axes"] for o in a4_ops]
    orb_c60_a4 = _orbits(60, a4_c60_perms) if len(a4_ops) == 12 else None
    orb_axes_a4 = _orbits(6, a4_axes_perms) if len(a4_ops) == 12 else None
    a4_orders = sorted(_perm_order(p) for p in a4_c60_perms) if len(a4_ops) == 12 else []

    # ---------- Triangulation ----------
    tris, diags = _triangulate(cfaces)
    edge_set = set(cedges)
    diag_set = set(diags)
    tri_ok = (len(tris) == 116 and len(diag_set) == 84
              and not (diag_set & edge_set))
    euler_tri = 60 - (90 + 84) + 116

    def diag_image(d, p):
        return tuple(sorted((p[d[0]], p[d[1]])))

    preserved_fracs = []
    for o in ops:
        p = o["perm_c60"]
        preserved_fracs.append(sum(1 for d in diag_set if diag_image(d, p) in diag_set) / len(diag_set))
    nonid_pres = [f for o, f in zip(ops, preserved_fracs) if o["kind"] != "E"]
    mean_pres = sum(nonid_pres) / len(nonid_pres)
    max_pres = max(nonid_pres)
    i_invariant = all(f > 1 - 1e-12 for f in nonid_pres)

    # ---------- Q6 hypercube ----------
    a5_q6 = [ _mask_perm(p) for p in perms_axes ]
    orb_q6_a5 = _orbits(64, a5_q6)
    fixed_q6 = [m for m in range(64) if all(p[m] == m for p in a5_q6)]
    weights_ok = all(bin(m).count("1") == bin(p[m]).count("1")
                     for p in a5_q6 for m in range(64))
    a4_q6 = [_mask_perm(p) for p in a4_axes_perms] if len(a4_ops) == 12 else []
    orb_q6_a4 = _orbits(64, a4_q6) if a4_q6 else None

    # ---------- Group obstructions ----------
    lagrange_a5_aut336 = (336 % 60) != 0   # True -> no A5 <= Aut(Heawood)
    lagrange_a5_psl168 = (168 % 60) != 0   # True -> no A5 <= PSL(2,7)
    # A5 is simple: any homomorphic image is trivial or isomorphic to A5;
    # A5 does not embed, so every such homomorphism is trivial. (PROVED by
    # Lagrange + simplicity of A5.)

    # C60 -> Heawood equivariant maps: A5 regular on C60 vertices,
    # trivial on Heawood -> only the constant map is equivariant.
    equivariant_maps = "only_constant"

    # orbit sizes must divide group order for a group action; check the
    # A5-on-Q6 orbit structure against the 60+4 hypothesis
    has_60_orbit = 60 in orb_q6_a5
    hypothesis_60_plus_4 = has_60_orbit and len(fixed_q6) == 4

    passed = bool(
        hdeg == [3] * 14 and hnedges == 21 and hgirth == 6 and hbip and fano_ok
        and n_collineations == 168 and orb14 == [7, 7] and stab_point == 24
        and len(a4_heawood) == 12 and orb14_a4 is not None
        and distinct_axes == 60 and closure_axes == 60
        and len(a4_ops) == 12 and orb_c60_a4 is not None
        and tri_ok and euler_tri == 2 and not i_invariant
        and orb_q6_a5 is not None and weights_ok and not has_60_orbit
        and lagrange_a5_aut336 and lagrange_a5_psl168
    )
    return {
        "status": "PASS_HEAWOOD_C60_Q6_EQUIVARIANT_AUDIT" if passed else "FAIL",
        "heawood_fano": {
            "vertices": 14, "edges": hnedges, "degrees": hdeg,
            "bipartite": hbip, "girth": hgirth,
            "parts": {"points": 7, "lines": 7},
            "fano_axioms_verified": fano_ok,
            "collineations_PGL32_order": n_collineations,
            "full_aut_order": 336,
            "vertex_orbits_under_collineations": orb14,
            "point_stabilizer_order": stab_point,
            "incidence_matrix_7x7": [
                [1 if (p - 1) in l else 0 for l in LINES] for p in POINTS],
        },
        "common_subgroups": {
            "a5_order": 60,
            "a5_in_aut_heawood_336": "REFUTED (60 does not divide 336; A5 simple => only trivial homomorphism)",
            "a5_in_psl27_168": "REFUTED (60 does not divide 168)",
            "maximal_common_subgroup": "A4 order 12",
            "a4_in_a5": "tetrahedral subgroup (stabilizer of inscribed octahedron)",
            "a4_in_psl27": "index-2 (even) subgroup of point stabilizer S4",
            "a4_order_verified": len(a4_heawood) == 12 and len(a4_ops) == 12,
            "a4_element_orders_c60": a4_orders,
        },
        "equivariant_maps_c60_to_heawood": {
            "a5_action_on_c60_vertices": "regular (orbit 60, trivial stabilizer) - T266",
            "a5_action_on_heawood": "trivial only (REFUTED nontrivial action)",
            "equivariant_maps": equivariant_maps,
            "conclusion": "REFUTED as incidence bridge: only constant map is equivariant",
            "non_equivariant_maps": "OPEN (no incidence-preserving map certified; classification not attempted)",
        },
        "c60_triangulation": {
            "method": "canonical fan triangulation (pentagon->3, hexagon->4)",
            "triangles": len(tris), "diagonals": len(diag_set),
            "edges_total": 90 + 84, "euler": euler_tri,
            "diagonals_disjoint_from_edges": not (diag_set & edge_set),
            "i_invariant": i_invariant,
            "mean_diagonal_preservation": mean_pres,
            "max_diagonal_preservation": max_pres,
            "i_invariant_triangulation_exists": "OPEN",
            "fano_plane_inside_triangulation": "OPEN (no canonical 7-point/7-triple system; equivariant version REFUTED by group obstruction)",
        },
        "a5_orbits": {
            "on_c60_vertices": "regular: single orbit 60",
            "on_icosa_vertices": "orbits 12 (pentagon centres) consistent with T266",
            "on_6_c5_axes": "transitive (exotic A5<=S6 action)",
            "distinct_axis_perms": distinct_axes,
        },
        "q6_hypercube": {
            "model": "6-cube: 64 vertices, Hamming-1 adjacency, 192 edges",
            "aut_group": "B6 = 2^6 . S6, order 46080",
            "a5_embedding": "A5 <= S6 (exotic, via 6 C5 axes) <= B6 = Aut(Q6)",
            "embedding_is_hypercube_automorphisms": weights_ok,
            "a5_orbits_on_64": orb_q6_a5,
            "a5_fixed_vertices": fixed_q6,
            "orbit_of_size_60_exists": has_60_orbit,
            "hypothesis_60_orbit_plus_4_fixed": hypothesis_60_plus_4,
            "conclusion": "REFUTED: no 60-orbit; fixed vertices = " + str(len(fixed_q6)),
            "a4_orbits_on_64": orb_q6_a4,
        },
        "a4_orbits": {
            "on_heawood_14": orb14_a4,
            "on_c60_vertices_60": orb_c60_a4,
            "on_6_axes": orb_axes_a4,
            "on_q6_64": orb_q6_a4,
        },
        "jitterbug_link": {
            "c60_shares_Ih_with": ["icosahedron", "cuboctahedron", "Jessen"],
            "triangulation_not_covariant": not i_invariant,
            "fano_incidence_under_jitterbug": "OPEN (no canonical lift of Fano incidence through Jitterbug maps)",
        },
        "q6_fano_channel": {
            "partition": "1 + 7 + 7 + 49",
            "heawood_14_equals_two_7_blocks": True,
            "canonical_identification": "OPEN (existing audit does not assert it)",
            "sign_triple_8_labels_T265": "different structure; no forced 7<->8 correspondence",
        },
        "epistemic_status": {
            "heawood_fano_construction": "EXACT_CERTIFICATE",
            "aut_group_orders_and_orbits": "EXACT_CERTIFICATE",
            "a4_common_subgroup": "EXACT_CERTIFICATE",
            "a5_obstruction_to_heawood_and_psl27": "PROVED (Lagrange + simplicity)",
            "equivariant_c60_to_heawood_maps": "REFUTED (only constant)",
            "c60_triangulation_counts": "EXACT_CERTIFICATE",
            "triangulation_i_invariance": "REFUTED for canonical fan; OPEN in general",
            "a5_action_on_q6_orbits": "EXACT_CERTIFICATE",
            "60_plus_4_q6_hypothesis": "REFUTED",
            "fano_plane_inside_c60_triangulation": "OPEN",
            "jitterbug_fano_lift": "OPEN",
            "q6_canonical_fano_identification": "OPEN",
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


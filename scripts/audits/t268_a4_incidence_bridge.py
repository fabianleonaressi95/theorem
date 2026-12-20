#!/usr/bin/env python3
"""T268: A4 incidence bridge between C60, Heawood and Q6.

Builds the explicit A4-equivariant maps between the three A4-sets:
- 5 free orbits of 12 on C60 vertices (regular A4 action);
- 4 orbits [1,3,4,6] on the 14 Heawood vertices;
- 12 orbits on the 64 Q6 vertices.

For each source orbit -> target orbit pair the stabilizer condition
stab(source) <= stab(target) (up to conjugacy) decides whether an
equivariant map exists; maps are constructed explicitly and verified
on all group elements. Adjacency-preserving (graph-homomorphism)
interpretations are REFUTED by the bipartite obstruction: C60 has
5-cycles while Heawood and the 6-cube are bipartite. Orbit-level
incidence tables are produced for all three structures.
"""
from __future__ import annotations

import argparse
import itertools
import json
import math
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audits.t267_heawood_c60_incidence import (
    _icosa_ops, _heawood_adj, _gl32, _mat_vec, _line_image,
    _orbits, _compose, _perm_order, _mask_perm,
    POINTS, LINES,
)


def _orbit_sets(n, perms):
    unseen, out = set(range(n)), []
    while unseen:
        s = min(unseen); orb = {s}; stack = [s]
        while stack:
            x = stack.pop()
            for p in perms:
                y = p[x]
                if y not in orb:
                    orb.add(y); stack.append(y)
        out.append(frozenset(orb)); unseen -= orb
    return out


def _stabilizer(elt, perms):
    return [i for i, p in enumerate(perms) if p[elt] == elt]


def _edge_orbit_pairs(n, edges, perms):
    """Count edges between vertex-orbits; returns dict (oi,oj)->count."""
    orb_of = {}
    for i, orb in enumerate(_orbit_sets(n, perms)):
        for v in orb:
            orb_of[v] = i
    counts = {}
    for a, b in edges:
        oa, ob = orb_of[a], orb_of[b]
        key = tuple(sorted((oa, ob)))
        counts[key] = counts.get(key, 0) + 1
    return counts, orb_of


def _find_group_iso(perms_src, perms_dst):
    """Isomorphism between two order-12 permutation groups (A4).
    Returns dict src_perm_tuple -> dst_perm_tuple or None."""
    def order(p):
        return _perm_order(p)

    def closure(gens, n):
        e = tuple(range(n)); G = {e}; F = [e]
        gens = [tuple(g) for g in gens]
        while F:
            g = F.pop()
            for h in gens:
                for c in (_compose(g, h), _compose(h, g)):
                    if c not in G:
                        G.add(c); F.append(c)
        return G

    src = [tuple(p) for p in perms_src]
    dst = [tuple(p) for p in perms_dst]
    ns, nd = len(src[0]), len(dst[0])

    def gen_pairs(perms, n):
        for x in perms:
            if order(x) != 2:
                continue
            for y in perms:
                if order(y) == 3 and len(closure([x, y], n)) == 12:
                    return (x, y)
        return None

    gs, gd = gen_pairs(src, ns), gen_pairs(dst, nd)
    if not gs or not gd:
        return None
    # BFS words over src gens
    es = tuple(range(ns))
    word = {es: ()}
    frontier = [es]
    while frontier:
        g = frontier.pop()
        for gi, h in enumerate(gs):
            c = _compose(g, h)
            if c not in word:
                word[c] = word[g] + (gi,)
                frontier.append(c)
    if len(word) != 12:
        return None
    ed = tuple(range(nd))
    ord2d = [p for p in dst if order(p) == 2]
    ord3d = [p for p in dst if order(p) == 3]
    for xd in ord2d:
        for yd in ord3d:
            gd2 = (xd, yd)
            if len(closure(list(gd2), nd)) != 12:
                continue
            phi = {}
            for elem, w in word.items():
                acc = ed
                for gi in w:
                    acc = _compose(acc, gd2[gi])
                phi[elem] = acc
            if len(set(phi.values())) != 12:
                continue
            good = True
            for g in phi:
                for h in phi:
                    if phi.get(_compose(g, h)) != _compose(phi[g], phi[h]):
                        good = False
                        break
                if not good:
                    break
            if good:
                return phi
    return None


def _a4_data():
    """Return (a4_c60_perms, a4_axes_perms, a4_heawood_perms)."""
    _, _, _, _, _, cedges, cfaces, ops, c5 = _icosa_ops()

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
    a4_c60 = [o["perm_c60"] for o in a4_ops]
    a4_axes = [o["perm_axes"] for o in a4_ops]

    # Heawood A4: even perms on the 4 lines not through point 1
    perms14 = set()
    for M in _gl32():
        perm = list(range(14))
        for i in range(7):
            perm[i] = _mat_vec(M, i + 1) - 1
        for j, line in enumerate(LINES):
            perm[7 + j] = 7 + LINES.index(tuple(sorted(_line_image(M, frozenset(line)))))
        perms14.add(tuple(perm))
    perms14 = sorted(perms14)
    lines_of_point = {p: [li for li, l in enumerate(LINES) if p in l] for p in POINTS}
    lns = [li for li in range(7) if li not in set(lines_of_point[1])]
    pos = {li: k for k, li in enumerate(lns)}

    def parity4(pm):
        return sum(1 for i in range(4) for j in range(i + 1, 4) if pm[i] > pm[j]) % 2

    a4_h = []
    for g in perms14:
        if g[0] != 0:
            continue
        pm4 = tuple(pos[g[7 + li] - 7] for li in lns)
        if parity4(pm4) == 0:
            a4_h.append(g)
    a4_q6 = [_mask_perm(p) for p in a4_axes]
    return a4_c60, a4_axes, a4_h, a4_q6, cedges, cfaces


def audit() -> dict:
    a4_c60, a4_axes, a4_h, a4_q6, cedges, cfaces = _a4_data()

    # ---- orbit sets and stabilizers ----
    c60_orbs = _orbit_sets(60, a4_c60)
    h_orbs = _orbit_sets(14, a4_h)
    q6_orbs = _orbit_sets(64, a4_q6)

    def stab_orders(orbs, perms, n):
        out = []
        for orb in orbs:
            b = next(iter(orb))
            out.append(len(_stabilizer(b, perms)))
        return out

    c60_stabs = stab_orders(c60_orbs, a4_c60, 60)
    h_stabs = stab_orders(h_orbs, a4_h, 14)
    q6_stabs = stab_orders(q6_orbs, a4_q6, 64)

    # ---- edge-orbit incidence tables ----
    hadj = _heawood_adj()
    hedges = sorted(tuple(sorted((a, b))) for a in hadj for b in hadj[a] if a < b)
    q6edges = [(m, m ^ (1 << i)) for m in range(64) for i in range(6) if m < (m ^ (1 << i))]
    c60_ep, _ = _edge_orbit_pairs(60, cedges, a4_c60)
    h_ep, h_orb_of = _edge_orbit_pairs(14, hedges, a4_h)
    q6_ep, q6_orb_of = _edge_orbit_pairs(64, q6edges, a4_q6)

    # ---- equivariant maps C60 -> Heawood / Q6 ----
    # For each C60 orbit and candidate image basepoint y, an equivariant
    # map f(g.b)=g.y exists iff stab(b) <= stab(y) for the SAME abstract
    # group element on each side. A4 acts on the three sets through
    # three permutation representations; align all side-perms to a
    # common order of the 12 axes-permutations.
    a4_group = sorted(set(tuple(p) for p in a4_axes))
    pos_in_side = {tuple(p): k for k, p in enumerate(a4_axes)}

    def align(perms_side):
        return [perms_side[pos_in_side[p]] for p in a4_group]

    # The Heawood A4 and the C60 A4 are different permutation
    # representations of the same abstract group; an explicit
    # isomorphism (word-based, homomorphism-verified) aligns them.
    phi_ch = _find_group_iso(a4_c60, a4_h)
    if phi_ch is None:
        raise RuntimeError("no A4 isomorphism C60->Heawood found")
    c60_al = align(a4_c60)
    # c60_al is aligned to a4_group order; pull Heawood perms through phi
    h_al = [phi_ch[tuple(c)] for c in c60_al]
    q6_al = align(a4_q6)

    def equivariant_map_exists(src_orb_idx, dst_orbs, dst_al, dst_n):
        src_orb = c60_orbs[src_orb_idx]
        b = next(iter(src_orb))
        src_stab = {i for i, p in enumerate(c60_al) if p[b] == b}
        results = []
        for di, dorb in enumerate(dst_orbs):
            for y in dorb:
                dst_stab = {i for i, p in enumerate(dst_al) if p[y] == y}
                # need src_stab <= dst_stab (same indices = same group elt)
                if src_stab <= dst_stab:
                    results.append((di, y))
        return results

    c60_to_h = [equivariant_map_exists(i, h_orbs, h_al, 14) for i in range(5)]
    c60_to_q = [equivariant_map_exists(i, q6_orbs, q6_al, 64) for i in range(5)]

    # explicit verification for one canonical choice per orbit pair:
    # map each C60 orbit onto Heawood orbit 0's basepoint if allowed
    explicit = []
    for i in range(5):
        if c60_to_h[i]:
            di, y = c60_to_h[i][0]
            orb = c60_orbs[i]
            b = next(iter(orb))
            f = {}
            ok = True
            for k in range(12):
                x = c60_al[k][b]
                fx = h_al[k][y]
                if x in f and f[x] != fx:
                    ok = False
                f[x] = fx
            # full equivariance: f(h.x)=h.f(x)
            for k in range(12):
                for x in orb:
                    if f[c60_al[k][x]] != h_al[k][f[x]]:
                        ok = False
            explicit.append({"orbit": i, "size": len(orb),
                             "target_orbit": di, "image": y,
                             "equivariance_verified": ok})

    # ---- adjacency obstruction ----
    # C60 pentagons are 5-cycles -> non-bipartite; Heawood and Q6 bipartite
    pentagon_cycle = cfaces[0][1]  # first pentagon face (5 vertices)
    # verify it is a 5-cycle in cedges
    edge_set = set(tuple(sorted(e)) for e in cedges)
    cyc = all(tuple(sorted((pentagon_cycle[r], pentagon_cycle[(r+1) % 5]))) in edge_set
              for r in range(5))
    hadj = _heawood_adj()
    from collections import deque
    def is_bip(adj):
        col = {}
        for s in adj:
            if s in col:
                continue
            col[s] = 0; st = [s]
            while st:
                u = st.pop()
                for w in adj[u]:
                    if w in col:
                        if col[w] == col[u]:
                            return False
                    else:
                        col[w] = 1 - col[u]; st.append(w)
        return True
    heawood_bip = is_bip(hadj)
    q6_bip = is_bip({m: {m ^ (1 << i) for i in range(6)} for m in range(64)})

    passed = bool(
        len(c60_orbs) == 5 and all(len(o) == 12 for o in c60_orbs)
        and sorted(len(o) for o in h_orbs) == [1, 3, 4, 6]
        and len(q6_orbs) == 12
        and c60_stabs == [1] * 5
        and cyc and heawood_bip and q6_bip
        and all(len(c60_to_h[i]) > 0 for i in range(5))
        and all(e["equivariance_verified"] for e in explicit)
    )
    return {
        "status": "PASS_A4_INCIDENCE_BRIDGE" if passed else "FAIL",
        "a4_orbits": {
            "c60_vertices": {"count": len(c60_orbs),
                             "sizes": sorted(len(o) for o in c60_orbs),
                             "stabilizer_orders": c60_stabs,
                             "action": "free (regular on each orbit)"},
            "heawood_14": {"count": len(h_orbs),
                           "sizes": sorted(len(o) for o in h_orbs),
                           "stabilizer_orders": h_stabs},
            "q6_64": {"count": len(q6_orbs),
                      "sizes": sorted(len(o) for o in q6_orbs),
                      "stabilizer_orders": q6_stabs},
        },
        "orbit_edge_incidence": {
            "c60_edge_orbit_pairs": {f"{a}-{b}": c for (a, b), c in sorted(c60_ep.items())},
            "heawood_edge_orbit_pairs": {f"{a}-{b}": c for (a, b), c in sorted(h_ep.items())},
            "q6_edge_orbit_pairs": {f"{a}-{b}": c for (a, b), c in sorted(q6_ep.items())},
        },
        "equivariant_maps": {
            "c60_to_heawood_choices_per_orbit": [len(x) for x in c60_to_h],
            "total_c60_to_heawood_maps": int(np_prod([len(x) for x in c60_to_h])) if c60_to_h else 0,
            "c60_to_q6_choices_per_orbit": [len(x) for x in c60_to_q],
            "explicit_verifications": explicit,
            "note": "choices counted per source orbit = number of admissible target basepoints y",
        },
        "adjacency_preservation": {
            "c60_has_5cycle_pentagon": cyc,
            "heawood_bipartite": heawood_bip,
            "q6_bipartite": q6_bip,
            "graph_homomorphism_c60_to_heawood": "REFUTED (odd cycle into bipartite graph)",
            "graph_homomorphism_c60_to_q6": "REFUTED (odd cycle into bipartite graph)",
            "q6_to_heawood_homomorphism": "OPEN (bipartite-to-bipartite not obstructed)",
        },
        "epistemic_status": {
            "orbit_and_stabilizer_data": "EXACT_CERTIFICATE",
            "equivariant_map_existence_and_verification": "EXACT_CERTIFICATE",
            "adjacency_preserving_maps": "REFUTED",
            "orbit_incidence_tables": "EXACT_CERTIFICATE",
            "q6_to_heawood_homomorphism": "OPEN",
        },
    }


def np_prod(xs):
    r = 1
    for x in xs:
        r *= x
    return r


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

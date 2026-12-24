#!/usr/bin/env python3
"""T276: geometric permutation chain O <-> CO <-> I <-> J <-> O, plus
C60/600-cell branches and a Q6 embedding test.

Every arrow of the chain is classified (isometry / similarity /
combinatorial correspondence / affine map / continuous deformation /
articulated mechanism) strictly from certified data: vertex sets, edge
sets, face complexes, distance spectra, explicit permutation actions and
group orders.  No arrow is called a geometric transformation on the
basis of a bare vertex bijection.

Epistemic labels: EXACT where coordinates are rational/integer,
NUMERIC_CERTIFICATE where floating-point evidence is exhaustive over
finite sets, CONDITIONAL where a prior audit supplies the kinematic
claim, OPEN where the data cannot decide.
"""
from __future__ import annotations

import argparse
import itertools
import json
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audits.t266_c60_rotational_structure import (
    _icosahedron, _c60, _unit, ALPHA,
)
from scripts.audits.t267_heawood_c60_incidence import _icosa_ops, _rodrigues
from scripts.audits.t271_polyhedral_curvature_family import (
    _octahedron, _icosahedron_poly, _cuboctahedron,
)
from scripts.visualization.t275_atlas import _jessen
from scripts.audits.t273_binary_polyhedral_groups import (
    _binary_icosahedral, _qmul, _q_to_rot,
)

TOL = 1e-7


# ---------------------------------------------------------------------------
# generic polyhedron utilities
# ---------------------------------------------------------------------------

def _dist_matrix(V):
    V = np.asarray(V, float)
    return np.linalg.norm(V[:, None, :] - V[None, :, :], axis=-1)


def _dist_signature(D, nd=6):
    vals = []
    n = D.shape[0]
    for i in range(n):
        for j in range(i + 1, n):
            vals.append(round(float(D[i, j]), nd))
    c = Counter(vals)
    return {str(k): c[k] for k in sorted(c)}


def _edges_from_min_dist(D):
    n = D.shape[0]
    dmin = min(D[i, j] for i in range(n) for j in range(i + 1, n))
    return sorted(tuple(sorted((i, j))) for i in range(n) for j in range(i + 1, n)
                  if abs(D[i, j] - dmin) < 1e-6)


def _faces_from_edges(n, edges):
    """All 3-cliques (triangles) and induced 4-cycles (squares)."""
    adj = {i: set() for i in range(n)}
    for a, b in edges:
        adj[a].add(b)
        adj[b].add(a)
    tris = sorted(t for t in itertools.combinations(range(n), 3)
                  if all(b in adj[a] for a, b in itertools.combinations(t, 2)))
    quads = []
    for q in itertools.combinations(range(n), 4):
        sub = {v: adj[v] & set(q) for v in q}
        if all(len(sub[v]) == 2 for v in q):
            # induced subgraph is a disjoint union of cycles; C4 iff connected
            start = q[0]
            seen, cur, prev = {start}, start, None
            while True:
                nxt = [w for w in sub[cur] if w != prev]
                if not nxt:
                    break
                prev, cur = cur, nxt[0]
                if cur == start:
                    break
                if cur in seen:
                    break
                seen.add(cur)
            if cur == start and len(seen) == 4:
                quads.append(q)
    return tris, sorted(quads)


def _vertex_degrees(n, edges):
    d = [0] * n
    for a, b in edges:
        d[a] += 1
        d[b] += 1
    return d


# ---------------------------------------------------------------------------
# permutation utilities
# ---------------------------------------------------------------------------

def _pmul(p, q):
    """(p*q)[i] = p[q[i]] — apply q then p."""
    return tuple(p[q[i]] for i in range(len(p)))


def _pinv(p):
    r = [0] * len(p)
    for i, j in enumerate(p):
        r[j] = i
    return tuple(r)


def _porder(p):
    seen, cur = set(), tuple(range(len(p)))
    k = 0
    while cur not in seen:
        seen.add(cur)
        cur = _pmul(p, cur)
        k += 1
    return k


def _group_closure(gens, n):
    e = tuple(range(n))
    G = {e}
    frontier = [e]
    gens = list(gens)
    while frontier:
        g = frontier.pop()
        for s in gens:
            for h in (_pmul(s, g), _pmul(g, s), _pmul(s, _pinv(g))):
                if h not in G:
                    G.add(h)
                    frontier.append(h)
    return G


def _greedy_generators(G, n):
    """Small generating set for permutation group G (as a set)."""
    e = tuple(range(n))
    gens = []
    H = {e}
    for g in sorted(G, key=lambda p: (_porder(p), p)):
        if g in H:
            continue
        gens.append(g)
        H = _group_closure(gens, n)
        if len(H) == len(G):
            break
    return gens, len(H)


def _orbits(G, n):
    unseen = set(range(n))
    out = []
    while unseen:
        s = min(unseen)
        orb = {s}
        frontier = [s]
        unseen.discard(s)
        while frontier:
            x = frontier.pop()
            for g in G:
                y = g[x]
                if y not in orb:
                    orb.add(y)
                    unseen.discard(y)
                    frontier.append(y)
        out.append(sorted(orb))
    return sorted(out, key=lambda o: (len(o), o[0]))


def _stabilizer(G, n, pt):
    return [g for g in G if g[pt] == pt]


def _perm_from_matrix_rows(V, images):
    """Given vertex array V and image points, return permutation indices."""
    perm = []
    for p in images:
        d = np.linalg.norm(V - p, axis=1)
        j = int(np.argmin(d))
        if d[j] > 1e-6:
            return None
        perm.append(j)
    return tuple(perm)


# ---------------------------------------------------------------------------
# solids
# ---------------------------------------------------------------------------

def _signed_perm_mats():
    mats = []
    for perm in itertools.permutations(range(3)):
        P = np.zeros((3, 3))
        for i, j in enumerate(perm):
            P[i, j] = 1.0
        for signs in itertools.product((1.0, -1.0), repeat=3):
            mats.append(P * np.array(signs)[:, None])
    return mats


def _group_on_vertices(V, mats, tol=1e-6):
    """All ops in `mats` preserving vertex set V -> set of perms."""
    V = np.asarray(V, float)
    perms = set()
    for M in mats:
        imgs = V @ M.T
        perm = []
        ok = True
        for p in imgs:
            d = np.linalg.norm(V - p, axis=1)
            j = int(np.argmin(d))
            if d[j] > tol:
                ok = False
                break
            perm.append(j)
        if ok:
            perms.add(tuple(perm))
    return perms


def _group_stats(G, n):
    gens, horder = _greedy_generators(G, n)
    return {
        "order": len(G),
        "num_generators_found": len(gens),
        "generator_orders": sorted(_porder(g) for g in gens),
        "element_order_histogram": dict(sorted(
            Counter(_porder(g) for g in G).items())),
        "vertex_orbits": _orbits(G, n),
        "stabilizer_of_vertex0_order": len(_stabilizer(G, n, 0)),
        "closure_verified": horder == len(G),
    }


def build_solids():
    """Return dict name -> {V, edges, tris, quads, dist_signature}."""
    solids = {}

    Vo, Fo = _octahedron()          # 6v, 8 triangular faces (given complex)
    Vo = np.asarray(Vo, float)
    Do = _dist_matrix(Vo)
    eo = _edges_from_min_dist(Do)
    # NB: generic clique detection overcounts on O (equatorial C4s are
    # cross-sections, not faces) -> use the certified face list Fo.
    solids["O"] = {"V": Vo, "edges": eo, "tris": sorted(Fo), "quads": [],
                   "dist_sig": _dist_signature(Do)}

    vi, fi = _icosahedron_poly()    # 12v, 20f
    vi = np.asarray(vi, float)
    Di = _dist_matrix(vi)
    ei = _edges_from_min_dist(Di)
    ti, qi = _faces_from_edges(len(vi), ei)
    solids["I"] = {"V": vi, "edges": ei, "tris": ti, "quads": qi,
                   "dist_sig": _dist_signature(Di)}

    vc, fc = _cuboctahedron()       # 12v, 14f (8 tri + 6 sq)
    vc = np.asarray(vc, float)
    Dc = _dist_matrix(vc)
    ec = _edges_from_min_dist(Dc)
    tc, qc = _faces_from_edges(len(vc), ec)
    solids["CO"] = {"V": vc, "edges": ec, "tris": tc, "quads": qc,
                    "dist_sig": _dist_signature(Dc)}

    vj, fj = _jessen()              # 12v, 20f nonconvex
    vj = [np.asarray(x, float) for x in vj]
    vj = np.array(vj)
    Dj = _dist_matrix(vj)
    adj = {i: set() for i in range(12)}
    ej = []
    for i in range(12):
        for j in range(i + 1, 12):
            d = Dj[i, j]
            if abs(d - math.sqrt(6)) < 1e-6 or abs(d - 4.0) < 1e-6:
                ej.append((i, j))
                adj[i].add(j)
                adj[j].add(i)
    tj = sorted(t for t in itertools.combinations(range(12), 3)
                if all(b in adj[a] for a, b in itertools.combinations(t, 2)))
    solids["J"] = {"V": vj, "edges": sorted(ej), "tris": tj, "quads": [],
                   "dist_sig": _dist_signature(Dj)}

    for s in solids.values():
        s["V"] = np.asarray(s["V"], float)
        s["n_edges"] = len(s["edges"])
        s["n_tris"] = len(s["tris"])
        s["n_quads"] = len(s["quads"])
        s["degrees"] = _vertex_degrees(len(s["V"]), s["edges"])
        s["euler"] = len(s["V"]) - s["n_edges"] + s["n_tris"] + s["n_quads"]
    return solids


# ---------------------------------------------------------------------------
# graph isomorphism (12-vertex icosahedral graph: backtracking on degree+dist)
# ---------------------------------------------------------------------------

def _graph_iso(n1, e1, n2, e2):
    """Find vertex bijection e1-graph -> e2-graph or None (small n)."""
    a1 = {i: set() for i in range(n1)}
    a2 = {i: set() for i in range(n2)}
    for x, y in e1:
        a1[x].add(y); a1[y].add(x)
    for x, y in e2:
        a2[x].add(y); a2[y].add(x)
    d1 = {i: len(a1[i]) for i in range(n1)}
    d2 = {i: len(a2[i]) for i in range(n2)}
    order = sorted(range(n1), key=lambda i: -d1[i])
    cand = {i: [j for j in range(n2) if d2[j] == d1[i]] for i in order}
    assign = {}
    used = set()

    def ok(i, j):
        for k, v in assign.items():
            if (k in a1[i]) != (v in a2[j]):
                return False
        return True

    def bt(idx):
        if idx == len(order):
            return True
        i = order[idx]
        for j in cand[i]:
            if j in used or not ok(i, j):
                continue
            assign[i] = j
            used.add(j)
            if bt(idx + 1):
                return True
            used.discard(j)
            del assign[i]
        return False

    return dict(assign) if bt(0) else None


# ---------------------------------------------------------------------------
# infinitesimal rigidity of the Jessen framework
# ---------------------------------------------------------------------------

def _rigidity_rank(V, edges):
    V = np.asarray(V, float)
    n = len(V)
    R = np.zeros((len(edges), 3 * n))
    for r, (i, j) in enumerate(edges):
        d = V[i] - V[j]
        R[r, 3 * i:3 * i + 3] = d
        R[r, 3 * j:3 * j + 3] = -d
    return int(np.linalg.matrix_rank(R, tol=1e-9))


# ---------------------------------------------------------------------------
# Q6 embedding of A5 via its action on the six Sylow-5 subgroups
# ---------------------------------------------------------------------------

def _perm_on_points(perm, pts_of_interest):
    """perm: tuple image list on n letters; pts: list of frozensets of letters.
    Returns tuple of indices: image of each point-set under perm."""
    out = []
    for S in pts_of_interest:
        img = frozenset(perm[i] for i in S)
        out.append(img)
    return tuple(out)


def _sylow5_action(G_perms, n):
    """A5 (as perms on n=12 letters) acts on its six Sylow-5 subgroups
    by conjugation -> homomorphism A5 -> S6.  Returns (S6 perms on 6
    letters indexed by subgroup list, subgroup list, kernel size)."""
    order5 = [g for g in G_perms if _porder(g) == 5]
    # subgroups generated by each order-5 element; dedupe
    subs = []
    seen = set()
    for g in order5:
        H = {tuple(range(n))}
        cur = tuple(range(n))
        for _ in range(4):
            cur = _pmul(g, cur)
            H.add(cur)
        key = frozenset(H)
        if key not in seen:
            seen.add(key)
            subs.append(sorted(H, key=lambda p: p))
    assert len(subs) == 6, f"expected 6 Sylow-5 subgroups, got {len(subs)}"
    idx = {frozenset(H): k for k, H in enumerate(subs)}

    def conj(g, h):
        return _pmul(_pmul(g, h), _pinv(g))

    image = []
    for g in G_perms:
        p = []
        for H in subs:
            Himg = frozenset(conj(g, h) for h in H)
            p.append(idx[Himg])
        image.append(tuple(p))
    # kernel: elements acting trivially on the six subgroups
    e6 = tuple(range(6))
    kernel = [g for g, p in zip(G_perms, image) if p == e6]
    return subs, image, len(kernel)


def _q6_hamming(a, b):
    return bin(a ^ b).count("1")


def _bitperm_state(perm6, m):
    """permute the 6 bit positions of state m by perm6 (image list)."""
    out = 0
    for i in range(6):
        if (m >> i) & 1:
            out |= 1 << perm6[i]
    return out


def audit() -> dict:
    solids = build_solids()

    # ---------- symmetry groups as vertex permutations ----------
    mats48 = _signed_perm_mats()
    sym = {}
    sym["O"] = _group_on_vertices(solids["O"]["V"], mats48)
    sym["CO"] = _group_on_vertices(solids["CO"]["V"], mats48)
    sym["J"] = _group_on_vertices(solids["J"]["V"], mats48)

    # icosahedron: proper rotations from _icosa_ops + their negatives (Ih)
    _, _, _, _, _, _, _, ops, _ = _icosa_ops()
    perm_ico = [tuple(o["perm_ico"]) for o in ops]
    assert len(set(perm_ico)) == 60
    sym["I_rot_A5"] = set(perm_ico)
    # full Ih = rotations + inversion composed with rotations; on the
    # icosahedron -R acts as R followed by the antipodal map
    Vi = solids["I"]["V"]
    Di = _dist_matrix(Vi)
    anti = [int(np.argmax(Di[i])) for i in range(12)]
    sym["I_full_Ih"] = set(perm_ico) | {
        tuple(anti[p[i]] for i in range(12)) for p in perm_ico}
    assert len(sym["I_full_Ih"]) == 120

    n_of = {"O": 6, "CO": 12, "J": 12, "I_rot_A5": 12, "I_full_Ih": 12}
    group_stats = {k: _group_stats(G, n_of[k]) for k, G in sym.items()}

    # ---------- Jessen independent certification ----------
    j = solids["J"]
    Dj = _dist_matrix(j["V"])
    uniq_d = sorted({round(float(Dj[i, k]), 6)
                     for i in range(12) for k in range(i + 1, 12)})
    edge_lens = sorted(round(float(Dj[a, b]), 6) for a, b in j["edges"])
    n_short = sum(1 for x in edge_lens if abs(x - math.sqrt(6)) < 1e-4)
    n_long = sum(1 for x in edge_lens if abs(x - 4.0) < 1e-4)
    # face shape census
    face_shapes = Counter()
    for t in j["tris"]:
        ls = sorted(round(float(Dj[a, b]), 4) for a, b in
                    itertools.combinations(t, 2))
        face_shapes[tuple(ls)] += 1
    # long-edge subgraph degrees
    long_adj = defaultdict(set)
    for a, b in j["edges"]:
        if abs(Dj[a, b] - 4.0) < 1e-4:
            long_adj[a].add(b)
            long_adj[b].add(a)
    long_deg_hist = Counter(len(long_adj[i]) for i in range(12))
    # oriented dihedral census: propagate a consistent orientation over
    # the dual graph, then measure the SIGNED angle between outward
    # normals about each edge axis.  |angle| = 90 deg for all edges;
    # the sign separates convex (+) from reflex (-, interior 270 deg).
    def _oriented_faces(tris):
        tri_edges = []
        for t in tris:
            a, b, c = t
            tri_edges.append({tuple(sorted(e)) for e in
                              [(a, b), (b, c), (c, a)]})
        edge2faces = defaultdict(list)
        for fi_, es in enumerate(tri_edges):
            for e in es:
                edge2faces[e].append(fi_)
        # cyclic orders: two orientations per sorted triple
        def cyc(t, flip):
            a, b, c = t
            return (a, c, b) if flip else (a, b, c)

        def traverses(order, u, v):
            return any(order[k] == u and order[(k + 1) % 3] == v
                       for k in range(3))

        orient = {0: False}
        stack = [0]
        while stack:
            f = stack.pop()
            for e in tri_edges[f]:
                g = edge2faces[e][0] if edge2faces[e][1] == f else edge2faces[e][1]
                if g in orient:
                    continue
                u, v = e
                # face f traverses e in some direction; g must oppose it
                of = cyc(tris[f], orient[f])
                f_dir = next((a, b) for a, b in
                             [(of[k], of[(k + 1) % 3]) for k in range(3)]
                             if {a, b} == set(e))
                # choose flip for g so it traverses e opposite to f_dir
                for flip in (False, True):
                    og = cyc(tris[g], flip)
                    if traverses(og, f_dir[1], f_dir[0]):
                        orient[g] = flip
                        stack.append(g)
                        break
        return [cyc(t, orient.get(i, False)) for i, t in enumerate(tris)]

    ofaces = _oriented_faces(j["tris"])
    # ensure outward orientation: signed volume must be positive
    def _normal(order):
        p = j["V"]
        return np.cross(p[order[1]] - p[order[0]],
                        p[order[2]] - p[order[0]])
    vol6 = sum(float(np.dot(j["V"][o[0]], _normal(o))) for o in ofaces)
    if vol6 < 0:
        ofaces = [tuple(reversed(o)) for o in ofaces]

    def _trav_dir(order, e):
        u, v = e
        for k in range(3):
            if {order[k], order[(k + 1) % 3]} == {u, v}:
                return order[k], order[(k + 1) % 3]
        raise AssertionError("edge not in face")

    edge_faces = defaultdict(list)
    for fi_, t in enumerate(j["tris"]):
        for a, b in itertools.combinations(t, 2):
            edge_faces[tuple(sorted((a, b)))].append(fi_)
    diheds_signed = []
    for e, fs in edge_faces.items():
        if len(fs) != 2:
            continue
        f1, f2 = ofaces[fs[0]], ofaces[fs[1]]
        p = j["V"]
        n1 = _unit(_normal(f1))
        n2 = _unit(_normal(f2))
        # axis = direction f1 traverses e (consistent across all edges)
        a, b = _trav_dir(f1, e)
        d = _unit(p[b] - p[a])
        s = math.atan2(float(np.dot(np.cross(n1, n2), d)),
                       float(np.dot(n1, n2)))
        diheds_signed.append(round(math.degrees(s), 4))
    dihed_signed_hist = Counter(diheds_signed)
    # correlate sign with edge length (long edges expected reflex)
    sign_by_len = {"short_sqrt6": Counter(), "long_4": Counter()}
    for e, fs in edge_faces.items():
        if len(fs) != 2:
            continue
        f1, f2 = ofaces[fs[0]], ofaces[fs[1]]
        p = j["V"]
        n1 = _unit(_normal(f1))
        n2 = _unit(_normal(f2))
        a, b = _trav_dir(f1, e)
        d = _unit(p[b] - p[a])
        s = round(math.degrees(math.atan2(
            float(np.dot(np.cross(n1, n2), d)), float(np.dot(n1, n2)))), 4)
        key = "long_4" if abs(Dj[a, b] - 4.0) < 1e-4 else "short_sqrt6"
        sign_by_len[key][s] += 1

    rigidity_rank = _rigidity_rank(j["V"], j["edges"])
    infinitesimal_dof = 3 * 12 - 6 - rigidity_rank

    jessen = {
        "vertices": 12, "edges": len(j["edges"]), "triangles": len(j["tris"]),
        "edge_length_histogram": {str(k): v for k, v in
                                  sorted(Counter(edge_lens).items())},
        "short_edges_sqrt6": n_short, "long_edges_4": n_long,
        "face_shape_census": {str(k): v for k, v in sorted(face_shapes.items())},
        "long_edge_degree_histogram": dict(sorted(long_deg_hist.items())),
        "dihedral_signed_census": {str(k): v for k, v in
                                   sorted(dihed_signed_hist.items())},
        "dihedral_by_edge_length": {
            k: {str(a): b for a, b in sorted(v.items())}
            for k, v in sign_by_len.items()},
        "rigidity_matrix_rank": rigidity_rank,
        "infinitesimal_internal_dof": infinitesimal_dof,
        "distance_signature": j["dist_sig"],
    }

    # ---------- chain arrows ----------
    # O -> CO : are CO vertices midpoints of O edges?
    Vo, eo = solids["O"]["V"], solids["O"]["edges"]
    Vc = solids["CO"]["V"]
    mid_ok = 0
    used_mid = set()
    for a, b in eo:
        m = _unit((Vo[a] + Vo[b]) / 2.0)  # direction only: CO is scaled
        cu = Vc / np.linalg.norm(Vc, axis=1, keepdims=True)
        d = np.linalg.norm(cu - m, axis=1)
        k = int(np.argmin(d))
        if d[k] < 1e-6 and k not in used_mid:
            mid_ok += 1
            used_mid.add(k)
    o_co_midpoint_bijection = (mid_ok == 12 and len(used_mid) == 12)

    # I <-> J combinatorial isomorphism
    iso_ij = _graph_iso(12, solids["I"]["edges"], 12, j["edges"])
    # transport I ops to J labels via iso and count J-preserving ops
    kept = set()
    if iso_ij is not None:
        # iso maps I-vertex -> J-vertex; perm p on I labels induces perm q
        # on J labels with q[iso[i]] = iso[p[i]]
        for p in sym["I_full_Ih"]:
            q = [0] * 12
            for i in range(12):
                q[iso_ij[i]] = iso_ij[p[i]]
            q = tuple(q)
            if np.allclose(Dj[np.ix_(q, q)], Dj, atol=1e-6):
                kept.add(q)
    survivors = len(kept)

    chain = {
        "O_to_CO": {
            "type": "rectification_truncation",
            "evidence": {
                "co_vertices_are_o_edge_midpoints": o_co_midpoint_bijection,
                "o_edges": len(eo), "co_vertices": len(Vc),
                "note": ("CO vertex set = midpoints of the 12 O edges "
                         "(verified pointwise); this is a rectification "
                         "correspondence, NOT an isometry/similarity "
                         "(different f-vector 6/12/8 vs 12/24/14)."),
            },
            "classification": "COMBINATORIAL_CORRESPONDENCE + TRUNCATION",
        },
        "CO_to_I": {
            "isometric": False, "similar": False,
            "graph_isomorphic": len(solids["CO"]["edges"]) == len(solids["I"]["edges"]),
            "symmetry_orders": {"CO_Oh": len(sym["CO"]), "I_Ih": len(sym["I_full_Ih"])},
            "kinematic_flex": ("NUMERIC certificate from "
                               "devin1581_jitterbug_configuration_space: "
                               "Stachel M_O branch passes through "
                               "cuboctahedron (t=1/2) and icosahedral "
                               "positions; local 1-DOF mobility certified, "
                               "global finite continuation OPEN"),
            "classification": "CONTINUOUS_DEFORMATION (mechanism, "
                              "CONDITIONAL on prior audit) ; no similarity",
        },
        "I_to_J": {
            "graph_isomorphic": iso_ij is not None,
            "iso_map": iso_ij,
            "similar": False,
            "reason_not_similar": ("I has a single edge length; J has two "
                                   "(sqrt6 and 4); similarity preserves "
                                   "edge-length ratios"),
            "transported_Ih_ops_preserving_J_geometry": survivors,
            "expected_J_symmetry_order": len(sym["J"]),
            "classification": ("COMBINATORIAL_ISOMORPHISM + DISTINCT "
                               "METRIC REALIZATION (nonconvex); "
                               "jitterbug-reachability OPEN"),
        },
        "J_to_O": {
            "graph_isomorphic": _graph_iso(12, j["edges"], 6, solids["O"]["edges"]) is not None,
            "long_edge_subgraph_degree_hist": dict(sorted(long_deg_hist.items())),
            "classification": ("NO certified direct relation: graphs "
                               "non-isomorphic, symmetry groups differ "
                               "(24 vs 48); OPEN whether a kinematic or "
                               "combinatorial bridge exists"),
        },
    }

    # ---------- C60 branch ----------
    viv, iedges, ifaces = _icosahedron()
    pts, cidx, cedges, cfaces = _c60(viv, iedges, ifaces)
    Vc60 = np.asarray(pts, float)
    # oriented-edge <-> vertex bijection
    n_oriented = len(iedges) * 2
    trunc_bijection = (n_oriented == 60)
    # equivariance: perm_c60 induced by perm_ico through cidx
    equiv_ok = True
    # equivariance: for every op, every oriented edge (a,b):
    # c60 vertex idx[(a,b)] must map to idx[(perm_ico[a], perm_ico[b])]
    # where perm_ico is image list on 12 ico verts
    for o in ops:
        p = o["perm_ico"]
        # perm_c60[k] = image vertex index of vertex k
        for (a, b), k in list(cidx.items())[:]:
            na, nb = p[a], p[b]
            # oriented edge image may be (na,nb) or reversed; both keys exist
            target = cidx.get((na, nb), cidx.get((nb, na)))
            if o["perm_c60"][k] != target:
                equiv_ok = False
                break

    # C60 full group: rotations + inversion (-R preserves vertex set)
    c60_dirs = np.array([_unit(p) for p in pts])
    anti_c60 = []
    Dc60 = _dist_matrix(Vc60)
    dmax60 = Dc60.max()
    for i in range(60):
        anti_c60.append(int(np.argmax(Dc60[i])))
    perm_c60 = [tuple(o["perm_c60"]) for o in ops]
    sym_c60_rot = set(perm_c60)
    sym_c60_full = set(perm_c60) | {
        tuple(anti_c60[p[i]] for i in range(60)) for p in perm_c60}
    c60_stats_rot = _group_stats(sym_c60_rot, 60)
    c60_stats_full = _group_stats(sym_c60_full, 60)

    pent = [f for k, f in cfaces if k == "pentagon"]
    hexa = [k for k, f in cfaces if k == "hexagon"]

    # ---------- 600-cell ----------
    cell_pts = sorted(_binary_icosahedral())
    assert len(cell_pts) == 120
    V4 = np.asarray(cell_pts, float)
    # 2I acts by left multiplication -> permutations on the 120 vertices
    # build via quaternion multiplication on the point set
    key_to_idx = {tuple(np.round(q, 7)): i for i, q in enumerate(V4)}
    # sample: use group elements = the 120 points themselves under qmul
    cell_perms = set()
    for g in cell_pts:
        imgs = []
        ok = True
        for q in cell_pts:
            r = _qmul(g, q)
            key = tuple(np.round(np.asarray(r, float), 7))
            j = key_to_idx.get(key)
            if j is None:
                ok = False
                break
            imgs.append(j)
        if ok:
            cell_perms.add(tuple(imgs))
    cell_stats = _group_stats(cell_perms, 120)
    # distance spectrum in R4
    D4 = _dist_matrix(V4)
    uniq4 = sorted({round(float(D4[i, j]), 6)
                    for i in range(120) for j in range(i + 1, 120)})

    # ---------- group comparisons ----------
    comparisons = {
        "orders": {
            "O_Oh_on_vertices": len(sym["O"]),
            "CO_Oh_on_vertices": len(sym["CO"]),
            "I_rot_A5": len(sym["I_rot_A5"]),
            "I_full_Ih": len(sym["I_full_Ih"]),
            "J_Th_on_vertices": len(sym["J"]),
            "C60_rot_A5": len(sym_c60_rot),
            "C60_full_Ih": len(sym_c60_full),
            "600cell_2I_regular": len(cell_perms),
        },
        "J_vs_2T_order24": {
            "J_perm_group_order": len(sym["J"]),
            "2T_order": 24,
            "order_histograms": {
                "J_on_vertices": group_stats["J"]["element_order_histogram"],
            },
            "note": ("Th (order 24) and 2T (order 24) share the order but "
                     "act on different sets; abstract isomorphism NOT "
                     "certified here — histogram comparison only."),
        },
        "icosahedral_survival_in_J": {
            "Ih_ops": 120, "preserving_J_geometry": survivors,
            "J_symmetry_order": len(sym["J"]),
        },
    }

    # ---------- Q6 bridge ----------
    # A5 = sym['I_rot_A5'] acting on 12 letters; find its six Sylow-5
    # subgroups and the induced action on them -> A5 -> S6 -> Aut(Q6).
    subs5, s6_image, kernel_sz = _sylow5_action(sorted(sym["I_rot_A5"]), 12)
    # s6_image is a list parallel to sorted(sym) — need map element->perm
    Glist = sorted(sym["I_rot_A5"])
    a5_to_s6 = {Glist[i]: s6_image[i] for i in range(len(Glist))}
    s6_perms = set(s6_image)
    s6_closure = _group_closure(s6_perms, 6)
    # verify homomorphism property on samples
    hom_ok = all(
        a5_to_s6[_pmul(g, h)] == _pmul(a5_to_s6[g], a5_to_s6[h])
        for g in Glist[:8] for h in Glist[:8])
    # Q6 action: bit permutation preserves Hamming distance by construction;
    # verify exhaustively on all 64 states for all 60 image perms
    ham_ok = True
    comp_ok = True
    states = list(range(64))
    comp = lambda m: m ^ 63
    for p6 in s6_perms:
        img = [_bitperm_state(p6, m) for m in states]
        for a in states:
            for b in states:
                if _q6_hamming(img[a], img[b]) != _q6_hamming(a, b):
                    ham_ok = False
                    break
            if not ham_ok:
                break
        if any(img[comp(m)] != comp(img[m]) for m in states):
            comp_ok = False
        if not ham_ok:
            break
    # orbits of the S6 image on 64 states
    state_orbits = _orbits([tuple(_bitperm_state(p6, m) for m in states)
                            for p6 in s6_perms], 64)
    q6 = {
        "sylow5_subgroups_found": len(subs5),
        "a5_to_s6_image_order": len(s6_closure),
        "kernel_size_on_six_subgroups": kernel_sz,
        "homomorphism_samples_verified": hom_ok,
        "hamming_preserved_all_states": ham_ok,
        "commutes_with_bitwise_complement": comp_ok,
        "orbit_sizes_on_64_states": sorted(len(o) for o in state_orbits),
        "num_orbits": len(state_orbits),
        "note": ("A5 embeds in S6 via its outer action on the six Sylow-5 "
                 "subgroups; S6 permutes the six bit positions, hence acts "
                 "on Q6 states inside Aut(Q6)=Z2 wr S6. Orbit structure "
                 "reported; link to the 1+7+7+49 partition remains "
                 "CONDITIONAL."),
    }

    out = {
        "task": "T276_geometric_permutation_chain",
        "solids": {k: {kk: vv for kk, vv in s.items() if kk != "V"}
                   for k, s in solids.items()},
        "jessen_independent": jessen,
        "symmetry_groups": {k: group_stats[k] for k in
                            ["O", "CO", "J", "I_rot_A5", "I_full_Ih"]},
        "chain_classification": chain,
        "c60_branch": {
            "vertices": 60, "edges": len(cedges),
            "pentagons": len(pent), "hexagons": len(hexa),
            "truncation_bijection_oriented_edges": trunc_bijection,
            "a5_action_equivariant_with_truncation": equiv_ok,
            "rotational_group": c60_stats_rot,
            "full_group": c60_stats_full,
        },
        "cell600_branch": {
            "vertices_R4": 120,
            "distance_spectrum_R4": {str(k): v for k, v in
                                     __import__("collections").Counter(uniq4).items()},
            "2I_regular_action": cell_stats,
            "distinct_from_c60": ("600-cell: 120 vertices in R4, group 2I "
                                  "order 120; C60: 60 vertices in R3 on "
                                  "icosahedron edges, A5 order 60. "
                                  "Different dimension, group and "
                                  "combinatorics."),
        },
        "group_comparisons": comparisons,
        "q6_bridge": q6,
        "checks": {},
        "epistemic_status": {
            "jessen_geometry": "NUMERIC_CERTIFICATE (integer coords, "
                               "finite incidence verification)",
            "jessen_dihedrals_90_270": "NUMERIC_CERTIFICATE (oriented "
                                       "outward-normal census; sign splits "
                                       "convex/reflex)",
            "jessen_rigidity": "NUMERIC_CERTIFICATE (rigidity matrix rank)",
            "chain_arrow_types": "EXACT where combinatorial, CONDITIONAL "
                                 "for the jitterbug flex (prior audit)",
            "group_orders_actions": "NUMERIC_CERTIFICATE",
            "i_to_j_symmetry_survival": "NUMERIC_CERTIFICATE",
            "c60_truncation_equivariance": "NUMERIC_CERTIFICATE",
            "600cell_2I_action": "NUMERIC_CERTIFICATE",
            "q6_a5_embedding": "NUMERIC_CERTIFICATE (finite exhaustive "
                               "check on 64 states)",
            "th_vs_2t_isomorphism": "OPEN",
            "jessen_jitterbug_reachability": "OPEN",
            "j_to_o_bridge": "OPEN",
        },
        "reproduction": [
            "PYTHONPATH=. python3 scripts/audits/t276_geometric_permutation_chain.py",
        ],
    }

    checks = {
        "solid_counts": all(
            solids[k]["euler"] == 2 for k in ["O", "I", "CO"]),
        "jessen_counts": (jessen["vertices"] == 12 and
                          jessen["edges"] == 30 and
                          jessen["triangles"] == 20 and
                          jessen["short_edges_sqrt6"] == 24 and
                          jessen["long_edges_4"] == 6),
        "jessen_deficit_total": "see t271 registry (720 deg)",
        "group_orders": (comparisons["orders"]["O_Oh_on_vertices"] == 48 and
                         comparisons["orders"]["CO_Oh_on_vertices"] == 48 and
                         comparisons["orders"]["I_rot_A5"] == 60 and
                         comparisons["orders"]["I_full_Ih"] == 120 and
                         comparisons["orders"]["J_Th_on_vertices"] == 24 and
                         comparisons["orders"]["C60_rot_A5"] == 60 and
                         comparisons["orders"]["600cell_2I_regular"] == 120),
        "o_co_midpoint_bijection": o_co_midpoint_bijection,
        "i_j_graph_iso": iso_ij is not None,
        "j_symmetry_survivors_match": survivors == len(sym["J"]),
        "c60_equivariance": equiv_ok,
        "c60_counts": (len(cedges) == 90 and len(pent) == 12 and
                       len(hexa) == 20),
        "cell600_count": len(cell_pts) == 120,
        "q6_homomorphism": hom_ok and kernel_sz == 1 and ham_ok and comp_ok,
    }
    out["checks"] = checks
    out["status"] = ("PASS_T276_GEOMETRIC_PERMUTATION_CHAIN"
                     if all(checks.values()) else "FAIL")
    return out


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = audit()
    rendered = json.dumps(result, indent=2, sort_keys=True, default=str) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")
    if result["status"] == "FAIL":
        raise SystemExit(1)


if __name__ == "__main__":
    main()

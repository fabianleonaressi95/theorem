#!/usr/bin/env python3
"""Volumetric collision certification for the Extended Jitterbug branch.

Upgrades the landmark-point proxy to geometric primitives:

  HEX_f (8)  : convex hexagonal plate = 6 cyclic vertices (3 edge
                midpoints M + 3 Cardan points C), zero thickness.
  VC_{f,a}24 : Cardan arm = segment C -> V.
  DAP_e (12) : degenerate link modelled as point at M_e (physical
                extent unspecified in rev. 0.3 -> parametric radius rho).
  VTX_v (6)  : hub modelled as point at V (parametric radius rho).

Checks per configuration:
  * segment-segment exact distance (Ericson) for all pairs of
    primitives from DIFFERENT bodies;
  * segment-vs-hexagon-interior piercing (own-face anchor excluded);
  * hexagon-vs-hexagon convex polygon distance (edge-edge + vertex
    projection inside polygon);
  * point primitives (DAP, VTX) vs segments and hexagon interiors.

Pairs sharing a joint anchor (same physical point: M_e, C_{f,a}, V_v)
are excluded — they are intentionally coincident at every configuration.

Sampling: the 43 certified branch configurations plus linear midpoints
in q-space (residual-checked).  This is dense-sampling certification,
NOT interval arithmetic — stated explicitly.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import scripts.audit_jitterbug_extended_kinematic_closure as KC
from scripts.audit_jitterbug_octahedron_face_midpoint_kinematics import (
    EDGE_MID, EDGES, FACES, FACE_DATA, VERTS, face_edges,
)

TOL = 1e-9


# ------------------------------------------------------- primitives ----
def _hex_local_order():
    """Cyclic order of the 6 hexagon vertices per face, in body-local
    (= reference world) coords.  Returns list per face of 6 local
    points, ordered by azimuth in the face plane."""
    orders = []
    for fi in range(8):
        fd = FACE_DATA[fi]
        pts = []
        tags = []
        for e in face_edges(fi):
            pts.append(EDGE_MID[e])
            tags.append(("M", e))
        for vi in FACES[fi]:
            # Cardan point for (face, vertex): find via KC._C_of
            pts.append(KC._C_of[(fi, vi)])
            tags.append(("C", fi, vi))
        cen = sum(pts) / 6.0
        ex, ey = fd["ex"], fd["ey"]

        def az(p):
            w = p - cen
            return np.arctan2(np.dot(w, ey), np.dot(w, ex))

        order = sorted(range(6), key=lambda i: az(pts[i]))
        orders.append({"pts": [np.asarray(pts[i], float) for i in order],
                       "tags": [tags[i] for i in order]})
    return orders


HEX_ORDER = _hex_local_order()


def _vc_arms():
    """24 VC arms: (body, p_C_local, p_V_local, anchor_C, anchor_V)."""
    arms = []
    for (fi, ax), b in KC.VC.items():
        k = KC.AXES.index(ax)
        vi = FACES[fi][k]
        arms.append({"body": b, "C": KC._C_of[(fi, vi)],
                     "V": VERTS[vi],
                     "aC": ("C", fi, vi), "aV": ("V", vi)})
    return arms


VC_ARMS = _vc_arms()


def body_primitives(poses):
    """World-space primitives for one configuration.

    Returns dict with:
      hex_polys: list of 8 dicts {verts(6,3), edges(6 seg pairs),
                                 normal, anchors per vertex}
      segs: list of {p0,p1,body,anchors(frozenset)}  (hex edges + VC arms)
      points: list of {p,body,anchor}  (DAP at M_e, VTX at V)
    """
    hex_polys = []
    segs = []
    points = []
    # hexagons
    for fi in range(8):
        R, t = poses[KC.HEX[fi]]
        ho = HEX_ORDER[fi]
        V6 = np.array([R @ p + t for p in ho["pts"]])
        n_f = R @ FACE_DATA[fi]["n"]
        edges = []
        anchors = []
        for i in range(6):
            a_tag = ho["tags"][i]
            b_tag = ho["tags"][(i + 1) % 6]
            edges.append((V6[i], V6[(i + 1) % 6]))
            anchors.append((a_tag, b_tag))
            segs.append({"p0": V6[i], "p1": V6[(i + 1) % 6],
                         "body": fi, "anchors": frozenset([a_tag, b_tag])})
        hex_polys.append({"verts": V6, "edges": edges,
                          "anchors": anchors, "normal": n_f})
    # VC arms
    for arm in VC_ARMS:
        R, t = poses[arm["body"]]
        p0 = R @ np.asarray(arm["C"], float) + t
        p1 = R @ np.asarray(arm["V"], float) + t
        segs.append({"p0": p0, "p1": p1, "body": arm["body"],
                     "anchors": frozenset([arm["aC"], arm["aV"]])})
    # DAP points (at M_e) and VTX points (at V)
    for e in EDGES:
        b = KC.DAP[e]
        R, t = poses[b]
        points.append({"p": R @ EDGE_MID[e] + t, "body": b,
                       "anchor": ("M", e)})
    for vi in range(6):
        b = KC.VTX[vi]
        R, t = poses[b]
        points.append({"p": R @ VERTS[vi] + t, "body": b,
                       "anchor": ("V", vi)})
    return {"hex": hex_polys, "segs": segs, "points": points}


# ------------------------------------------------------ distances ------
def seg_seg_dist(p1, q1, p2, q2):
    """Exact min distance between segments p1q1 and p2q2 (Ericson)."""
    d1 = q1 - p1
    d2 = q2 - p2
    r = p1 - p2
    a = float(d1 @ d1)
    e = float(d2 @ d2)
    f = float(d2 @ r)
    if a <= TOL and e <= TOL:
        return float(np.linalg.norm(r))
    if a <= TOL:
        s = 0.0
        t = np.clip(f / e, 0.0, 1.0)
    else:
        c = float(d1 @ r)
        if e <= TOL:
            t = 0.0
            s = np.clip(-c / a, 0.0, 1.0)
        else:
            b = float(d1 @ d2)
            den = a * e - b * b
            s = np.clip((b * f - c * e) / den, 0.0, 1.0) if den > TOL else 0.0
            t = (b * s + f) / e
            if t < 0.0:
                t = 0.0
                s = np.clip(-c / a, 0.0, 1.0)
            elif t > 1.0:
                t = 1.0
                s = np.clip((b - c) / a, 0.0, 1.0)
    c1 = p1 + d1 * s
    c2 = p2 + d2 * t
    return float(np.linalg.norm(c1 - c2))


def point_seg_dist(p, a, b):
    ab = b - a
    den = float(ab @ ab)
    t = 0.0 if den <= TOL else float(np.clip(((p - a) @ ab) / den, 0, 1))
    return float(np.linalg.norm(p - (a + ab * t)))


def _point_in_convex_poly2d(p, verts, normal):
    """Barycentric/sign test: is p inside convex polygon verts (coplanar)?"""
    n = len(verts)
    signs = []
    for i in range(n):
        e = verts[(i + 1) % n] - verts[i]
        cr = np.cross(e, p - verts[i])
        s = float(cr @ normal)
        if abs(s) > 1e-9:
            signs.append(np.sign(s))
    return len(set(signs)) <= 1


def seg_poly_dist(p0, p1, poly):
    """Distance segment -> convex hexagon plate (zero thickness).

    Returns (dist, piercing_flag): piercing = segment crosses the
    polygon interior at a point NOT coincident with a shared anchor.
    """
    V = poly["verts"]
    n = poly["normal"]
    n = n / np.linalg.norm(n)
    # plane intersection
    d0 = float((p0 - V[0]) @ n)
    d1 = float((p1 - V[0]) @ n)
    piercing = False
    pierce_pt = None
    if abs(d0) < 1e-9 and abs(d1) < 1e-9:
        # coplanar: overlap iff projections intersect polygon
        for i in range(6):
            if seg_seg_dist(p0, p1, V[i], V[(i + 1) % 6]) < 1e-9:
                return 0.0, True, None
        # segment entirely inside polygon?
        if _point_in_convex_poly2d(p0, V, n):
            return 0.0, True, p0
    elif d0 * d1 < 0:
        t = d0 / (d0 - d1)
        pt = p0 + (p1 - p0) * t
        if _point_in_convex_poly2d(pt, V, n):
            piercing = True
            pierce_pt = pt
    # edge distances
    dmin = min(seg_seg_dist(p0, p1, V[i], V[(i + 1) % 6])
               for i in range(6))
    # endpoint-to-polygon (projection inside -> perpendicular distance)
    for p in (p0, p1):
        w = p - V[0]
        dist_plane = abs(float(w @ n))
        proj = p - n * float(w @ n)
        if _point_in_convex_poly2d(proj, V, n):
            dmin = min(dmin, dist_plane)
    return dmin, piercing, pierce_pt


def poly_poly_dist(P, Q):
    """Min distance between two convex hexagonal plates."""
    dmin = np.inf
    # edge-edge
    for i in range(6):
        for j in range(6):
            d = seg_seg_dist(P["edges"][i][0], P["edges"][i][1],
                             Q["edges"][j][0], Q["edges"][j][1])
            dmin = min(dmin, d)
    # vertex-to-other-polygon (projection inside)
    for Vset, poly in ((P["verts"], Q), (Q["verts"], P)):
        n = poly["normal"] / np.linalg.norm(poly["normal"])
        for p in Vset:
            dist_plane = abs(float((p - poly["verts"][0]) @ n))
            proj = p - n * float((p - poly["verts"][0]) @ n)
            if _point_in_convex_poly2d(proj, poly["verts"], n):
                dmin = min(dmin, dist_plane)
    # piercing checks BOTH directions
    for Pp, Qq in ((P, Q), (Q, P)):
        for i in range(6):
            d, pierce, _ = seg_poly_dist(Pp["edges"][i][0],
                                         Pp["edges"][i][1], Qq)
            if pierce:
                return 0.0
            dmin = min(dmin, d)
    return float(dmin)


def point_poly_dist(p, poly):
    """Distance point -> convex hexagon plate (0 if inside)."""
    V = poly["verts"]
    n = poly["normal"] / np.linalg.norm(poly["normal"])
    w = p - V[0]
    dist_plane = abs(float(w @ n))
    proj = p - n * float(w @ n)
    if _point_in_convex_poly2d(proj, V, n):
        return dist_plane
    return min(point_seg_dist(p, V[i], V[(i + 1) % 6]) for i in range(6))


# -------------------------------------------------------- audit --------
def collision_audit(prim):
    """Min distances over all non-joint-connected primitive pairs.

    Returns dict of minima and argmin descriptions.
    """
    out = {"seg_seg": (np.inf, None), "seg_hex": (np.inf, None),
           "hex_hex": (np.inf, None), "pt_seg": (np.inf, None),
           "pt_hex": (np.inf, None), "pierce": []}
    segs = prim["segs"]
    hexes = prim["hex"]
    points = prim["points"]
    # face index of a body: bodies 0-7 are HEX with fi=body; VC arms get
    # their own face via VC map; DAP/VTX points handled separately.
    body_face = {fi: fi for fi in range(8)}
    for (fi, ax), b in KC.VC.items():
        body_face[b] = fi
    # --- segment pairs (hex edges + VC arms), different bodies ---
    for i in range(len(segs)):
        for j in range(i + 1, len(segs)):
            s1, s2 = segs[i], segs[j]
            if s1["body"] == s2["body"]:
                continue
            if s1["anchors"] & s2["anchors"]:
                continue
            d = seg_seg_dist(s1["p0"], s1["p1"], s2["p0"], s2["p1"])
            if d < out["seg_seg"][0]:
                out["seg_seg"] = (d, (s1["body"], s2["body"],
                                      tuple(sorted(s1["anchors"])),
                                      tuple(sorted(s2["anchors"]))))
    # --- each segment vs each hexagon interior ---
    for s in segs:
        for fi, hp in enumerate(hexes):
            if s["body"] == fi:
                continue  # hex edge vs its own plate
            # world positions of hexagon vertices sharing a joint anchor
            # with this segment (legitimate contact points)
            shared_pts = []
            for k in range(6):
                vt = {hp["anchors"][k][0], hp["anchors"][k][1]}
                if vt & s["anchors"]:
                    shared_pts.append(hp["verts"][k])
            shared = bool(shared_pts)
            d2, pierce, pierce_pt = seg_poly_dist(s["p0"], s["p1"], hp)
            if pierce:
                # piercing away from shared anchors = real collision;
                # piercing AT a shared anchor is the joint itself
                if pierce_pt is None:
                    far = not shared_pts          # coplanar overlap
                else:
                    far = all(np.linalg.norm(pierce_pt - sp) > 1e-6
                              for sp in shared_pts)
                if far:
                    out["pierce"].append((s["body"], fi))
                    d2 = 0.0
            if shared:
                # distance ~0 at the shared anchor is legitimate; only a
                # real piercing counts
                continue
            if d2 < out["seg_hex"][0]:
                out["seg_hex"] = (d2, (s["body"], fi))
    # --- hexagon pairs ---
    for i in range(8):
        for j in range(i + 1, 8):
            # adjacent faces share an M_e anchor -> edge pairs incident
            # to it are excluded inside seg_seg via anchors, but polygon
            # distance must ignore shared vertex: check shared anchors
            shared = set()
            for k in range(6):
                for tg in (hexes[i]["anchors"][k][0],
                           hexes[i]["anchors"][k][1]):
                    for l in range(6):
                        for ug in (hexes[j]["anchors"][l][0],
                                   hexes[j]["anchors"][l][1]):
                            if tg == ug:
                                shared.add(tg)
            if not shared:
                d = poly_poly_dist(hexes[i], hexes[j])
            else:
                # adjacent faces: only non-adjacent edge pairs +
                # vertex projections not at shared anchor
                d = _adjacent_poly_dist(hexes[i], hexes[j], shared)
            if d < out["hex_hex"][0]:
                out["hex_hex"] = (d, (i, j, sorted(shared)))
    # --- points vs segments / hexagons ---
    for pt in points:
        for s in segs:
            if pt["anchor"] in s["anchors"]:
                continue
            # also skip if point body == seg body
            if pt["body"] == s["body"]:
                continue
            d = point_seg_dist(pt["p"], s["p0"], s["p1"])
            if d < out["pt_seg"][0]:
                out["pt_seg"] = (d, (pt["body"], s["body"], pt["anchor"]))
        for fi, hp in enumerate(hexes):
            if pt["body"] == fi:
                continue
            # skip if the point anchor is a vertex of this hexagon
            if any(pt["anchor"] in (a, b)
                   for a, b in hp["anchors"]):
                continue
            d = point_poly_dist(pt["p"], hp)
            if d < out["pt_hex"][0]:
                out["pt_hex"] = (d, (pt["body"], fi, pt["anchor"]))
    return out


def _adjacent_poly_dist(P, Q, shared):
    """Polygon distance for faces sharing anchor vertices: edge pairs
    incident to a shared anchor are skipped; vertex projections at a
    shared anchor skipped."""
    dmin = np.inf
    for i in range(6):
        ai = {P["anchors"][i][0], P["anchors"][i][1]}
        for j in range(6):
            aj = {Q["anchors"][j][0], Q["anchors"][j][1]}
            if ai & aj & shared:
                continue
            if ai & aj:  # share any anchor -> joint-connected
                continue
            d = seg_seg_dist(P["edges"][i][0], P["edges"][i][1],
                             Q["edges"][j][0], Q["edges"][j][1])
            dmin = min(dmin, d)
    for Vset, poly, vtags in ((P["verts"], Q, P["anchors"]),
                              (Q["verts"], P, Q["anchors"])):
        n = poly["normal"] / np.linalg.norm(poly["normal"])
        for vi, p in enumerate(Vset):
            tags = set(vtags[vi])
            if tags & shared:
                continue
            dist_plane = abs(float((p - poly["verts"][0]) @ n))
            proj = p - n * float((p - poly["verts"][0]) @ n)
            if _point_in_convex_poly2d(proj, poly["verts"], n):
                dmin = min(dmin, dist_plane)
    # piercing checks BOTH directions; a pierce counts only if the
    # crossing point is far from shared anchors (the joint itself)
    shared_pts = []
    for Vset, vtags in ((P["verts"], P["anchors"]), (Q["verts"], Q["anchors"])):
        for vi, p in enumerate(Vset):
            if set(vtags[vi]) & shared:
                shared_pts.append(p)
    for Pp, Qq, Panchors in ((P, Q, P["anchors"]), (Q, P, Q["anchors"])):
        for i in range(6):
            etags = {Panchors[i][0], Panchors[i][1]}
            edge_shared = bool(etags & shared)
            d, pierce, pierce_pt = seg_poly_dist(
                Pp["edges"][i][0], Pp["edges"][i][1], Qq)
            if pierce:
                far = pierce_pt is None or all(
                    np.linalg.norm(pierce_pt - sp) > 1e-6
                    for sp in shared_pts)
                if far:
                    return 0.0
            if edge_shared:
                continue  # joint-connected edge: distance ~0 legit
            if not pierce:
                dmin = min(dmin, d)
    return float(dmin)


def load_branch_qs(path="/tmp/jitterbug_branch_hist.npz", refine=True):
    d = np.load(path)
    qs = [q for q in d["qs"]]
    arcs = list(d["arc"])
    if refine:
        # linear midpoints in q-space; keep only if closure residual OK
        extra = []
        for i in range(len(qs) - 1):
            qm = 0.5 * (qs[i] + qs[i + 1])
            r = np.linalg.norm(KC.phi(qm))
            if r < 1e-7:
                extra.append((0.5 * (arcs[i] + arcs[i + 1]), qm))
        merged = sorted(list(zip(arcs, qs)) + extra, key=lambda t: t[0])
        arcs = [t[0] for t in merged]
        qs = [t[1] for t in merged]
        print(f"branch samples: {len(qs)} (midpoint residuals < 1e-7)")
    return arcs, qs


def run():
    arcs, qs = load_branch_qs()
    print(f"== volumetric collision audit: {len(qs)} configs, "
          f"arc {arcs[0]:.3f}..{arcs[-1]:.3f} ==")
    worst = {"seg_seg": (np.inf, None), "seg_hex": (np.inf, None),
             "hex_hex": (np.inf, None), "pt_seg": (np.inf, None),
             "pt_hex": (np.inf, None)}
    n_pierce = 0
    series = []
    for k, (a, q) in enumerate(zip(arcs, qs)):
        prim = body_primitives(KC.unpack(q))
        res = collision_audit(prim)
        n_pierce += len(res["pierce"])
        gmin = min(res[k2][0] for k2 in
                   ("seg_seg", "seg_hex", "hex_hex", "pt_seg", "pt_hex"))
        series.append(gmin)
        for key in worst:
            if res[key][0] < worst[key][0]:
                worst[key] = (res[key][0], (a,) + tuple(res[key][1])
                              if res[key][1] else (a,))
        if k % 10 == 0:
            print(f"  arc {a:6.3f} gmin {gmin:9.4f} "
                  f"pierces {len(res['pierce'])}")
    series = np.array(series)
    print("\n== minima along branch ==")
    for key, (d, info) in worst.items():
        print(f"  {key}: {d:.5f} mm  at {info}")
    print(f"  global min: {series.min():.5f} mm at arc "
          f"{arcs[int(series.argmin())]:.3f}")
    print(f"  total piercings: {n_pierce}")
    print("  NOTE: dense sampling + exact segment distances; "
          "interval-arithmetic certification NOT performed.")
    print("  DAP/VTX modelled as points (extent unspecified).")
    np.savez("/tmp/jitterbug_collisions.npz", arc=np.array(arcs),
             gmin=series)


if __name__ == "__main__":
    run()

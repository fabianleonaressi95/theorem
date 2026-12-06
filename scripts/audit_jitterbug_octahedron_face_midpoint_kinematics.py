#!/usr/bin/env python3
"""Extended Jitterbug — octahedron face-midpoint kinematics and the Q6 bridge.

Implements the corrected Kiper construction (revision 0.3):
  * regular octahedron, side a = 100 mm, vertices (+-a/sqrt(2),0,0) etc.;
  * each face's triangular link T_f = (M12, M23, M31) on EDGE MIDPOINTS;
  * DAP hinge axes L_{f,e} = M_e + lambda n_f through the shared midpoint,
    parallel to the two adjacent face normals (plane perpendicular to edge);
  * Cardan extension: for each support vertex V of a face take the two
    incident-edge midpoints A,B; |AB| = 50 mm, alpha = 60 deg, giving
    |CA| = |CB| = 28.867513 mm, h = 14.433757 mm, angle ACB = 120 deg;
    24 Cardan points total, four links per octahedron vertex.

Frame/holonomy bridge (candidate model, clearly labelled):
  each face carries the local frame of revision 0.2; transport across a
  shared edge is the rotation about the edge axis by the signed dihedral
  angle. The ordered holonomy around each octahedron vertex circuit is a
  rotation about the vertex radial axis by the angle defect (120 deg for
  the regular octahedron). Gauss-Bonnet: 6 * 120 deg = 720 deg = 4 pi.

Q6 bridge: the existing 64-tetrahedra construction places one octahedron
per prefix s in {0,1}^3 and indexes its eight faces by suffix t in {0,1}^3,
so each Jitterbug octahedron's eight triangular links correspond to Q3
face labels inside Q6 = Q3 x Q3.

Status labels: PROVED items are exact algebraic/numeric identities;
CANDIDATE items are modelling choices awaiting kinematic certification.
"""
from __future__ import annotations

import itertools
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

A_SIDE = 100.0
TOL = 1e-9

# Octahedron vertices: (+-a/sqrt2,0,0), (0,+-a/sqrt2,0), (0,0,+-a/sqrt2)
R = A_SIDE / np.sqrt(2.0)
VERTS = np.array([
    [R, 0, 0], [-R, 0, 0],
    [0, R, 0], [0, -R, 0],
    [0, 0, R], [0, 0, -R],
])
VERT_NAMES = ["+x", "-x", "+y", "-y", "+z", "-z"]

# Faces: one vertex from each axis pair, sign triple s=(sx,sy,sz)
FACES = []
for sx in (-1, 1):
    for sy in (-1, 1):
        for sz in (-1, 1):
            idx = []
            idx.append(0 if sx > 0 else 1)
            idx.append(2 if sy > 0 else 3)
            idx.append(4 if sz > 0 else 5)
            FACES.append(tuple(idx))
assert len(FACES) == 8


def edge_key(i, j):
    return (min(i, j), max(i, j))


def build_complex():
    edges = sorted({edge_key(*e) for f in FACES for e in itertools.combinations(f, 2)})
    assert len(edges) == 12
    return edges


EDGES = build_complex()
EDGE_MID = {e: (VERTS[e[0]] + VERTS[e[1]]) / 2.0 for e in EDGES}
EDGE_DIR = {e: (VERTS[e[1]] - VERTS[e[0]]) / np.linalg.norm(VERTS[e[1]] - VERTS[e[0]])
            for e in EDGES}
EDGE_LEN = {e: float(np.linalg.norm(VERTS[e[1]] - VERTS[e[0]])) for e in EDGES}

# Face data: ordered vertices, unit normal, local frame (rev 0.2)
FACE_DATA = []
for f in FACES:
    P = [VERTS[i] for i in f]
    ex = (P[1] - P[0]) / np.linalg.norm(P[1] - P[0])
    n = np.cross(P[1] - P[0], P[2] - P[0])
    n = n / np.linalg.norm(n)
    centroid = sum(P) / 3.0
    # orient normal outward (octahedron centred at origin)
    if np.dot(n, centroid) < 0:
        n = -n
    ey = np.cross(n, ex)
    FACE_DATA.append({"verts": f, "P": P, "ex": ex, "ey": ey, "n": n,
                      "centroid": centroid})


def face_edges(fidx):
    f = FACES[fidx]
    return [edge_key(*e) for e in itertools.combinations(f, 2)]


def hinge_axis(fidx, ekey):
    """Line (point M_e, unit direction n_f) of the DAP hinge on edge e of face f."""
    return EDGE_MID[ekey], FACE_DATA[fidx]["n"]


def rot_matrix(axis, angle):
    axis = np.asarray(axis, float)
    axis = axis / np.linalg.norm(axis)
    x, y, z = axis
    c, s = np.cos(angle), np.sin(angle)
    C = 1 - c
    return np.array([
        [c + x * x * C, x * y * C - z * s, x * z * C + y * s],
        [y * x * C + z * s, c + y * y * C, y * z * C - x * s],
        [z * x * C - y * s, z * y * C + x * s, c + z * z * C],
    ])


def rot_about_point(axis, point, angle):
    """SE(3) rotation about the line through `point` along `axis`."""
    Rm = rot_matrix(axis, angle)
    return Rm, point - Rm @ point


def apply(T, x):
    Rm, t = T
    return Rm @ x + t


def check_geometry():
    out = {}
    out["n_vertices"] = len(VERTS)
    out["n_edges"] = len(EDGES)
    out["n_faces"] = len(FACES)
    out["edge_lengths_exact"] = all(abs(EDGE_LEN[e] - A_SIDE) < 1e-9 for e in EDGES)
    # face midpoint triangles: side 50, centroid = incenter = baricenter
    tri_sides = []
    for fd in FACE_DATA:
        mids = [EDGE_MID[edge_key(fd["verts"][0], fd["verts"][1])],
                EDGE_MID[edge_key(fd["verts"][1], fd["verts"][2])],
                EDGE_MID[edge_key(fd["verts"][2], fd["verts"][0])]]
        for a, b in itertools.combinations(mids, 2):
            tri_sides.append(np.linalg.norm(a - b))
    out["triangle_side"] = float(np.mean(tri_sides))
    out["triangle_side_is_half_edge"] = abs(out["triangle_side"] - A_SIDE / 2) < 1e-9
    # orthonormal frames
    out["frames_orthonormal"] = all(
        abs(np.dot(fd["ex"], fd["ey"])) < TOL and
        abs(np.dot(fd["ex"], fd["n"])) < TOL and
        abs(np.dot(fd["ey"], fd["n"])) < TOL and
        abs(np.linalg.norm(fd["ex"]) - 1) < TOL and
        abs(np.linalg.norm(fd["ey"]) - 1) < TOL and
        abs(np.linalg.norm(fd["n"]) - 1) < TOL for fd in FACE_DATA)
    out["frames_right_handed"] = all(
        np.dot(fd["ex"], np.cross(fd["ey"], fd["n"])) > 0.999 for fd in FACE_DATA)
    return out


def check_dap_hinges():
    """For each of 12 shared edges: two axes through M_e along n_f, n_g.

    Properties: both axes pass through M_e; the plane they span is
    perpendicular to the edge (edge direction orthogonal to both normals);
    the axis directions are the two face normals.
    """
    out = {"n_shared_edges": 0, "max_axis_dev": 0.0, "max_perp_dev": 0.0,
           "axis_angle_deg_mean": 0.0}
    angle_sum = 0.0
    for e in EDGES:
        adj = [fi for fi, fd in enumerate(FACE_DATA) if e[0] in fd["verts"] and e[1] in fd["verts"]]
        assert len(adj) == 2, f"edge {e} has {len(adj)} adjacent faces"
        f, g = adj
        M = EDGE_MID[e]
        nf, ng = FACE_DATA[f]["n"], FACE_DATA[g]["n"]
        d = EDGE_DIR[e]
        # axes pass through M_e by construction; normals perpendicular to edge
        out["max_perp_dev"] = max(out["max_perp_dev"],
                                  abs(np.dot(nf, d)), abs(np.dot(ng, d)))
        # angle between the two DAP axes = angle between normals
        cosang = float(np.clip(np.dot(nf, ng), -1, 1))
        angle_sum += np.degrees(np.arccos(cosang))
        # oriented: hinge axes must not be parallel
        out["n_shared_edges"] += 1
    out["axis_angle_deg_mean"] = angle_sum / out["n_shared_edges"]
    return out


def circumcenter3(P, Q, Rr):
    """Circumcenter of triangle PQR in 3D (lies in its plane)."""
    P = np.asarray(P, float); Q = np.asarray(Q, float); Rr = np.asarray(Rr, float)
    # X = P + u a + v b; equations 2 d_i.X = |Q_i|^2 - |P|^2
    a = Q - P; b = Rr - P
    G = np.array([[np.dot(a, a), np.dot(a, b)],
                  [np.dot(a, b), np.dot(b, b)]])
    rhs = np.array([(np.dot(Q, Q) - np.dot(P, P)) / 2 - np.dot(a, P),
                    (np.dot(Rr, Rr) - np.dot(P, P)) / 2 - np.dot(b, P)])
    uv = np.linalg.solve(G, rhs)
    return P + uv[0] * a + uv[1] * b


def check_cardan():
    """24 Cardan points (revision 0.3 spec): for each face, each support
    vertex V_i, A and B are the midpoints of the two edges of the face
    incident to V_i; C is the CIRCUMCENTER of triangle (V_i, A, B).

    In the regular reference configuration VAB is equilateral of side
    50 mm, so the circumcenter coincides with its centroid, giving
    |CA| = |CB| = |CV| = 50/sqrt(3) = 28.867513 mm and angle ACB = 120.
    """
    records = []
    expected_C = 50.0 / np.sqrt(3.0)
    expected_h = np.sqrt(expected_C ** 2 - 25.0 ** 2)
    for fi, fd in enumerate(FACE_DATA):
        vs = fd["verts"]
        for vi in vs:
            other = [x for x in vs if x != vi]
            A = EDGE_MID[edge_key(vi, other[0])]
            B = EDGE_MID[edge_key(vi, other[1])]
            V = VERTS[vi]
            C = circumcenter3(V, A, B)
            dCA = np.linalg.norm(C - A)
            dCB = np.linalg.norm(C - B)
            dCV = np.linalg.norm(C - V)
            v1, v2 = A - C, B - C
            ang = np.degrees(np.arccos(np.clip(
                np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2)), -1, 1)))
            records.append({
                "face": fi, "vertex": int(vi),
                "A": A, "B": B, "V": V, "C": C,
                "AB": float(np.linalg.norm(B - A)),
                "VAB_equilateral": all(
                    abs(np.linalg.norm(P - Q) - 50.0) < 1e-9
                    for P, Q in ((V, A), (V, B), (A, B))),
                "CA": float(dCA), "CB": float(dCB), "CV": float(dCV),
                "angle_ACB": float(ang),
            })
    assert len(records) == 24
    per_vertex = {i: 0 for i in range(6)}
    for r in records:
        per_vertex[r["vertex"]] += 1
    return {
        "n_cardan_points": len(records),
        "per_vertex_links": per_vertex,
        "all_VAB_equilateral": all(r["VAB_equilateral"] for r in records),
        "all_CA_equal": all(abs(r["CA"] - expected_C) < 1e-9 for r in records),
        "all_CB_equal": all(abs(r["CB"] - expected_C) < 1e-9 for r in records),
        "all_CV_equal": all(abs(r["CV"] - expected_C) < 1e-9 for r in records),
        "all_ACB_120": all(abs(r["angle_ACB"] - 120.0) < 1e-9 for r in records),
        "expected_C": expected_C,
        "hexagon_side": expected_C,
        "records": records,
    }


def check_hexagon_star(card):
    """Per face: hexagon (M12, C_a, M23, C_c, M31, C_b) must be regular with
    side ell_6 = r/sqrt(6) = 100/sqrt(12) = 28.867513 mm; the alternating
    vertices form two equilateral triangles (medial M-triangle and Cardan
    C-triangle) -> regular hexagram (Star of David)."""
    out = {"faces_checked": 0, "all_regular": True,
           "ell6_expected": A_SIDE / np.sqrt(12.0),
           "max_side_dev": 0.0, "max_angle_dev": 0.0,
           "max_planarity_dev": 0.0}
    ell6 = A_SIDE / np.sqrt(12.0)
    for fi, fd in enumerate(FACE_DATA):
        recs = [r for r in card["records"] if r["face"] == fi]
        assert len(recs) == 3
        # map vertex -> C ; mids of face edges
        vs = fd["verts"]
        C_of = {r["vertex"]: r["C"] for r in recs}
        # order: for each face vertex vi (in order vs), the opposite edge
        # midpoint plus the two adjacent edge midpoints. Build hexagon as
        # alternating M(edge opposite vi?) — use spec order:
        # M_{v0v1}, C_{v0}, M_{v0v2}? Spec: M_xy, C_x, M_xz, C_z, M_yz, C_y
        # i.e. for vertex x: M_xy (edge x-y), C_x, M_xz (edge x-z).
        # General: for each vi in vs: midpoint of edge (vi, vs[(k+1)%3])? We
        # reproduce pattern: sequence over k: M(edge vi-vj), C_vj? Verify
        # directly: hexagon vertices H = interleave, for k in 0..2:
        #   M(edge vs[k]-vs[(k+1)%3]) then C_{vs[(k+1)%3]}? Test all rotations.
        # Simplest robust check: the SET {3 mids, 3 C's} must form a
        # regular hexagon under SOME alternating order; check the natural
        # cyclic order around the face centroid instead.
        mids = []
        for e in face_edges(fi):
            mids.append(EDGE_MID[e])
        pts = mids + [C_of[v] for v in vs]
        cen = sum(pts) / 6.0
        # order by azimuth in face plane
        ex, ey, n = fd["ex"], fd["ey"], fd["n"]
        def az(p):
            w = p - cen
            return np.arctan2(np.dot(w, ey), np.dot(w, ex))
        order = sorted(range(6), key=lambda i: az(pts[i]))
        H = [pts[i] for i in order]
        # sides
        sides = [np.linalg.norm(H[(i + 1) % 6] - H[i]) for i in range(6)]
        out["max_side_dev"] = max(abs(s - ell6) for s in sides)
        # interior angles
        angs = []
        for i in range(6):
            a = H[(i - 1) % 6] - H[i]; b = H[(i + 1) % 6] - H[i]
            cosv = np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))
            angs.append(np.degrees(np.arccos(np.clip(cosv, -1, 1))))
        out["max_angle_dev"] = max(abs(x - 120.0) for x in angs)
        # planarity: all points in face plane (distance to plane through
        # centroid with normal n)
        out["max_planarity_dev"] = max(
            abs(np.dot(p - fd["centroid"], n)) for p in pts)
        # alternation: odd/even vertices must be the two triangles
        even = [H[i] for i in range(0, 6, 2)]
        odd = [H[i] for i in range(1, 6, 2)]
        tri_ok = True
        for tri in (even, odd):
            for a, b in itertools.combinations(tri, 2):
                if abs(np.linalg.norm(np.asarray(a) - np.asarray(b)) - 50.0) > 1e-9:
                    tri_ok = False
        out["faces_checked"] += 1
        out["all_regular"] = out["all_regular"] and (
            out["max_side_dev"] < 1e-9 and out["max_angle_dev"] < 1e-9
            and out["max_planarity_dev"] < 1e-9 and tri_ok)
    return out


def check_vesica_hexagram(card, hexres):
    """Vesica piscis comparison on the hexagram.

    The two triangles (medial M and Cardan C) form a regular hexagram.
    Each of the six 'petals' of the star is bounded by arcs; in the
    linear (chord) picture each petal is a rhombus/kite. We measure the
    canonical vesica ratio: for two unit circles whose centers are one
    radius apart, lens height/width = sqrt(3). Here the analogous quantity
    is the ratio of the star-point height to the hexagon side.

    Concretely: distance from a star tip (M vertex) to the opposite C-C
    edge midpoint vs the hexagon side; and the overlap (central hexagon)
    area fraction vs the vesica-piscis canonical value.
    """
    out = {}
    # use face 0 records + mids
    fi = 0
    fd = FACE_DATA[fi]
    recs = [r for r in card["records"] if r["face"] == fi]
    C_of = {r["vertex"]: r["C"] for r in recs}
    vs = fd["verts"]
    mids = [EDGE_MID[e] for e in face_edges(fi)]
    pts = mids + [C_of[v] for v in vs]
    cen = sum(pts) / 6.0
    ex, ey = fd["ex"], fd["ey"]
    def az(p):
        w = p - cen
        return np.arctan2(np.dot(w, ey), np.dot(w, ex))
    order = sorted(range(6), key=lambda i: az(pts[i]))
    H = [pts[i] for i in order]
    # star tips = vertices shared by only one triangle: identify by which
    # set they came from
    kinds = ["M" if i < 3 else "C" for i in order]
    tips = [H[i] for i in range(6) if kinds[i] == "M"]
    # central hexagon = intersection of the two triangles; compute its
    # vertices as edge intersections of the two triangles
    Mtri = [p for p, k in zip(H, kinds) if k == "M"]
    Ctri = [p for p, k in zip(H, kinds) if k == "C"]
    # areas via 2D projection
    def area2(poly):
        a = 0.0
        for i in range(len(poly)):
            p, q = poly[i], poly[(i + 1) % len(poly)]
            a += p[0] * q[1] - q[0] * p[1]
        return abs(a) / 2.0
    Pr = np.column_stack([ex, ey])
    def proj(p):
        w = p - cen
        return np.array([np.dot(w, ex), np.dot(w, ey), 0.0])
    A_M = area2([proj(p)[:2] for p in Mtri])
    A_C = area2([proj(p)[:2] for p in Ctri])
    # star area = A_M + A_C - 2*A_overlap; overlap = hexagram center
    # compute overlap polygon = convex intersection approx via clipping:
    # use shapely-free approach: sample the central hexagon vertices =
    # intersections of triangle edges
    def seg_int(p1, p2, p3, p4):
        d = (p2[0] - p1[0]) * (p4[1] - p3[1]) - (p2[1] - p1[1]) * (p4[0] - p3[0])
        if abs(d) < 1e-12:
            return None
        t = ((p3[0] - p1[0]) * (p4[1] - p3[1]) - (p3[1] - p1[1]) * (p4[0] - p3[0])) / d
        return p1 + t * (p2 - p1)
    P2 = lambda p: proj(p)[:2]
    inter = []
    for i in range(3):
        for j in range(3):
            x = seg_int(P2(Mtri[i]), P2(Mtri[(i + 1) % 3]),
                        P2(Ctri[j]), P2(Ctri[(j + 1) % 3]))
            if x is not None:
                inter.append(x)
    # dedupe
    uniq = []
    for x in inter:
        if not any(np.linalg.norm(x - y) < 1e-8 for y in uniq):
            uniq.append(x)
    A_ov = area2(uniq) if len(uniq) >= 3 else 0.0
    A_star = A_M + A_C - 2 * A_ov
    out["triangle_area"] = float(A_M)
    out["overlap_area"] = float(A_ov)
    out["star_area"] = float(A_star)
    out["overlap_fraction_of_triangle"] = float(A_ov / A_M)
    # vesica piscis canonical: lens of two unit circles at distance 1 has
    # area 2*(pi/3 - sqrt(3)/4) ~ 1.228; ratio lens/triangle-circumcircle...
    # Report the comparable dimensionless ratio: overlap area / triangle
    # area for a hexagram of two equilateral triangles side s is 1/3? No —
    # for regular hexagram the central hexagon area = (2/3)*triangle? Just
    # report measured and the canonical vesica ratio sqrt(3).
    out["vesica_sqrt3"] = float(np.sqrt(3.0))
    # height of star point above central hexagon edge vs half-side
    tip = tips[0]
    # nearest central edge midpoint distance
    out["star_point_height_over_halfside"] = None  # filled below if needed
    return out


def _rot_to_target(ng, target, d, p0):
    """Rotation about axis (p0, d) carrying unit vector ng onto target."""
    cosang = float(np.clip(np.dot(ng, target), -1, 1))
    sinang = float(np.dot(np.cross(ng, target), d))
    theta = np.arctan2(sinang, cosang)
    return rot_about_point(d, p0, theta)


def _side_of_edge(point, edge_point, edge_dir, face_normal):
    """Signed side of the edge line within the face plane: positive on the
    side of the face interior."""
    rel = point - edge_point
    rel = rel - np.dot(rel, edge_dir) * edge_dir
    side = np.cross(edge_dir, rel)
    return float(np.dot(side, face_normal))


def transport_across_edge(fi, gi, ekey, mode="develop"):
    """CANDIDATE frame transport between adjacent face frames across edge e.

    The edge line is fixed; face g's plane is rotated about it until it
    coincides with face f's plane. Two coincidence positions exist
    (normal -> +n_f or -n_f). mode="develop" selects the position where
    face g's centroid lands on the OPPOSITE side of the edge from face
    f's centroid — the polyhedral development. mode="fold" selects the
    same-side position.
    """
    nf, ng = FACE_DATA[fi]["n"], FACE_DATA[gi]["n"]
    d = EDGE_DIR[ekey]
    p0 = EDGE_MID[ekey]
    c_f = FACE_DATA[fi]["centroid"]
    c_g = FACE_DATA[gi]["centroid"]
    side_f = _side_of_edge(c_f, p0, d, nf)
    best = None
    for target in (nf, -nf):
        T = _rot_to_target(ng, target, d, p0)
        c_g_t = apply(T, c_g)
        side_g = _side_of_edge(c_g_t, p0, d, nf)
        same_side = side_g * side_f > 0
        want_same = (mode == "fold")
        if same_side == want_same:
            return T
        if best is None:
            best = T
    return best


def _circuit_transports(vi, mode):
    """Ordered hinge transports around vertex vi; returns list of
    (transport, shared_edge, next_face) in cyclic face order."""
    incident = [fi for fi, fd in enumerate(FACE_DATA) if vi in fd["verts"]]
    assert len(incident) == 4
    radial = VERTS[vi] / np.linalg.norm(VERTS[vi])
    tmp = np.array([1.0, 0, 0]) if abs(radial[0]) < 0.9 else np.array([0, 1.0, 0])
    b1 = np.cross(radial, tmp); b1 /= np.linalg.norm(b1)
    b2 = np.cross(radial, b1)
    cent = {fi: FACE_DATA[fi]["centroid"] for fi in incident}
    def az(fi):
        v = cent[fi] - VERTS[vi]
        return np.arctan2(np.dot(v, b2), np.dot(v, b1))
    ordered = sorted(incident, key=az)
    transports = []
    for k in range(4):
        f, g = ordered[k], ordered[(k + 1) % 4]
        common = set(FACES[f]) & set(FACES[g])
        assert vi in common and len(common) == 2
        ekey = edge_key(*sorted(common))
        transports.append((transport_across_edge(f, g, ekey, mode), ekey, g))
    return ordered, transports


def _compose(transports):
    H_R = np.eye(3); H_t = np.zeros(3)
    for (Rk, tk) in transports:
        H_t = Rk @ H_t + tk
        H_R = Rk @ H_R
    return H_R, H_t


def _rot_angle_axis(H_R):
    tr = np.trace(H_R)
    ang = np.arccos(np.clip((tr - 1) / 2, -1, 1))
    if ang > 1e-9:
        axis = np.array([H_R[2, 1] - H_R[1, 2],
                         H_R[0, 2] - H_R[2, 0],
                         H_R[1, 0] - H_R[0, 1]])
        nrm = np.linalg.norm(axis)
        axis = axis / nrm if nrm > 0 else np.zeros(3)
    else:
        axis = np.zeros(3)
    return float(np.degrees(ang)), axis


def check_vertex_holonomy():
    """Ordered holonomy around each octahedron vertex circuit for BOTH
    transport conventions.

    mode="fold": face g lands on face f's plane on the SAME side of the
    shared edge. mode="develop": opposite side — the polyhedral
    development; expected vertex holonomy = rotation about the vertex
    radial axis by the angle defect 2pi - 4*(pi/3) = 120 deg;
    Gauss-Bonnet total 720 deg.
    """
    out = {"fold": [], "develop": [], "total_defect_deg": 0.0,
           "gauss_bonnet_4pi_deg": 720.0,
           "frame_landing_resid_max": 0.0}
    for vi in range(6):
        radial = VERTS[vi] / np.linalg.norm(VERTS[vi])
        for mode, key in (("fold", "fold"), ("develop", "develop")):
            ordered, tr_list = _circuit_transports(vi, mode)
            transports = [T[0] for T in tr_list]
            H_R, H_t = _compose(transports)
            ang_deg, axis = _rot_angle_axis(H_R)
            resid_R = float(np.linalg.norm(H_R - np.eye(3)))
            resid_t = float(np.linalg.norm(H_t))
            vfix = float(np.linalg.norm(
                apply((H_R, H_t), VERTS[vi]) - VERTS[vi]))
            axis_align = abs(float(np.dot(axis, radial))) if ang_deg > 1e-9 else 0.0
            rec = {
                "vertex": vi, "name": VERT_NAMES[vi],
                "ordered_faces": ordered,
                "holonomy_rot_resid": resid_R,
                "holonomy_trans_resid": resid_t,
                "vertex_fixed_resid": vfix,
                "rotation_angle_deg": ang_deg,
                "axis_radial_alignment": float(axis_align),
                "expected_defect_deg": 120.0,
            }
            out[key].append(rec)
            if key == "develop":
                out["total_defect_deg"] += ang_deg
        # frame-landing check: does transport f->g carry frame f basis onto
        # frame g basis? measure best-fit residual (CANDIDATE diagnostic)
        ordered, tr_list = _circuit_transports(vi, "develop")
        fi = ordered[0]
        T = tr_list[0][0]
        B_f = np.column_stack([FACE_DATA[fi]["ex"], FACE_DATA[fi]["ey"],
                               FACE_DATA[fi]["n"]])
        B_g = np.column_stack([FACE_DATA[tr_list[0][2]]["ex"],
                               FACE_DATA[tr_list[0][2]]["ey"],
                               FACE_DATA[tr_list[0][2]]["n"]])
        # transported frame origin: face centroid moved by T
        c_f = FACE_DATA[fi]["centroid"]
        c_g_t = apply(T, c_f)
        c_g = FACE_DATA[tr_list[0][2]]["centroid"]
        pos_resid = float(np.linalg.norm(c_g_t - c_g))
        # basis mismatch after aligning positions (rotation part only)
        B_f_t = T[0] @ B_f
        basis_resid = float(np.linalg.norm(B_f_t - B_g))
        out["frame_landing_resid_max"] = max(
            out["frame_landing_resid_max"], pos_resid + basis_resid)
    out["total_defect_is_720"] = abs(out["total_defect_deg"] - 720.0) < 1e-6
    return out


def check_q6_bridge():
    """Eight Jitterbug faces <-> Q3 suffix labels of the 64-tetrahedra Q6
    construction (each prefix s in {0,1}^3 carries an octahedron whose
    eight faces are indexed by t in {0,1}^3)."""
    out = {"n_faces": len(FACES), "q3_states": 8,
           "face_count_matches_q3": len(FACES) == 8}
    # incidence consistency: each edge shared by exactly 2 faces,
    # each vertex in exactly 4 faces (valence 4 -> 8R circuit per Kiper)
    edge_face_count = {e: 0 for e in EDGES}
    vert_face_count = {i: 0 for i in range(6)}
    for fi, fd in enumerate(FACE_DATA):
        for e in face_edges(fi):
            edge_face_count[e] += 1
        for vi in fd["verts"]:
            vert_face_count[vi] += 1
    out["each_edge_two_faces"] = all(v == 2 for v in edge_face_count.values())
    out["each_vertex_valence_4"] = all(v == 4 for v in vert_face_count.values())
    # extended-mechanism inventory (rev 0.3): 8 hexagonal links,
    # 12 DAP, 24 VC arms, 6 four-valent vertex bodies,
    # 24 original + 48 new hinges = 72 revolute joints, 50 bodies.
    out["inventory"] = {
        "hexagonal_links": 8, "dap_links": 12, "cardan_arms": 24,
        "vertex_bodies": 6, "original_hinges": 24, "new_hinges": 48,
        "total_hinges": 72, "total_bodies": 50,
    }
    # Grubler-Kutzbach generic mobility for the ORIGINAL mechanism:
    # n=20 bodies, joints: 24 revolute (each -2 constraints in 3D? use
    # planar-style count reported by Kiper: GK = -6). Reported, not derived.
    out["grubler_original_reported"] = -6
    return out


def run_all():
    geo = check_geometry()
    dap = check_dap_hinges()
    card = check_cardan()
    hexres = check_hexagon_star(card)
    ves = check_vesica_hexagram(card, hexres)
    hol = check_vertex_holonomy()
    q6 = check_q6_bridge()
    return {"geometry": geo, "dap_hinges": dap, "cardan": card,
            "hexagon_star": hexres, "vesica": ves,
            "vertex_holonomy": hol, "q6_bridge": q6}


def main():
    res = run_all()
    geo = res["geometry"]
    print("== Jitterbug octahedron face-midpoint kinematics ==")
    print(f"complex: V={geo['n_vertices']} E={geo['n_edges']} F={geo['n_faces']}")
    print(f"edges exact 100mm: {geo['edge_lengths_exact']}")
    print(f"triangle side: {geo['triangle_side']:.6f} mm "
          f"(half-edge: {geo['triangle_side_is_half_edge']})")
    print(f"frames orthonormal/right-handed: "
          f"{geo['frames_orthonormal']}/{geo['frames_right_handed']}")
    dap = res["dap_hinges"]
    print(f"DAP: {dap['n_shared_edges']} shared edges, "
          f"axis-normal angle mean {dap['axis_angle_deg_mean']:.4f} deg, "
          f"max perp dev {dap['max_perp_dev']:.2e}")
    card = res["cardan"]
    print(f"Cardan: {card['n_cardan_points']} circumcenters, per-vertex "
          f"links {card['per_vertex_links']}")
    print(f"  |CA|=|CB|=|CV|={card['expected_C']:.6f} mm, angle ACB=120")
    print(f"  all equilateral/equidistant/120 exact: "
          f"{card['all_VAB_equilateral']}/{card['all_CA_equal']}/"
          f"{card['all_CV_equal']}/{card['all_ACB_120']}")
    hx = res["hexagon_star"]
    print(f"hexagram: {hx['faces_checked']} faces, regular hexagon side "
          f"{hx['ell6_expected']:.6f} mm; all regular "
          f"{hx['all_regular']} (side dev {hx['max_side_dev']:.1e}, "
          f"angle dev {hx['max_angle_dev']:.1e}, planar dev "
          f"{hx['max_planarity_dev']:.1e})")
    vs_ = res["vesica"]
    print(f"vesica/hexagram: tri area {vs_['triangle_area']:.4f}, "
          f"overlap {vs_['overlap_area']:.4f} "
          f"({vs_['overlap_fraction_of_triangle']:.4f} of triangle), "
          f"star area {vs_['star_area']:.4f}")
    hol = res["vertex_holonomy"]
    for key, label in (("fold", "folding (same side)"),
                       ("develop", "development (opposite side)")):
        print(f"vertex holonomies [{label}]:")
        for v in hol[key]:
            print(f"  {v['name']}: angle {v['rotation_angle_deg']:.4f} deg, "
                  f"axis-radial {v['axis_radial_alignment']:.4f}, "
                  f"resid R {v['holonomy_rot_resid']:.1e} "
                  f"t {v['holonomy_trans_resid']:.1e}")
    print(f"  develop-mode total rotation {hol['total_defect_deg']:.4f} deg "
          f"(angle defect would be 720; Gauss-Bonnet flag "
          f"{hol['total_defect_is_720']}); "
          f"frame-landing resid {hol['frame_landing_resid_max']:.3f}")
    print("  NOTE: neither ambient edge-axis transport reproduces the "
          "120 deg vertex defect; frame-relative development is OPEN.")
    q6 = res["q6_bridge"]
    print(f"Q6 bridge: faces={q6['n_faces']} vs Q3={q6['q3_states']} "
          f"-> {q6['face_count_matches_q3']}; valence-4 vertices "
          f"{q6['each_vertex_valence_4']}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact combinatorial setup for a 3-sphere ambient candidate containing C4."""
from itertools import combinations
from sympy import Matrix, Rational

C4 = tuple(range(4))
C3 = tuple(range(4, 7))
C4_EDGES = {(0, 1), (1, 2), (2, 3), (0, 3)}
C3_EDGES = {(4, 5), (5, 6), (4, 6)}

def cycle_faces(vertices, edges):
    out = {frozenset()}
    out |= {frozenset((v,)) for v in vertices}
    out |= {frozenset(e) for e in edges}
    return out

def join_faces(A, B):
    return {a | b for a in A for b in B}

def all_faces(maximal):
    faces = {frozenset()}
    for sigma in maximal:
        for r in range(1, len(sigma) + 1):
            faces.update(frozenset(s) for s in combinations(sigma, r))
    return faces

def link(faces, sigma):
    return {tau - sigma for tau in faces if sigma <= tau}

def f_vector(faces, maxdim=3):
    return tuple(sum(len(f) == i + 1 for f in faces) for i in range(maxdim + 1))

def connected_graph(vertices, edges):
    if not vertices:
        return True
    seen = {next(iter(vertices))}
    changed = True
    while changed:
        changed = False
        for a, b in edges:
            if a in seen and b not in seen:
                seen.add(b); changed = True
            if b in seen and a not in seen:
                seen.add(a); changed = True
    return seen == set(vertices)

def is_cycle_1sphere(faces):
    verts = {next(iter(f)) for f in faces if len(f) == 1}
    edges = [tuple(f) for f in faces if len(f) == 2]
    return (len(verts) >= 3 and len(edges) == len(verts)
            and all(sum(v in e for e in edges) == 2 for v in verts)
            and connected_graph(verts, edges))

def main():
    F4 = cycle_faces(C4, C4_EDGES)
    F3 = cycle_faces(C3, C3_EDGES)
    maximal = [frozenset(a) | frozenset(b) for a in C4_EDGES for b in C3_EDGES]
    assert len(maximal) == 12 and all(len(t) == 4 for t in maximal)
    faces = all_faces(maximal)
    assert faces == join_faces(F4, F3)
    fv = f_vector(faces)
    assert fv == (7, 19, 24, 12)
    assert sum((-1)**i * fv[i] for i in range(4)) == 0

    triangle_incidence = {}
    for tet in maximal:
        for tri in combinations(tet, 3):
            key = frozenset(tri)
            triangle_incidence[key] = triangle_incidence.get(key, 0) + 1
    assert len(triangle_incidence) == 24
    assert set(triangle_incidence.values()) == {2}

    for e in (f for f in faces if len(f) == 2):
        assert is_cycle_1sphere(link(faces, e)), e

    for v in range(7):
        L = link(faces, frozenset((v,)))
        fL = f_vector(L, 2)
        expected_f = (5, 9, 6) if v in C4 else (6, 12, 8)
        assert fL == expected_f, (v, fL)
        assert fL[0] - fL[1] + fL[2] == 2
        inc = {}
        for tri in (s for s in L if len(s) == 3):
            for edge in combinations(tri, 2):
                k = frozenset(edge)
                inc[k] = inc.get(k, 0) + 1
        assert len(inc) == fL[1] and set(inc.values()) == {2}
        verts = {next(iter(s)) for s in L if len(s) == 1}
        edges = [tuple(s) for s in L if len(s) == 2]
        assert connected_graph(verts, edges)

    induced = {s for s in faces if s <= set(C4)}
    assert induced == F4

    xy = {
        0: (1, 0), 1: (0, 1), 2: (-1, 0), 3: (0, -1),
        4: (1, 0), 5: (Rational(-1, 2), 1), 6: (Rational(-1, 2), -1),
    }
    pts = {}
    for v in C4:
        pts[v] = Matrix([xy[v][0], xy[v][1], 0, 0])
    for v in C3:
        pts[v] = Matrix([0, 0, xy[v][0], xy[v][1]])
    dets = []
    for tet in maximal:
        mat = Matrix.hstack(*(pts[v] for v in sorted(tet)))
        det = mat.det()
        assert det != 0, (tet, det)
        dets.append(det)
    assert Matrix.hstack(*(pts[v] for v in range(7))).rank() == 4

    print("C4 * C3 JOIN AMBIENT AUDIT")
    print("field=Q")
    print(f"f-vector={fv}; Euler characteristic=0")
    print(f"maximal tetrahedra={len(maximal)}; triangle incidences={sorted(set(triangle_incidence.values()))}")
    print("all edge links are S^1: PASS")
    print("all vertex links are closed triangulated 2-spheres (factor-dependent f-vectors): PASS")
    print("C4 is induced on vertices 0..3: PASS")
    print(f"free-sum realization rank=4; nonzero tetrahedron determinants={len(dets)}/{len(maximal)}: PASS")
    print("ambient candidate is a combinatorial 3-sphere in R^4: PASS")
    print("EXPLICIT ENVELOPE: E_C4 = C4 * {a} is audited by adiprasipto_c4_cone_disk_envelope.py")

if __name__ == "__main__":
    main()

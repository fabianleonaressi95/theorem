#!/usr/bin/env python3
"""Exact degree-three vertex-star restriction audit on the 4x3 torus.

All computations are over Q. Degree-three monomials in a Stanley-Reisner
face ring are all exponent vectors of total degree three whose support is a
face (not just the 24 squarefree triangles). Relations are theta_r*m for
all allowed degree-two monomials m.
"""
from itertools import combinations
from sympy import Matrix

VERTICES = [(j, i) for i in range(3) for j in range(4)]
VID = {v: i for i, v in enumerate(VERTICES)}
FACES = []
for i in range(3):
    for j in range(4):
        jp, ip = (j + 1) % 4, (i + 1) % 3
        FACES.extend([
            ((j, i), (jp, i), (jp, ip)),
            ((j, i), (jp, ip), (j, ip)),
        ])
FACES = [tuple(VID[v] for v in face) for face in FACES]
EDGES = sorted({tuple(sorted(pair)) for face in FACES
                for pair in combinations(face, 2)})
TRIANGLES = {tuple(sorted(face)) for face in FACES}

columns = {}
for j in range(4):
    columns[VID[(j, 0)]] = ((1, 0, 0), (0, 1, 0), (-1, 0, 0), (0, -1, 0))[j]
    t = j + 1
    columns[VID[(j, 1)]] = (t, t*t, 1)
    t = j + 5
    columns[VID[(j, 2)]] = (t, t*t, 1)
THETA = Matrix([[columns[v][r] for v in range(12)] for r in range(3)])


def support(exp):
    return tuple(i for i, e in enumerate(exp) if e)


def is_face(supp, faces):
    if len(supp) <= 1:
        return True
    if len(supp) == 2:
        return tuple(supp) in faces["edges"]
    if len(supp) == 3:
        return tuple(supp) in faces["triangles"]
    return False


def allowed_monomials(vertices, edges, triangles, degree):
    """Exponent tuples supported on faces of the selected subcomplex."""
    local = set(vertices)
    faces = {"edges": set(edges), "triangles": set(triangles)}
    out = []
    def rec(prefix, remaining):
        if len(prefix) == 12:
            if remaining == 0:
                exp = tuple(prefix)
                supp = support(exp)
                if set(supp) <= local and is_face(supp, faces):
                    out.append(exp)
            return
        for e in range(remaining + 1):
            rec(prefix + [e], remaining - e)
    rec([], degree)
    return out


def relation_matrix(vertices, edges, triangles, degree):
    """Rows are theta_r*m; columns are allowed degree-d monomials."""
    lower = allowed_monomials(vertices, edges, triangles, degree - 1)
    monomials = allowed_monomials(vertices, edges, triangles, degree)
    index = {m: i for i, m in enumerate(monomials)}
    rows = []
    for m in lower:
        for r in range(3):
            row = [0] * len(monomials)
            for v in vertices:
                if THETA[r, v] == 0:
                    continue
                target = list(m)
                target[v] += 1
                target = tuple(target)
                if target in index:
                    row[index[target]] += THETA[r, v]
            rows.append(row)
    return Matrix(rows), monomials


def local_star(p):
    vertices = {p}
    edges = set()
    triangles = set()
    for face in FACES:
        if p in face:
            triangles.add(tuple(sorted(face)))
            vertices.update(face)
            edges.update(tuple(sorted(pair)) for pair in combinations(face, 2))
    return sorted(vertices), edges, triangles


def main():
    all_vertices = list(range(12))
    global_rel, global_monomials = relation_matrix(
        all_vertices, set(EDGES), set(TRIANGLES), 3
    )
    assert len(EDGES) == 36 and len(TRIANGLES) == 24
    assert len(global_monomials) == 108
    assert global_rel.shape == (144, 108)
    assert THETA.shape == (3, 12) and THETA.rank() == 3

    global_index = {m: i for i, m in enumerate(global_monomials)}
    constraints = []
    local_stats = []
    for p in range(12):
        vertices, edges, triangles = local_star(p)
        local_rel, local_monomials = relation_matrix(vertices, edges, triangles, 3)
        assert len(vertices) == 7 and len(edges) == 12 and len(triangles) == 6
        assert len(local_monomials) == 37
        assert local_rel.shape == (57, 37)
        null = local_rel.nullspace()
        local_stats.append((local_rel.shape, local_rel.rank(), len(null)))
        for z in null:
            row = [0] * len(global_monomials)
            for q, monomial in enumerate(local_monomials):
                row[global_index[monomial]] = z[q]
            constraints.append(row)

    C = Matrix(constraints) if constraints else Matrix.zeros(0, len(global_monomials))
    global_rank = global_rel.rank()
    constraint_rank = C.rank()
    assert C * global_rel.T == Matrix.zeros(C.rows, global_rel.rows)
    dim_global = len(global_monomials) - global_rank
    raw_kernel = len(global_monomials) - constraint_rank
    dim_ker_circ = raw_kernel - global_rank
    assert dim_ker_circ >= 0
    restriction_rank = dim_global - dim_ker_circ
    assert restriction_rank >= 0

    print("ADIPRASITO DEGREE-THREE VERTEX-STAR KERNEL AUDIT")
    print("field=Q; complex=4x3 periodic triangulated torus")
    print(f"f=(12,36,24); chi=0; squarefree triangles={len(TRIANGLES)}")
    print(f"global allowed degree-three monomials={len(global_monomials)}")
    print(f"global relation matrix={global_rel.shape}, rank={global_rank}")
    print(f"dim A^3(M)={dim_global}")
    print("each closed star: 7 vertices, 12 edges, 6 triangles, 37 degree-three monomials")
    print(f"local relation shape/rank/nullity (first star)={local_stats[0]}")
    assert all(s == local_stats[0] for s in local_stats)
    print(f"stacked local nullspace constraints={C.shape}, rank={constraint_rank}")
    print(f"raw kernel dimension in Q^{len(global_monomials)}={raw_kernel}")
    print(f"induced ker^circ_3 dimension={dim_ker_circ}")
    print(f"induced simultaneous restriction rank={restriction_rank}")
    print("degree-three exact rational audit: PASS")
    print("SCOPE: one toroidal realization and degree three only;")
    print("relative suspension augmentation, barred transport, Lemma 9.3,")
    print("railway injections (5')-(6'), and Theorem 9.2 remain OPEN")


if __name__ == "__main__":
    main()

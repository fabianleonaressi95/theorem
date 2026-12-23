#!/usr/bin/env python3
"""Exact degree-two vertex-star restriction audit on the 4x3 torus.

All linear algebra is over Q. The closed star is built as a simplicial
subcomplex (not as the induced subcomplex on its vertices). Degree-two
monomials are squares and edges. The local Artinian quotient is computed
from the restricted global l.s.o.p.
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
EDGES = sorted({
    tuple(sorted(pair))
    for face in FACES for pair in combinations(face, 2)
})
MONOMIALS = [(v, v) for v in range(12)] + EDGES
MID = {m: i for i, m in enumerate(MONOMIALS)}

columns = {}
for j in range(4):
    columns[VID[(j, 0)]] = ((1, 0, 0), (0, 1, 0), (-1, 0, 0), (0, -1, 0))[j]
    t = j + 1
    columns[VID[(j, 1)]] = (t, t*t, 1)
    t = j + 5
    columns[VID[(j, 2)]] = (t, t*t, 1)
THETA = Matrix([[columns[v][r] for v in range(12)] for r in range(3)])


def local_star(p):
    """Return vertices and edges of the actual closed simplicial star."""
    vertices = {p}
    edges = set()
    for face in FACES:
        if p in face:
            vertices.update(face)
            edges.update(tuple(sorted(pair)) for pair in combinations(face, 2))
    return sorted(vertices), edges


def degree_two_relation_matrix(vertices, edges):
    """Rows are theta_r*x_j; columns are allowed degree-two monomials."""
    monomials = [(v, v) for v in vertices] + sorted(edges)
    index = {m: i for i, m in enumerate(monomials)}
    rows = []
    for j in vertices:
        for r in range(3):
            row = [0] * len(monomials)
            for k in vertices:
                m = tuple(sorted((j, k)))
                if m in index:
                    row[index[m]] += THETA[r, k]
            rows.append(row)
    return Matrix(rows), monomials


def main():
    assert len(VERTICES) == 12 and len(EDGES) == 36 and len(FACES) == 24
    assert THETA.shape == (3, 12) and THETA.rank() == 3

    global_rel, global_monomials = degree_two_relation_matrix(
        list(range(12)), set(EDGES)
    )
    assert global_monomials == MONOMIALS
    assert global_rel.shape == (36, 48) and global_rel.rank() == 33
    dim_global_A2 = 48 - global_rel.rank()
    assert dim_global_A2 == 15

    constraints = []
    star_data = []
    for p in range(12):
        vertices, edges = local_star(p)
        local_rel, local_monomials = degree_two_relation_matrix(vertices, edges)
        assert len(vertices) == 7
        assert len(local_monomials) == 19
        assert local_rel.shape == (21, 19) and local_rel.rank() == 18
        # A local class vanishes iff its monomial vector is orthogonal
        # to ker(local_rel), the orthogonal complement of its row space.
        null = local_rel.nullspace()
        assert len(null) == 1
        z = null[0]
        row = [0] * 48
        for q, monomial in enumerate(local_monomials):
            row[MID[monomial]] = z[q]
        constraints.append(row)
        star_data.append((len(vertices), len(local_monomials), local_rel.rank()))

    C = Matrix(constraints)
    assert C.shape == (12, 48) and C.rank() == 9
    # Global l.s.o.p. relations must vanish under every star restriction.
    assert C * global_rel.T == Matrix.zeros(12, 36)

    # ker(C) contains the 33-dimensional global relation space.
    # Its dimension is 48-rank(C)=39, so the induced denominator in A^2(M)
    # has dimension exactly 39-33=6.
    dim_raw_kernel = 48 - C.rank()
    dim_ker_circ_A2 = dim_raw_kernel - global_rel.rank()
    assert dim_raw_kernel == 39
    assert dim_ker_circ_A2 == 6
    assert all(item == (7, 19, 18) for item in star_data)

    # The induced simultaneous restriction map has rank 15-6=9.
    restriction_rank = dim_global_A2 - dim_ker_circ_A2
    assert restriction_rank == 9

    print("ADIPRASITO DEGREE-TWO VERTEX-STAR KERNEL AUDIT")
    print("field=Q; complex=4x3 periodic triangulated torus")
    print("f=(12,36,24); chi=0")
    print(f"global degree-two presentation: {global_rel.shape}, rank={global_rel.rank()}")
    print(f"dim A^2(M)={dim_global_A2}")
    print("each closed star: 7 vertices, 19 degree-two monomials, local relation rank 18")
    print(f"simultaneous restriction constraints: {C.shape}, rank={C.rank()}")
    print(f"raw kernel dimension in Q^48={dim_raw_kernel}")
    print(f"global relation dimension={global_rel.rank()}")
    print(f"induced ker^circ in A^2(M) dimension={dim_ker_circ_A2}")
    print(f"induced restriction rank={restriction_rank}")
    print("degree-two exact rational audit: PASS")
    print("SCOPE: this is one toroidal realization and degree two only;")
    print("relative suspension augmentation, barred transport, Lemma 9.3,")
    print("railway injections (5')-(6'), and Theorem 9.2 remain OPEN")


if __name__ == "__main__":
    main()

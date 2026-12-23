#!/usr/bin/env python3
"""Exact degree-one audit of the source-defined vertex-star kernel on the 4x3 torus.

All computations are over Q.  For each vertex v, the restriction to st_v(M)
is computed in the local Artinian quotient Q^{N[v]}/row(Theta|_{N[v]}).
The simultaneous kernel is obtained by eliminating the independent local
parameter coefficients.  The script then checks the induced restriction to
the selected C4 subcomplex.

This is only the degree-one calculation.  It does not identify the full
higher-degree ker^circ module or prove the suspension naturality square.
Requires SymPy.
"""
from itertools import combinations
from sympy import Matrix

VERTICES = [(j, i) for i in range(3) for j in range(4)]
VID = {v: i for i, v in enumerate(VERTICES)}


def build_faces():
    faces = []
    for i in range(3):
        for j in range(4):
            jp, ip = (j + 1) % 4, (i + 1) % 3
            faces.extend([
                ((j, i), (jp, i), (jp, ip)),
                ((j, i), (jp, ip), (j, ip)),
            ])
    return faces


FACES = build_faces()
EDGES = {
    tuple(sorted((VID[a], VID[b])))
    for face in FACES
    for a, b in combinations(face, 2)
}


def coefficient_columns():
    cols = {}
    for j in range(4):
        cols[VID[(j, 0)]] = (
            (1, 0, 0), (0, 1, 0), (-1, 0, 0), (0, -1, 0)
        )[j]
        t = j + 1
        cols[VID[(j, 1)]] = (t, t * t, 1)
        t = j + 5
        cols[VID[(j, 2)]] = (t, t * t, 1)
    return cols


COLUMNS = coefficient_columns()
THETA = Matrix([[COLUMNS[j][r] for j in range(12)] for r in range(3)])


def local_star_vertex_sets():
    stars = []
    for v in range(12):
        closed_star_vertices = {v}
        for a, b in EDGES:
            if a == v:
                closed_star_vertices.add(b)
            if b == v:
                closed_star_vertices.add(a)
        stars.append(sorted(closed_star_vertices))
    return stars


def simultaneous_star_kernel_constraints():
    """Return C with ker(C) = {x : x|N[v] lies in row(Theta|N[v]) for all v}."""
    stars = local_star_vertex_sets()
    equations = [(v, j) for v, S in enumerate(stars) for j in S]
    X = Matrix.zeros(len(equations), 12)
    # lambda_(v,r) are the three local Artinian relation coefficients
    L = Matrix.zeros(len(equations), 36)
    for row, (v, j) in enumerate(equations):
        X[row, j] = 1
        for r in range(3):
            L[row, 3 * v + r] = THETA[r, j]

    # X*x = L*lambda is solvable iff every left-null vector of L annihilates X*x.
    left_null = L.T.nullspace()
    C = Matrix.vstack(*(w.T * X for w in left_null))
    return C, stars, X, L


def quotient_restriction_matrix():
    # A^1(M) = Q^12 / row(THETA), with the RREF free-column basis.
    _, pivots = THETA.rref()
    free = [j for j in range(12) if j not in pivots]
    assert pivots == (0, 1, 4)
    assert free == [2, 3, 5, 6, 7, 8, 9, 10, 11]

    W = [VID[(j, 0)] for j in range(4)]
    theta_c4 = THETA[:, W[:]]
    theta_c4 = theta_c4[:2, :]
    _, piv_c4 = theta_c4.rref()
    free_c4 = [j for j in range(4) if j not in piv_c4]
    assert piv_c4 == (0, 1)
    assert free_c4 == [2, 3]

    # Restrict each global quotient basis vector to C4 and reduce modulo
    # the two restricted l.s.o.p. forms.  The target basis is [x_v2,x_v3].
    R = Matrix.zeros(2, len(free))
    for col, global_vertex in enumerate(free):
        if global_vertex in W:
            local_index = W.index(global_vertex)
            if local_index in free_c4:
                R[free_c4.index(local_index), col] = 1
    return free, free_c4, R


def main():
    assert len(VERTICES) == 12
    assert len(EDGES) == 36
    assert len(FACES) == 24
    assert THETA.shape == (3, 12) and THETA.rank() == 3

    C, stars, X, L = simultaneous_star_kernel_constraints()
    assert [len(S) for S in stars] == [7] * 12
    assert C.rank() == 9
    kernel = C.nullspace()
    assert len(kernel) == 3

    # The kernel in the unreduced 12-variable presentation is exactly the
    # span of the three global l.s.o.p. forms; hence it is zero in A^1(M).
    K = Matrix.hstack(*kernel)
    assert K.rank() == 3
    assert Matrix.hstack(K, THETA.T).rank() == 3
    assert THETA.T.rank() == 3
    assert (C * THETA.T) == Matrix.zeros(C.rows, 3)

    free, free_c4, R = quotient_restriction_matrix()
    assert R == Matrix([
        [1, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 1, 0, 0, 0, 0, 0, 0, 0],
    ])
    assert R.rank() == 2
    assert len(free) - R.rank() == 7

    print("ADIPRASITO DEGREE-ONE VERTEX-STAR KERNEL AUDIT")
    print("field=Q; complex=4x3 periodic triangulated torus")
    print("f=(12,36,24); chi=0")
    print(f"global l.s.o.p. matrix: {THETA.shape}, rank={THETA.rank()}")
    print(f"dim A^1(M)=12-3={12-THETA.rank()}")
    print(f"closed vertex-star sizes={[len(S) for S in stars]}")
    print(f"simultaneous star-kernel constraint matrix: {C.shape}, rank={C.rank()}")
    print(f"kernel in Q^12: dimension={len(kernel)}")
    print("kernel equals row(Theta): PASS")
    print("induced ker^circ in A^1(M): dimension=0")
    print(f"C4 restricted l.s.o.p. rank=2; dim A^1(C4)=2")
    print(f"restriction matrix A^1(M)->A^1(C4): {R.shape}, rank={R.rank()}")
    print(R)
    print(f"dim ker(restriction)=9-2={9-R.rank()}")
    print("degree-one source-target quotient by ker^circ: unchanged (ker^circ=0)")
    print("SCOPE: higher degrees, relative Cone-II augmentation, barred star transport, and Lemma 9.3 remain OPEN")


if __name__ == "__main__":
    main()

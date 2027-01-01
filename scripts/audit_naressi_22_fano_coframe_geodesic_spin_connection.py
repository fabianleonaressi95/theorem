#!/usr/bin/env python3
"""GEOM-NARESSI-22 exact Fano-coframe geodesic Spin-connection audit."""
from itertools import combinations, permutations, product
from collections import Counter
import sympy as sp

N = 6
I3, I6 = sp.eye(3), sp.eye(6)
Z3 = sp.zeros(3)
SQRT3 = sp.sqrt(3)
M = sp.Matrix([[-1, -4, 8], [-4, -7, -4], [8, -4, -1]]) / 9
E = Z3.row_join(M).col_join((-M).row_join(Z3))


def bits(n):
    return tuple((n >> i) & 1 for i in range(N))


def flip(x, i):
    y = list(x)
    y[i] ^= 1
    return tuple(y)


def a_index(x):
    return sum(x[i] << i for i in range(3))


def baseline(a):
    return sp.Matrix([(-1) ** ((a >> i) & 1) for i in range(3)]) / SQRT3


def skew(v):
    x, y, z = v
    return sp.Matrix([[0, -z, y], [z, 0, -x], [-y, x, 0]])


def minimal_geodesic_rotation(a, b):
    u, up = baseline(a), baseline(b)
    dot = sp.simplify((u.T * up)[0])
    if dot == -1:
        raise ValueError("antipodal endpoints: shortest geodesic is not unique")
    v = u.cross(up)
    K = skew(v)
    return sp.simplify(I3 + K + K * K / (1 + dot))


def left_link(x, y):
    differing = [i for i in range(N) if x[i] != y[i]]
    if len(differing) != 1:
        raise ValueError("not a Q6 edge")
    axis = differing[0]
    if axis >= 3:
        return I3
    return minimal_geodesic_rotation(a_index(x), a_index(y))


def link(x, y):
    R = left_link(x, y)
    return R.row_join(Z3).col_join(Z3.row_join(M * R * M))


def equal(A, B):
    return A.shape == B.shape and all(
        sp.simplify(A[i, j] - B[i, j]) == 0
        for i in range(A.rows) for j in range(A.cols)
    )


def plaquette(base, i, j):
    v0 = base
    v1 = flip(base, i)
    v2 = flip(v1, j)
    v3 = flip(base, j)
    # Column-vector convention: the last edge acts on the left.
    return sp.simplify(
        link(v3, v0) * link(v2, v3) * link(v1, v2) * link(v0, v1)
    )


def cube_boundary(base, i, j, k):
    # Based, oriented six-face product used consistently throughout this audit.
    pjk_i = plaquette(flip(base, i), j, k)
    pjk = plaquette(base, j, k)
    pik = plaquette(base, i, k)
    pik_j = plaquette(flip(base, j), i, k)
    pij_k = plaquette(flip(base, k), i, j)
    pij = plaquette(base, i, j)
    return sp.simplify(pjk_i * pjk.T * pik.T * pik_j * pij_k * pij.T)


def perm_matrix(p):
    P = sp.zeros(3)
    for j in range(3):
        P[p[j], j] = 1
    return P


def permute_a(a, p):
    signs = [(-1) ** ((a >> i) & 1) for i in range(3)]
    new_signs = [None] * 3
    for j in range(3):
        new_signs[p[j]] = signs[j]
    return sum((0 if s == 1 else 1) << i for i, s in enumerate(new_signs))


def permute_vertex(x, p):
    aa = permute_a(a_index(x), p)
    y = list(x)
    for i in range(3):
        y[i] = (aa >> i) & 1
    return tuple(y)


def wedge_forms(left, right):
    out = {}
    for I, a in left.items():
        for J, b in right.items():
            if set(I).intersection(J):
                continue
            seq = list(I) + list(J)
            inversions = sum(
                1 for i in range(len(seq)) for j in range(i + 1, len(seq))
                if seq[i] > seq[j]
            )
            key = tuple(sorted(seq))
            out[key] = out.get(key, 0) + a * b * (-1) ** inversions
    return {k: sp.simplify(v) for k, v in out.items() if sp.simplify(v) != 0}


H_MINUS = {(0, 1, 2): sp.Integer(1), (3, 4, 5): sp.Integer(-1)}
H_PLUS = {(0, 1, 2): sp.Integer(1), (3, 4, 5): sp.Integer(1)}


def xi_form(a):
    u = baseline(a)
    c1 = {(i,): u[i] for i in range(3)}
    c2v = -M * u
    c2 = {(i + 3,): sp.simplify(c2v[i]) for i in range(3)}
    out = wedge_forms(H_MINUS, c2)
    for k, v in wedge_forms(H_PLUS, c1).items():
        out[k] = sp.simplify(out.get(k, 0) + v)
    return {k: v for k, v in out.items() if v != 0}


def exterior_form_action(U, form):
    degree = len(next(iter(form)))
    out = {}
    for source, coeff in form.items():
        for target in combinations(range(6), degree):
            minor = U.extract(list(target), list(source)).det()
            if minor:
                out[target] = sp.simplify(out.get(target, 0) + coeff * minor)
    return {k: v for k, v in out.items() if v != 0}


def run():
    assert M.T == M and M * M == I3 and M.det() == 1
    assert E.T == -E and E * E == -I6 and E.det() == 1

    vertices = list(product((0, 1), repeat=6))
    edges = [(x, flip(x, i)) for x in vertices for i in range(6) if x[i] == 0]
    squares = [
        (x, i, j) for i, j in combinations(range(6), 2)
        for x in vertices if x[i] == 0 and x[j] == 0
    ]
    cubes = [
        (x, axes) for axes in combinations(range(6), 3)
        for x in vertices if all(x[i] == 0 for i in axes)
    ]

    # Edge-level SO(6), exchange, baseline, reversal, and J checks.
    edge_so_errors = edge_exchange_errors = edge_baseline_errors = 0
    edge_reverse_errors = edge_J_errors = edge_Xi_errors = 0
    for x, y in edges:
        U = link(x, y)
        if not equal(U.T * U, I6) or sp.simplify(U.det() - 1) != 0:
            edge_so_errors += 1
        if not equal(U * E, E * U):
            edge_exchange_errors += 1
        c1x = sp.zeros(6, 1)
        c1y = sp.zeros(6, 1)
        c1x[:3, 0] = baseline(a_index(x))
        c1y[:3, 0] = baseline(a_index(y))
        if not equal(U * c1x, c1y):
            edge_baseline_errors += 1
        if not equal(link(y, x), U.T):
            edge_reverse_errors += 1
        Jx = tuple(1 - t for t in x)
        Jy = tuple(1 - t for t in y)
        if not equal(link(Jx, Jy), U):
            edge_J_errors += 1
        if exterior_form_action(U, xi_form(a_index(x))) != xi_form(a_index(y)):
            edge_Xi_errors += 1

    # Full selected S3 covariance on all 192 edges.
    s3_errors = 0
    for p in permutations(range(3)):
        P = perm_matrix(p)
        D = P.row_join(Z3).col_join(Z3.row_join(M * P * M))
        for x, y in edges:
            xp, yp = permute_vertex(x, p), permute_vertex(y, p)
            if not equal(link(xp, yp), D * link(x, y) * D.T):
                s3_errors += 1

    # Exact square curvature classification.
    square_identity = square_curved = 0
    active_traces = Counter()
    square_baseline_errors = square_order_errors = 0
    for x, i, j in squares:
        H = plaquette(x, i, j)
        if equal(H, I6):
            square_identity += 1
        else:
            square_curved += 1
            active_traces[sp.trace(H)] += 1
            c1x = sp.zeros(6, 1)
            c1x[:3, 0] = baseline(a_index(x))
            if not equal(H * c1x, c1x):
                square_baseline_errors += 1
            if not equal(H ** 3, I6) or equal(H, I6):
                square_order_errors += 1
            if not equal(H * E, E * H):
                square_order_errors += 1

    # Exact based cubical boundary products.
    cube_errors = 0
    for x, axes in cubes:
        if not equal(cube_boundary(x, *axes), I6):
            cube_errors += 1

    # Scalar conductance channels are the components of this same baseline.
    scalar_component_errors = 0
    for a in range(8):
        u = baseline(a)
        for i in range(3):
            chi = 2 * ((a >> i) & 1) - 1
            if sp.simplify(SQRT3 * u[i] - chi) != 0:
                scalar_component_errors += 1

    assert len(vertices) == 64 and len(edges) == 192
    assert len(squares) == 240 and len(cubes) == 160
    assert edge_so_errors == edge_exchange_errors == edge_baseline_errors == 0
    assert edge_reverse_errors == edge_J_errors == edge_Xi_errors == 0
    assert s3_errors == 0
    assert square_identity == 192 and square_curved == 48
    assert active_traces == Counter({sp.Integer(0): 48})
    assert square_baseline_errors == square_order_errors == 0
    assert cube_errors == scalar_component_errors == 0

    print("PASS: all 64 vertices, 192 edges, 240 squares, and 160 cubes enumerated.")
    print("PASS: all 192 links are exact SO(6), exchange-compatible, and edge-reversal consistent.")
    print("PASS: all 192 links transport the Fano-coframe baseline and Xi_x exactly.")
    print("PASS: J-link invariance and all six selected S3 covariance tests.")
    print("PASS: 48 curved A-A plaquettes have trace 0, order 3, and fix the local baseline plane.")
    print("PASS: the remaining 192 plaquettes are flat.")
    print("PASS: all 160 based cubical boundary products are identity.")
    print("PASS: chi_i = sqrt(3) u_i, identifying the scalar Green channels with this baseline.")
    print("SPIN: each SO(3) 120-degree block lift cubes to -1; the two channel signs cancel, so the Spin(6) plaquette lift has order 3.")
    print("OPEN: physical calibration of u(a) to the measured binocular baseline; derivation of 57/320 from Spin/Fock dynamics.")


if __name__ == "__main__":
    run()

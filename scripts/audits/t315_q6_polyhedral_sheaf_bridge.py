#!/usr/bin/env python3
"""T315 exact finite audit: Q6 cubical 2-skeleton and natural/dual S4 labels.

Python standard library only. The S4 action acts on the 64 state labels;
it is deliberately NOT asserted to preserve standard Hamming cube cells.
"""
from itertools import permutations, combinations


def parity(x):
    return x.bit_count() & 1


def decode3(x):
    return tuple((x >> i) & 1 for i in range(3))


def apply_perm_to_f2_3(x, p):
    """S4 on the even-sum subspace of F2^4, encoded by first 3 entries."""
    a, b, c = decode3(x)
    v = (a, b, c, a ^ b ^ c)
    w = tuple(v[p[i]] for i in range(4))
    return w[0] | (w[1] << 1) | (w[2] << 2)


def matrix_columns(p):
    return tuple(apply_perm_to_f2_3(1 << i, p) for i in range(3))


def apply_matrix(cols, x):
    out = 0
    for i in range(3):
        if (x >> i) & 1:
            out ^= cols[i]
    return out


def inverse_matrix(cols):
    for c0 in range(1, 8):
        for c1 in range(1, 8):
            for c2 in range(1, 8):
                candidate = (c0, c1, c2)
                if all(
                    apply_matrix(candidate, apply_matrix(cols, x)) == x
                    for x in range(8)
                ):
                    return candidate
    raise AssertionError("matrix inverse not found")


def transpose_inverse_action(inv_cols, y):
    """Return (M^{-1})^T y from the column encoding of M^{-1}."""
    rows = []
    for i in range(3):
        rows.append(sum(((inv_cols[j] >> i) & 1) << j for j in range(3)))
    out = 0
    for i, row in enumerate(rows):
        out |= parity(row & y) << i
    return out


def q6_state_action(p, state):
    x, y = state
    cols = matrix_columns(p)
    inv = inverse_matrix(cols)
    return apply_matrix(cols, x), transpose_inverse_action(inv, y)


def q6_cells():
    vertices = list(range(64))
    edges = [
        (v, i)
        for v in vertices
        for i in range(6)
        if not ((v >> i) & 1)
    ]
    squares = [
        (v, i, j)
        for v in vertices
        for i, j in combinations(range(6), 2)
        if not ((v >> i) & 1) and not ((v >> j) & 1)
    ]
    return vertices, edges, squares


def edge_boundary(edge):
    v, i = edge
    return ((v, -1), (v ^ (1 << i), 1))


def square_boundary(square):
    v, i, j = square
    return (
        ((v, i), 1),
        ((v ^ (1 << i), j), 1),
        ((v ^ (1 << j), i), -1),
        ((v, j), -1),
    )


def audit_cubical_complex():
    vertices, edges, squares = q6_cells()
    assert (len(vertices), len(edges), len(squares)) == (64, 192, 240)
    edge_index = {e: k for k, e in enumerate(edges)}
    for sq in squares:
        vertex_coefficients = {}
        for edge, face_sign in square_boundary(sq):
            assert edge in edge_index
            for vertex, boundary_sign in edge_boundary(edge):
                vertex_coefficients[vertex] = (
                    vertex_coefficients.get(vertex, 0)
                    + face_sign * boundary_sign
                )
        assert all(value == 0 for value in vertex_coefficients.values())
    return len(vertices), len(edges), len(squares)


def audit_s4_state_action():
    perms = list(permutations(range(4)))
    assert len(perms) == 24
    state_set = {(x, y) for x in range(8) for y in range(8)}
    seen_maps = set()
    blocks = (
        {(0, 0)},
        {(0, y) for y in range(1, 8)},
        {(x, 0) for x in range(1, 8)},
        {(x, y) for x in range(1, 8) for y in range(1, 8)},
    )
    assert tuple(map(len, blocks)) == (1, 7, 7, 49)

    for p in perms:
        images = tuple(q6_state_action(p, s) for s in sorted(state_set))
        assert set(images) == state_set
        seen_maps.add(images)
        for x, y in state_set:
            xp, yp = q6_state_action(p, (x, y))
            assert parity(xp & yp) == parity(x & y)
        for block in blocks:
            assert {q6_state_action(p, s) for s in block} == block

    assert len(seen_maps) == 24
    return len(perms), tuple(map(len, blocks))


def main():
    counts = audit_cubical_complex()
    group_order, block_sizes = audit_s4_state_action()
    print("T315 Q6 cubical cells (vertices, edges, squares):", counts)
    print("T315 S4 state-label action order:", group_order)
    print("T315 invariant block sizes:", block_sizes)
    print("PASS: exact finite checks completed")


if __name__ == "__main__":
    main()

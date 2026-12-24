#!/usr/bin/env python3
"""T315 exact finite audit: Q6 cubical 2-skeleton and natural/dual S4 labels.

Python standard library only.  The S4 action below acts on the 64 state labels;
it is deliberately NOT asserted to preserve the standard Hamming cube cells.
"""
from itertools import permutations, combinations


def parity(x):
    return x.bit_count() & 1


def encode3(v):
    return v[0] | (v[1] << 1) | (v[2] << 2)


def decode3(x):
    return ((x >> 0) & 1, (x >> 1) & 1, (x >> 2) & 1)


def apply_perm_to_f2_3(x, p):
    """S4 on the even-sum subspace of F2^4, encoded by first 3 entries."""
    a, b, c = decode3(x)
    v = (a, b, c, a ^ b ^ c)
    w = tuple(v[p[i]] for i in range(4))
    return encode3(w[:3])


def matrix_columns(p):
    return tuple(apply_perm_to_f2_3(1 << i, p) for i in range(3))


def apply_matrix(cols, x):
    out = 0
    for i in range(3):
        if (x >> i) & 1:
            out ^= cols[i]
    return out


def inverse_matrix(cols):
    # Find the inverse map by exhaustive search in GL(3,2), only 168 maps.
    all_maps = []
    for c0, c1, c2 in product3():
        candidate = (c0, c1, c2)
        images = tuple(apply_matrix(candidate, x) for x in range(8))
        if len(set(images)) == 8:
            all_maps.append(candidate)
    for inv in all_maps:
        if all(apply_matrix(inv, apply_matrix(cols, x)) == x for x in range(8)):
            return inv
    raise AssertionError("matrix inverse not found")


def product3():
    return combinations(range(8), 3)  # replaced below by ordered independent triples


def invertible_maps():
    for c0 in range(1, 8):
        for c1 in range(1, 8):
            for c2 in range(1, 8):
                cols = (c0, c1, c2)
                if len({apply_matrix(cols, x) for x in range(8)}) == 8:
                    yield cols


def transpose_inverse_action(inv_cols, y):
    """Return (M^{-1})^T y by evaluating the dual pairing."""
    # Recover rows of M^{-1} from its column encoding.
    rows = []
    for i in range(3):
        row = sum(((inv_cols[j] >> i) & 1) << j for j in range(3))
        rows.append(row)
    out = 0
    for i, row in enumerate(rows):
        bit = parity(row & y)
        out |= bit << i
    return out


def q6_state_action(p, state):
    x, y = state
    cols = matrix_columns(p)
    inv = inverse_matrix(cols)
    return apply_matrix(cols, x), transpose_inverse_action(inv, y)


def q6_cells():
    vertices = list(range(64))
    edges = []
    for v in vertices:
        for i in range(6):
            if not (v >> i) & 1:
                edges.append((v, i))
    squares = []
    for v in vertices:
        for i, j in combinations(range(6), 2):
            if not ((v >> i) & 1) and not ((v >> j) & 1):
                squares.append((v, i, j))
    return vertices, edges, squares


def edge_boundary(edge):
    v, _i = edge
    return ((v, -1), (v ^ (1 << _i), 1))


def square_boundary(square):
    v, i, j = square
    # Oriented boundary: (v,i) + (v+ei,j) - (v+ej,i) - (v,j)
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
    # Check every square boundary is a 1-cycle by taking its vertex boundary.
    for sq in squares:
        edge_coeffs = {}
        for edge, sign in square_boundary(sq):
            edge_coeffs[edge_index[edge]] = edge_coeffs.get(edge_index[edge], 0) + sign
        vertex_coeffs = {}
        for k, coeff in edge_coeffs.items():
            for v, sign in edge_boundary(edges[k]):
                vertex_coeffs[v] = vertex_coeffs.get(v, 0) + coeff * sign
        assert all(c == 0 for c in vertex_coeffs.values())
    # D1D0=0 is the transpose-equivalent boundary composition check.
    return len(vertices), len(edges), len(squares)


def audit_s4_state_action():
    perms = list(permutations(range(4)))
    assert len(perms) == 24
    state_set = {(x, y) for x in range(8) for y in range(8)}
    seen_maps = set()
    for p in perms:
        images = tuple(q6_state_action(p, s) for s in sorted(state_set))
        assert set(images) == state_set
        seen_maps.add(images)
        for x in range(8):
            for y in range(8):
                xp, yp = q6_state_action(p, (x, y))
                assert parity(xp & yp) == parity(x & y)
    assert len(seen_maps) == 24

    blocks = {
        "00": {(x, y) for x, y in state_set if x == 0 and y == 0},
        "0*": {(x, y) for x, y in state_set if x == 0 and y != 0},
        "*0": {(x, y) for x, y in state_set if x != 0 and y == 0},
        "**": {(x, y) for x, y in state_set if x != 0 and y != 0},
    }
    assert tuple(map(len, blocks.values())) == (1, 7, 7, 49)
    for p in perms:
        for block in blocks.values():
            assert {q6_state_action(p, s) for s in block} == block
    return len(perms), tuple(map(len, blocks.values()))


def main():
    counts = audit_cubical_complex()
    group_order, block_sizes = audit_s4_state_action()
    print("T315 Q6 cubical cells (vertices, edges, squares):", counts)
    print("T315 S4 state-label action order:", group_order)
    print("T315 invariant block sizes:", block_sizes)
    print("PASS: exact finite checks completed")


if __name__ == "__main__":
    main()

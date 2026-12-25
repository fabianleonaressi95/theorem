#!/usr/bin/env python3
"""Exact obstruction to B6-equivariance of the audited Q6 edge cochain.

No floating point and no external dependencies. For each standard generator
of B6 = (C2)^6 semidirect S6, we ask whether there is ANY 2x2 rational matrix M
such that the transformed oriented edge cochain equals M times the original
cochain on all 192 positive edges. Rank(A) < rank([A|b]) certifies that no
such linear intertwiner exists, even before imposing group relations.
"""
from fractions import Fraction


Matrix = tuple[int, int, int, int]


def mm(a: Matrix, b: Matrix) -> Matrix:
    return (
        a[0]*b[0] + a[1]*b[2], a[0]*b[1] + a[1]*b[3],
        a[2]*b[0] + a[3]*b[2], a[2]*b[1] + a[3]*b[3],
    )


def inv(a: Matrix) -> Matrix:
    det = a[0]*a[3] - a[1]*a[2]
    assert det in (-1, 1)
    return (det*a[3], -det*a[1], -det*a[2], det*a[0])


def upper(a: int) -> Matrix:
    return (1, a, 0, 1)


def lower(b: int) -> Matrix:
    return (1, 0, b, 1)


def transport(x: int, i: int) -> Matrix:
    return mm(lower((x + i) % 2), upper((x + 2*i) % 3 - 1))


def theta(x: int, i: int) -> tuple[int, int]:
    out0 = out1 = 0
    for j in range(i + 1, 6):
        if (x >> j) & 1:
            out0 += i + 1
            out1 += j + 1
    return out0, out1


EDGES = [(x, i) for i in range(6) for x in range(64)
         if not ((x >> i) & 1)]
assert len(EDGES) == 192


def act_on_positive_edge(
    x: int, i: int, perm: tuple[int, ...], flip_mask: int
) -> tuple[int, int, int]:
    """Return positive base, new direction, and orientation sign.

    perm[old] is the new coordinate. flip_mask records output
    coordinates whose bits are complemented.
    """
    y = 0
    for old in range(6):
        new = perm[old]
        bit = ((x >> old) & 1) ^ ((flip_mask >> new) & 1)
        y |= bit << new
    new_i = perm[i]
    if (y >> new_i) & 1:
        return y ^ (1 << new_i), new_i, -1
    return y, new_i, 1


def rank(rows: list[list[int]]) -> int:
    if not rows:
        return 0
    a = [[Fraction(v) for v in row] for row in rows]
    m, n = len(a), len(a[0])
    r = 0
    for c in range(n):
        pivot = next((k for k in range(r, m) if a[k][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        q = a[r][c]
        a[r] = [v / q for v in a[r]]
        for k in range(m):
            if k != r and a[k][c]:
                q = a[k][c]
                a[k] = [u - q * v for u, v in zip(a[k], a[r])]
        r += 1
        if r == m:
            break
    return r


def generator_system(perm: tuple[int, ...], flip_mask: int):
    # Unknown M = [[a,b],[c,d]]. Each edge gives two linear equations.
    rows = []
    connection_rows = []
    for x, i in EDGES:
        y, j, orientation = act_on_positive_edge(x, i, perm, flip_mask)
        v = theta(x, i)
        w0, w1 = theta(y, j)
        w0 *= orientation
        w1 *= orientation
        rows.append([v[0], v[1], 0, 0, w0])
        rows.append([0, 0, v[0], v[1], w1])

        # Connection equivariance is M U_e = U_{g e} M. If the
        # transformed oriented edge is reversed, use the inverse link.
        A = transport(x, i)
        B = transport(y, j) if orientation == 1 else inv(transport(y, j))
        a00, a01, a10, a11 = A
        b00, b01, b10, b11 = B
        connection_rows.extend([
            [a00-b00, a10, -b01, 0],
            [a01, a11-b00, 0, -b01],
            [-b10, 0, a00-b11, a10],
            [0, -b10, a01, a11-b11],
        ])
    return rows, connection_rows


def main() -> None:
    identity = tuple(range(6))
    generators = []
    for k in range(6):
        generators.append((f"coordinate_flip_{k}", identity, 1 << k))
    for k in range(5):
        p = list(range(6))
        p[k], p[k + 1] = p[k + 1], p[k]
        generators.append((f"adjacent_swap_{k}_{k+1}", tuple(p), 0))

    certificates = []
    for name, perm, flips in generators:
        rows, connection_rows = generator_system(perm, flips)
        coefficient_rank = rank([row[:4] for row in rows])
        augmented_rank = rank(rows)
        connection_intertwiner_rank = rank(connection_rows)
        assert coefficient_rank == 4, (name, coefficient_rank)
        assert augmented_rank == 5, (name, augmented_rank)
        assert connection_intertwiner_rank == 4, (
            name, connection_intertwiner_rank
        )
        certificates.append({
            "generator": name,
            "edges_checked": len(EDGES),
            "coframe_rank": coefficient_rank,
            "coframe_augmented_rank": augmented_rank,
            "coframe_linear_intertwiner_exists": False,
            "connection_homogeneous_intertwiner_rank": connection_intertwiner_rank,
            "connection_nonzero_intertwiner_exists": False,
        })

    # Small human-checkable witness for the coordinate flip in direction 0.
    # Edges (x=2,i=0), (x=4,i=0), (x=4,i=1) give first-row equations
    # a+2b=-1, a+3b=-1, 2a+3b=2, which are inconsistent.
    witness = [
        (2, 0, (-1, -2)),
        (4, 0, (-1, -3)),
        (4, 1, (2, 3)),
    ]
    assert [theta(x, i) for x, i, _ in witness] == [
        (1, 2), (1, 3), (2, 3)
    ]
    assert [act_on_positive_edge(x, i, identity, 1)
            for x, i, _ in witness] == [
        (2, 0, -1), (4, 0, -1), (5, 1, 1)
    ]
    assert [tuple(s * z for z in theta(y, j))
            for x, i, _ in witness
            for y, j, s in [act_on_positive_edge(x, i, identity, 1)]] == [
        expected for _, _, expected in witness
    ]

    print({
        "group": "B6 = (C2)^6 semidirect S6",
        "positive_edges": len(EDGES),
        "standard_generators_checked": len(generators),
        "all_generators_have_no_coframe_linear_intertwiner": True,
        "all_generators_have_no_nonzero_connection_intertwiner": True,
        "witness_for_flip_0": {
            "edge_data": witness,
            "inconsistent_first_row_equations": [
                "a + 2*b = -1",
                "a + 3*b = -1",
                "2*a + 3*b = 2",
            ],
        },
        "certificates": certificates,
    })


if __name__ == "__main__":
    main()

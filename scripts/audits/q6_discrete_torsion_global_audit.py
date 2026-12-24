#!/usr/bin/env python3
"""Exact integer audit of a non-closed R^2-valued 1-cochain on Q_6.

No third-party dependencies. Vertices are integers 0,...,63, with bit i
representing coordinate i. Every edge is oriented in the positive coordinate
direction and every square uses the orientation (i,j), i<j.
"""
from collections import Counter
import json


def fib(n: int) -> int:
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def popcount(x: int) -> int:
    return x.bit_count()


def main() -> None:
    n = 6
    vertices = list(range(1 << n))

    # Positive-coordinate oriented edges (x,i), with x_i=0.
    edges = [(x, i) for x in vertices for i in range(n)
             if ((x >> i) & 1) == 0]
    edge_index = {edge: k for k, edge in enumerate(edges)}
    assert len(edges) == 192
    assert len(edge_index) == 192

    # A_ij=(1,i+j+1), i<j. Define theta_i(x)=sum_{j>i} x_j A_ij.
    # This is an exact Z^2-valued edge cochain.
    theta = []
    for x, i in edges:
        theta.append((
            sum(((x >> j) & 1) for j in range(i + 1, n)),
            sum(((x >> j) & 1) * (i + j + 1)
                for j in range(i + 1, n)),
        ))

    # Construct all oriented square boundaries and evaluate D_1 theta.
    squares = []
    burgers = []
    pair_counts = Counter()
    for i in range(n):
        for j in range(i + 1, n):
            for x in vertices:
                if ((x >> i) & 1) or ((x >> j) & 1):
                    continue
                x_i = x | (1 << i)
                x_j = x | (1 << j)
                # Boundary: +e_i(x) +e_j(x+e_i) -e_i(x+e_j) -e_j(x).
                boundary = (
                    (edge_index[(x, i)], 1),
                    (edge_index[(x_i, j)], 1),
                    (edge_index[(x_j, i)], -1),
                    (edge_index[(x, j)], -1),
                )
                b0 = sum(sign * theta[k][0] for k, sign in boundary)
                b1 = sum(sign * theta[k][1] for k, sign in boundary)
                expected = (-1, -(i + j + 1))
                assert (b0, b1) == expected
                squares.append((x, i, j))
                burgers.append((b0, b1))
                pair_counts[(i, j)] += 1

                # Exact chain check: the oriented boundary of each square
                # has zero vertex boundary, i.e. D_1 D_0 = 0 on this cell.
                vertex_boundary = Counter()
                for edge_k, sign in boundary:
                    ex, ei = edges[edge_k]
                    ey = ex | (1 << ei)
                    vertex_boundary[ex] -= sign
                    vertex_boundary[ey] += sign
                assert all(c == 0 for c in vertex_boundary.values())

    assert len(squares) == 240
    assert len(burgers) == 240
    assert all(b != (0, 0) for b in burgers)
    assert set(pair_counts.values()) == {16}
    assert len(set(burgers)) == 15

    # A transparent positive Q6 test weight, q(x)=F_{wt(x)+2}.
    # This is a new Q6 weight, NOT the seven-cycle q-vector of Example 5.3.
    q = {x: fib(popcount(x) + 2) for x in vertices}
    assert all(value > 0 for value in q.values())
    weighted_energy = 0
    face_weight_total = 0
    for x, i, j in squares:
        face_vertices = (x, x | (1 << i), x | (1 << j),
                         x | (1 << i) | (1 << j))
        q_face = sum(q[v] for v in face_vertices)
        b = burgers[len(face_weight_total_list := [])] if False else None
        # The square index is recovered from the deterministic list order.
        idx = squares.index((x, i, j))
        bx, by = burgers[idx]
        weighted_energy += q_face * (bx * bx + by * by)
        face_weight_total += q_face

    assert weighted_energy > 0
    assert face_weight_total > 0

    result = {
        "status": "EXACT_CERTIFICATE",
        "complex": "2-skeleton of the 6-cube",
        "vertices": len(vertices),
        "oriented_edges": len(edges),
        "oriented_square_faces": len(squares),
        "cochain_target": "Z^2",
        "nonzero_burgers_faces": sum(b != (0, 0) for b in burgers),
        "distinct_burgers_vectors": len(set(burgers)),
        "burgers_by_coordinate_pair": {
            f"{i},{j}": pair_counts[(i, j)]
            for i in range(n) for j in range(i + 1, n)
        },
        "weight": "q(x)=F_(popcount(x)+2), positive test weight",
        "weight_is_example_5_3_q": False,
        "weighted_burgers_energy": weighted_energy,
        "face_weight_sum": face_weight_total,
        "d1_d0_square_boundary_check": "passed exactly on all 240 faces",
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

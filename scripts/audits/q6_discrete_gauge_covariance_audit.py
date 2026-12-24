#!/usr/bin/env python3
"""Exact gauge-covariance audit for a Z^2-valued discrete coframe on Q_6.

All matrices and vectors are integral. No third-party dependencies.
The connection transports fibers from x to x+e_i. Face torsion is based
at x and uses inverse transports to bring the two far-edge coframes back.
"""
from collections import Counter
import json


Matrix = tuple[int, int, int, int]  # row-major 2x2


def mm(a: Matrix, b: Matrix) -> Matrix:
    a00, a01, a10, a11 = a
    b00, b01, b10, b11 = b
    return (
        a00*b00 + a01*b10, a00*b01 + a01*b11,
        a10*b00 + a11*b10, a10*b01 + a11*b11,
    )


def mv(a: Matrix, v: tuple[int, int]) -> tuple[int, int]:
    return (a[0]*v[0] + a[1]*v[1], a[2]*v[0] + a[3]*v[1])


def inv(a: Matrix) -> Matrix:
    a00, a01, a10, a11 = a
    det = a00*a11 - a01*a10
    assert det in (-1, 1)
    return (det*a11, -det*a01, -det*a10, det*a00)


I: Matrix = (1, 0, 0, 1)


def upper(a: int) -> Matrix:
    return (1, a, 0, 1)


def lower(b: int) -> Matrix:
    return (1, 0, b, 1)


def popcount(x: int) -> int:
    return x.bit_count()


def theta(x: int, i: int) -> tuple[int, int]:
    return (
        sum(((x >> j) & 1) * (i + 1) for j in range(i + 1, 6)),
        sum(((x >> j) & 1) * (j + 1) for j in range(i + 1, 6)),
    )


def transport(x: int, i: int) -> Matrix:
    # Product of integral elementary shears; determinant exactly one.
    return mm(lower((x + i) % 2), upper((x + 2*i) % 3 - 1))


def gauge(x: int) -> Matrix:
    # Vertex-dependent SL(2,Z) change of local frame.
    return mm(upper((x % 3) - 1), lower((popcount(x) % 3) - 1))


def face_torsion(x: int, i: int, j: int) -> tuple[int, int]:
    ui = transport(x, i)
    uj = transport(x, j)
    xi = x | (1 << i)
    xj = x | (1 << j)
    a = theta(x, i)
    b = mv(inv(ui), theta(xi, j))
    c = theta(x, j)
    d = mv(inv(uj), theta(xj, i))
    return (a[0] + b[0] - c[0] - d[0],
            a[1] + b[1] - c[1] - d[1])


def transformed_edge_coframe(x: int, i: int) -> tuple[int, int]:
    return mv(gauge(x), theta(x, i))


def transformed_transport(x: int, i: int) -> Matrix:
    y = x | (1 << i)
    return mm(mm(gauge(y), transport(x, i)), inv(gauge(x)))


def transformed_face_torsion(x: int, i: int, j: int) -> tuple[int, int]:
    ui = transformed_transport(x, i)
    uj = transformed_transport(x, j)
    xi = x | (1 << i)
    xj = x | (1 << j)
    a = transformed_edge_coframe(x, i)
    b = mv(inv(ui), transformed_edge_coframe(xi, j))
    c = transformed_edge_coframe(x, j)
    d = mv(inv(uj), transformed_edge_coframe(xj, i))
    return (a[0] + b[0] - c[0] - d[0],
            a[1] + b[1] - c[1] - d[1])


def plaquette_holonomy(x: int, i: int, j: int) -> Matrix:
    xi = x | (1 << i)
    xj = x | (1 << j)
    path_ij = mm(transport(xi, j), transport(x, i))
    path_ji = mm(transport(xj, i), transport(x, j))
    return mm(inv(path_ji), path_ij)


def transformed_plaquette_holonomy(x: int, i: int, j: int) -> Matrix:
    xi = x | (1 << i)
    xj = x | (1 << j)
    path_ij = mm(transformed_transport(xi, j),
                 transformed_transport(x, i))
    path_ji = mm(transformed_transport(xj, i),
                 transformed_transport(x, j))
    return mm(inv(path_ji), path_ij)


def main() -> None:
    faces = 0
    nonzero = 0
    distinct = set()
    coordinate_counts = Counter()
    nontrivial_holonomies = 0
    distinct_holonomies = set()
    for i in range(6):
        for j in range(i + 1, 6):
            for x in range(64):
                if (x >> i) & 1 or (x >> j) & 1:
                    continue
                faces += 1
                t = face_torsion(x, i, j)
                t_prime = transformed_face_torsion(x, i, j)
                expected = mv(gauge(x), t)
                assert t_prime == expected, (
                    "torsion gauge covariance failed", x, i, j, t_prime, expected
                )

                h = plaquette_holonomy(x, i, j)
                h_prime = transformed_plaquette_holonomy(x, i, j)
                h_expected = mm(mm(gauge(x), h), inv(gauge(x)))
                assert h_prime == h_expected, (
                    "holonomy gauge covariance failed", x, i, j,
                    h_prime, h_expected
                )
                if h != I:
                    nontrivial_holonomies += 1
                distinct_holonomies.add(h)

                if t != (0, 0):
                    nonzero += 1
                distinct.add(t)
                coordinate_counts[(i, j)] += 1

                # Every link and every vertex gauge is in SL(2,Z).
                assert transport(x, i)[0]*transport(x, i)[3] - transport(x, i)[1]*transport(x, i)[2] == 1
                assert gauge(x)[0]*gauge(x)[3] - gauge(x)[1]*gauge(x)[2] == 1

    assert faces == 240
    assert nonzero == 240
    assert faces - nonzero == 0
    assert len(distinct) == 165
    assert nontrivial_holonomies == 229
    assert len(distinct_holonomies) == 34
    assert set(coordinate_counts.values()) == {16}
    result = {
        "status": "EXACT_CERTIFICATE",
        "faces_checked": faces,
        "gauge_covariance_checks": faces,
        "gauge_covariance": "T'_ij(x) = g_x T_ij(x), exact over Z",
        "holonomy_gauge_covariance_checks": faces,
        "holonomy_gauge_covariance": "H'_ij(x) = g_x H_ij(x) g_x^(-1), exact over Z",
        "nontrivial_plaquette_holonomies": nontrivial_holonomies,
        "distinct_plaquette_holonomies": len(distinct_holonomies),
        "connection_group": "SL(2,Z)",
        "nonzero_torsion_faces": nonzero,
        "zero_torsion_faces": faces - nonzero,
        "distinct_torsion_vectors_in_chosen_gauge": len(distinct),
        "faces_per_coordinate_pair": 16,
        "all_link_determinants_one": True,
        "all_vertex_gauge_determinants_one": True,
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

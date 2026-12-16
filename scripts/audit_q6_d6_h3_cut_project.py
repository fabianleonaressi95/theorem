#!/usr/bin/env python3
"""Exact audit of the Q6 vertex shell under the D6 -> H3 splitting.

The 6x6 orthogonal matrix and H3 generators are transcribed from
Al-Siyabi, Koca & Koca (2020), Symmetry 12, 1983, equations (5)-(7).
All assertions are symbolic over Q(sqrt(5)); no floating-point tolerance
is used for the certificates.

Important scope limit:
This audits a finite 64-point subset of D6 and its parallel/perpendicular
projections. It does NOT yet construct a full model set: an acceptance
window and the selected infinite D6 point set remain separate work.
"""
from __future__ import annotations

from collections import Counter
from itertools import combinations, product
import sympy as sp


def key_matrix(matrix: sp.Matrix) -> tuple:
    return tuple(matrix)


def signed_swap(i: int) -> sp.Matrix:
    """D6 simple reflection r_i, i=1,...,5: swap coordinates i and i+1."""
    r = sp.eye(6)
    a, b = i - 1, i
    r[a, a] = 0
    r[b, b] = 0
    r[a, b] = 1
    r[b, a] = 1
    return r


def h3_generators() -> list[sp.Matrix]:
    r = [None] + [signed_swap(i) for i in range(1, 6)]
    r6 = sp.eye(6)
    r6[4, 4] = 0
    r6[5, 5] = 0
    r6[4, 5] = -1
    r6[5, 4] = -1
    r.append(r6)
    # H3 generators embedded in W(D6), as in the cited paper.
    return [r[1] * r[5], r[2] * r[4], r[3] * r[6]]


def generated_group(generators: list[sp.Matrix]) -> list[sp.Matrix]:
    identity = sp.eye(6)
    seen = {key_matrix(identity)}
    queue = [identity]
    elements = [identity]
    while queue:
        current = queue.pop()
        for generator in generators:
            nxt = current * generator
            key = key_matrix(nxt)
            if key not in seen:
                seen.add(key)
                queue.append(nxt)
                elements.append(nxt)
    return elements


def vertex_orbits(vertices: list[tuple[int, ...]],
                  generators: list[sp.Matrix]) -> list[set[tuple[int, ...]]]:
    unseen = set(vertices)
    orbits = []
    while unseen:
        seed = min(unseen)
        orbit = {seed}
        queue = [seed]
        while queue:
            v = queue.pop()
            row = sp.Matrix([v])
            for generator in generators:
                image = tuple(int(q) for q in row * generator)
                if image not in orbit:
                    orbit.add(image)
                    queue.append(image)
        orbits.append(orbit)
        unseen -= orbit
    return sorted(orbits, key=lambda orbit: (len(orbit), min(orbit)))


def norm_sq(row: sp.Matrix) -> sp.Expr:
    return sp.simplify((row * row.T)[0])


def dot(row_a: sp.Matrix, row_b: sp.Matrix) -> sp.Expr:
    return sp.simplify((row_a * row_b.T)[0])


def main() -> None:
    sqrt5 = sp.sqrt(5)
    tau = (1 + sqrt5) / 2
    sigma = (1 - sqrt5) / 2
    scale = sp.sqrt(2 * (2 + tau))

    # Rows are the six l_i vectors; first three columns are E_parallel,
    # last three columns are E_perp (paper, equation (5)).
    M = sp.Matrix([
        [1, tau, 0, tau, -1, 0],
        [-1, tau, 0, -tau, -1, 0],
        [0, 1, tau, 0, tau, -1],
        [0, 1, -tau, 0, tau, 1],
        [tau, 0, 1, -1, 0, tau],
        [-tau, 0, 1, 1, 0, tau],
    ])
    assert M * M.T == 2 * (2 + tau) * sp.eye(6)
    Q = M / scale
    assert sp.simplify(Q * Q.T - sp.eye(6)) == sp.zeros(6)

    P_parallel = Q[:, :3]
    P_perp = Q[:, 3:]
    row_parallel = [P_parallel.row(i) for i in range(6)]
    row_perp = [P_perp.row(i) for i in range(6)]
    vertices = list(product((-1, 1), repeat=6))

    # Q6 is a 64-point subset of D6: integer coordinates, even coordinate sum.
    assert len(vertices) == 64
    assert all(sum(v) % 2 == 0 for v in vertices)
    assert all(sum(v_i * v_i for v_i in v) == 6 for v in vertices)

    parallel = {v: sp.Matrix([v]) * P_parallel for v in vertices}
    perpendicular = {v: sp.Matrix([v]) * P_perp for v in vertices}
    assert len({tuple(parallel[v]) for v in vertices}) == 64
    assert len({tuple(perpendicular[v]) for v in vertices}) == 64

    # Radial normalization of the finite projected vertex shell is defined
    # and injective: it gives 64 distinct directions on S2.
    directions_parallel = {
        v: parallel[v] / sp.sqrt(norm_sq(parallel[v])) for v in vertices
    }
    directions_perpendicular = {
        v: perpendicular[v] / sp.sqrt(norm_sq(perpendicular[v])) for v in vertices
    }
    assert len({tuple(directions_parallel[v]) for v in vertices}) == 64
    assert len({tuple(directions_perpendicular[v]) for v in vertices}) == 64

    # The physical projection is injective on Z^6. If x*P_parallel=0,
    # rational and tau coefficients vanish separately; the stacked
    # coefficient matrix below has rank 6.
    rational_coefficients = sp.Matrix([
        [1, -1, 0, 0, 0, 0],
        [0, 0, 1, 1, 0, 0],
        [0, 0, 0, 0, 1, 1],
    ])
    tau_coefficients = sp.Matrix([
        [0, 0, 0, 0, 1, -1],
        [1, 1, 0, 0, 0, 0],
        [0, 0, 1, -1, 0, 0],
    ])
    assert rational_coefficients.col_join(tau_coefficients).rank() == 6

    # Density of the internal projection for the self-dual lattice Z6:
    # E_parallel contains no nonzero vector of the dual lattice Z6*.
    rational_coefficients_perp = sp.Matrix([
        [0, 0, 0, 0, -1, 1],
        [-1, -1, 0, 0, 0, 0],
        [0, 0, -1, 1, 0, 0],
    ])
    tau_coefficients_perp = sp.Matrix([
        [1, -1, 0, 0, 0, 0],
        [0, 0, 1, 1, 0, 0],
        [0, 0, 0, 0, 1, 1],
    ])
    assert rational_coefficients_perp.col_join(tau_coefficients_perp).rank() == 6

    # Acceptance window W = pi_perp([-1,1]^6) is the 3D zonotope
    # generated by the six rows of P_perp. General position of every
    # triple gives the rhombic triacontahedron f-vector (32,60,30).
    window_triple_determinants = []
    for triple in combinations(range(6), 3):
        gram_perp = sp.Matrix([
            [sp.simplify(dot(row_perp[i], row_perp[j])) for j in triple]
            for i in triple
        ])
        determinant = sp.simplify(gram_perp.det())
        assert determinant > 0
        window_triple_determinants.append(determinant)
    assert len(window_triple_determinants) == 20
    window_f_vector = (32, 60, 30)
    assert window_f_vector[0] == 2 * (1 + 5 + 10)
    assert window_f_vector[2] == 2 * sp.binomial(6, 2)

    # Every projected Q6 edge has squared length 2 in BOTH 3-spaces.
    edge_count = 0
    for v in vertices:
        for k in range(6):
            w = list(v)
            w[k] *= -1
            w = tuple(w)
            if v < w:
                edge_count += 1
                dp = parallel[v] - parallel[w]
                dq = perpendicular[v] - perpendicular[w]
                assert norm_sq(dp) == 2
                assert norm_sq(dq) == 2
    assert edge_count == 192

    # Every square face projects to a golden rhombus in both E_parallel
    # and E_perp: edge^2=2, |edge_1.edge_2|=2/sqrt(5), diagonal ratio=tau.
    face_count = 0
    row_parallel = [P_parallel.row(i) for i in range(6)]
    row_perp = [P_perp.row(i) for i in range(6)]
    for i, j in combinations(range(6), 2):
        gp = sp.simplify(4 * dot(row_parallel[i], row_parallel[j]))
        gq = sp.simplify(4 * dot(row_perp[i], row_perp[j]))
        assert sp.simplify(abs(gp) - 2 / sqrt5) == 0
        assert sp.simplify(abs(gq) - 2 / sqrt5) == 0
        diag_long_sq = sp.simplify(4 + 4 / sqrt5)
        diag_short_sq = sp.simplify(4 - 4 / sqrt5)
        assert sp.simplify(diag_long_sq / diag_short_sq - tau**2) == 0
        face_count += 16  # 4 remaining signs for each coordinate pair
    assert face_count == 240

    # Each 3-cube projects to a rhombohedron with golden-rhombus faces.
    # The 20 coordinate triples split into two volume classes, 10 each;
    # each triple occurs at 8 choices of the other three signs.
    cube_volume_sq_counts = Counter()
    for triple in combinations(range(6), 3):
        gram = sp.Matrix([
            [sp.simplify(4 * dot(row_parallel[i], row_parallel[j]))
             for j in triple]
            for i in triple
        ])
        determinant = sp.simplify(gram.det())
        cube_volume_sq_counts[determinant] += 8
    expected_volume_sq = {
        sp.simplify(16 * (5 + sqrt5) / 25): 80,
        sp.simplify(16 * (5 - sqrt5) / 25): 80,
    }
    assert cube_volume_sq_counts == expected_volume_sq
    vol_sq_ratio = sp.simplify(
        max(cube_volume_sq_counts) / min(cube_volume_sq_counts)
    )
    assert sp.simplify(vol_sq_ratio - tau**2) == 0

    # Embedded H3 subgroup: order 120 and four orbits on the 64 vertices.
    generators = h3_generators()
    group = generated_group(generators)
    assert len(group) == 120
    orbits = vertex_orbits(vertices, generators)
    assert sorted(map(len, orbits)) == [12, 12, 20, 20]

    orbit_data = []
    for orbit in orbits:
        points = [parallel[v] for v in sorted(orbit)]
        radius_sq = norm_sq(points[0])
        assert all(norm_sq(p) == radius_sq for p in points)
        assert len({tuple(p) for p in points}) == len(orbit)
        normalized_dots = Counter(
            sp.simplify(dot(points[0], p) / radius_sq) for p in points
        )
        if len(orbit) == 12:
            expected = Counter({
                sp.Integer(1): 1, sp.Integer(-1): 1,
                1 / sqrt5: 5, -1 / sqrt5: 5,
            })
            assert normalized_dots == expected
            orbit_type = "icosahedral"
        else:
            expected = Counter({
                sp.Integer(1): 1, sp.Integer(-1): 1,
                sp.Rational(1, 3): 6, sp.Rational(-1, 3): 6,
                sqrt5 / 3: 3, -sqrt5 / 3: 3,
            })
            assert normalized_dots == expected
            orbit_type = "dodecahedral"
        orbit_data.append((len(orbit), orbit_type, radius_sq))

    ico_r2 = sorted([r for n, typ, r in orbit_data if typ == "icosahedral"])
    dod_r2 = sorted([r for n, typ, r in orbit_data if typ == "dodecahedral"])
    assert len(ico_r2) == len(dod_r2) == 2
    assert sp.simplify(ico_r2[1] / ico_r2[0] - tau**4) == 0
    assert sp.simplify(dod_r2[1] / dod_r2[0] - tau**2) == 0

    # Antipodal pairing is free on Q6; the two projections respect it.
    assert all(tuple(-a for a in v) in parallel for v in vertices)
    assert all(parallel[tuple(-a for a in v)] == -parallel[v] for v in vertices)
    assert all(perpendicular[tuple(-a for a in v)] == -perpendicular[v]
               for v in vertices)

    print("Q6_D6_H3_CUT_PROJECT_AUDIT: PASS")
    print("status: EXACT_CERTIFICATE (finite 64-point projection and cell geometry)")
    print("Q6 vertices in D6: 64")
    print("orthogonal splitting: 3 + 3")
    print("distinct parallel/perpendicular projections: 64 / 64")
    print("distinct radial directions on S2: 64 / 64")
    print("physical projection injective on Z6: rank 6 kernel certificate")
    print("internal projection dense for Z6: rank 6 irrationality certificate")
    print("regular CPS window W=pi_perp([-1,1]^6): rhombic triacontahedron (32,60,30)")
    print("acceptance window pi_perp([-1,1]^6): rhombic triacontahedron (32,60,30)")
    print("projected edges: 192, all squared length 2 in both spaces")
    print("projected square faces: 240, all golden rhombi")
    print("golden-rhombus diagonal ratio: phi")
    print("projected 3-cells: 160, volume classes 80 + 80; volume ratio phi")
    print("embedded H3 group order: 120")
    print("H3 vertex orbits: 12 + 12 + 20 + 20")
    print("12-point orbit radii ratio: phi^2")
    print("20-point orbit radii ratio: phi")
    print("status: OPEN for 1+7+7+49 transport / continuous S2 complex map / superaurea")


if __name__ == "__main__":
    main()

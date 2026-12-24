#!/usr/bin/env python3
"""Exact finite-group bridge: T308 tetrahedral circles x Jessen/EJ vertices.

Uses only integer arithmetic and the Python standard library.
"""
from collections import Counter
from itertools import permutations, product

TETRA = ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))
BASE_JESSEN = (2, 1, 0)


def parity(p):
    inversions = sum(p[i] > p[j] for i in range(len(p)) for j in range(i + 1, len(p)))
    return -1 if inversions % 2 else 1


def mat_apply(m, v):
    return tuple(sum(m[i][j] * v[j] for j in range(3)) for i in range(3))


def mat_mul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)) for i in range(3))


def signed_rotation_matrices():
    """All signed permutation matrices with determinant +1 (24 elements)."""
    out = []
    for p in permutations(range(3)):
        for signs in product((-1, 1), repeat=3):
            if parity(p) * signs[0] * signs[1] * signs[2] != 1:
                continue
            out.append(tuple(tuple(signs[i] if p[i] == j else 0 for j in range(3)) for i in range(3)))
    return tuple(out)


def jessen_vertices():
    out = set()
    for p in permutations((2, 1, 0)):
        nz = [i for i, x in enumerate(p) if x]
        for s2, s1 in product((-1, 1), repeat=2):
            v = list(p)
            v[nz[0]] *= s2
            v[nz[1]] *= s1
            out.add(tuple(v))
    return tuple(sorted(out))


def det3(m):
    a, b, c = m
    return (a[0]*(b[1]*c[2]-b[2]*c[1])
            - a[1]*(b[0]*c[2]-b[2]*c[0])
            + a[2]*(b[0]*c[1]-b[1]*c[0]))


def normal_label(image):
    for i, n in enumerate(TETRA):
        if image == n:
            return i, 1
        if image == tuple(-x for x in n):
            return i, -1
    raise AssertionError(("not a cube vertex", image))


def audit():
    group = signed_rotation_matrices()
    assert len(group) == 24 and len(set(group)) == 24
    assert all(det3(g) == 1 for g in group)
    group_set = set(group)
    assert all(mat_mul(a, b) in group_set for a in group for b in group)

    # Recover the S4 permutation and common offset sign from each rotation.
    induced = []
    for g in group:
        labels = [normal_label(mat_apply(g, n)) for n in TETRA]
        sigma = tuple(i for i, _ in labels)
        signs = {s for _, s in labels}
        assert len(set(sigma)) == 4
        assert len(signs) == 1
        delta = signs.pop()
        assert delta == parity(sigma), (g, sigma, delta, parity(sigma))
        induced.append((sigma, delta))
    assert len(set(s for s, _ in induced)) == 24

    # The eight Kabai/T308 face circles form one S4 orbit.
    kabai_circles = tuple((i, eps) for i in range(4) for eps in (-1, 1))
    for g in group:
        for i, eps in kabai_circles:
            j, delta = normal_label(mat_apply(g, TETRA[i]))
            assert (j, delta * eps) in kabai_circles
    base_circle_orbit = set()
    for g in group:
        j, delta = normal_label(mat_apply(g, TETRA[0]))
        base_circle_orbit.add((j, delta))
    assert base_circle_orbit == set(kabai_circles)

    # Jessen vertices are the Extended Jitterbug theta=210° vertices
    # after the independently certified uniform sqrt(6) similarity.
    jessen = jessen_vertices()
    assert len(jessen) == 24
    assert all(sum(x*x for x in v) == 5 for v in jessen)
    images = {mat_apply(g, BASE_JESSEN) for g in group}
    assert images == set(jessen)
    assert len(images) == 24  # trivial stabilizer: the action is regular.
    for rotation in group:
        transformed_vertices = {mat_apply(rotation, vertex) for vertex in jessen}
        assert transformed_vertices == set(jessen)

    # Diagonal S4 action on Jessen vertices x Kabai circles.
    # The first factor is a regular S4 torsor; the product has 8 orbits,
    # each of size 24, represented uniquely by (BASE_JESSEN, circle).
    pairs = {(v, c) for v in jessen for c in kabai_circles}
    remaining = set(pairs)
    orbit_sizes = Counter()
    while remaining:
        seed = min(remaining)
        orbit = set()
        seed_vertex, (i, eps) = seed
        for g in group:
            gv = mat_apply(g, seed_vertex)
            j, delta = normal_label(mat_apply(g, TETRA[i]))
            orbit.add((gv, (j, delta * eps)))
        assert orbit <= pairs
        remaining -= orbit
        orbit_sizes[len(orbit)] += 1
    assert orbit_sizes == Counter({24: 8})

    # The S4 action preserves the K_{2,2,2,2} circle graph.
    # Its nonedges are the four opposite-offset pairs on one normal.
    for g in group:
        image = {}
        for i, eps in kabai_circles:
            j, delta = normal_label(mat_apply(g, TETRA[i]))
            image[(i, eps)] = (j, delta * eps)
        for a in kabai_circles:
            for b in kabai_circles:
                source_nonedge = a[0] == b[0] and a[1] != b[1]
                aa, bb = image[a], image[b]
                target_nonedge = aa[0] == bb[0] and aa[1] != bb[1]
                assert source_nonedge == target_nonedge

    return {
        "proper_cube_rotations": len(group),
        "induced_tetrahedral_permutations": len(set(s for s, _ in induced)),
        "Jessen_EJ_vertex_orbit": len(images),
        "Jessen_stabilizer_size": 1,
        "Kabai_circle_orbit": len(base_circle_orbit),
        "diagonal_product_pairs": len(pairs),
        "diagonal_orbits": sum(orbit_sizes.values()),
        "diagonal_orbit_sizes": dict(sorted(orbit_sizes.items())),
        "K2222_graph_preserved": True,
    }


if __name__ == "__main__":
    result = audit()
    print("T312 S4–Jessen–Kabai coupling audit: PASS")
    for key, value in result.items():
        print(f"{key}: {value}")

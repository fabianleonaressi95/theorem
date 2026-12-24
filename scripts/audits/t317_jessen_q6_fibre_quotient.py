#!/usr/bin/env python3
"""T317 exact S4-equivariant 2:1 quotient from Jessen labels to a Q6 orbit.

The source is the 24-point signed-permutation orbit of (2,1,0), with its
proper cube-rotation S4 action. The target is the T314 natural/contragredient
S4 subgroup H <= GL(3,2) fixing e1, acting on F2^3 x F2^3.

An explicit abstract isomorphism S4(source tetrahedral permutation labels)
-> H is fixed by matching Coxeter generators. The resulting map is
surjective onto one 12-point target orbit and every fibre has size two.

This is a finite-set quotient only. It does NOT assert preservation of
Jessen polyhedron edges/faces or define a cellular/sheaf map.
"""
from itertools import permutations, product
from collections import defaultdict

TETRA = ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))
BASE_VERTEX = (2, 1, 0)
TARGET_SEED = (2, 1)
IDENTITY3 = (1, 2, 4)
IDENTITY4 = (0, 1, 2, 3)


def parity(p):
    return sum(p[i] > p[j] for i in range(len(p)) for j in range(i + 1, len(p))) % 2


def compose_perm(p, q):
    """p after q."""
    return tuple(p[q[i]] for i in range(len(p)))


def inverse_perm(p):
    return tuple(p.index(i) for i in range(len(p)))


def apply_matrix(cols, v):
    out = 0
    for j in range(3):
        if (v >> j) & 1:
            out ^= cols[j]
    return out


def compose_matrix(g, h):
    return tuple(apply_matrix(g, col) for col in h)


def inverse_matrix(cols):
    for candidate in product(range(1, 8), repeat=3):
        if all(apply_matrix(candidate, apply_matrix(cols, x)) == x
               for x in range(8)):
            return candidate
    raise AssertionError("inverse not found")


def matrix_order(g):
    x = IDENTITY3
    for n in range(1, 25):
        x = compose_matrix(g, x)
        if x == IDENTITY3:
            return n
    raise AssertionError("unexpected matrix order")


def build_target_group():
    gl = [g for g in product(range(1, 8), repeat=3)
          if len({apply_matrix(g, x) for x in range(1, 8)}) == 7]
    h = sorted(g for g in gl if apply_matrix(g, 1) == 1)
    assert len(gl) == 168 and len(h) == 24
    hset = set(h)
    assert IDENTITY3 in hset
    assert all(compose_matrix(g, k) in hset for g in h for k in h)
    return h


def find_coxeter_generators(h):
    involutions = [g for g in h if g != IDENTITY3 and matrix_order(g) == 2]
    triples = []
    for a in involutions:
        for b in involutions:
            for c in involutions:
                if matrix_order(compose_matrix(a, b)) != 3:
                    continue
                if matrix_order(compose_matrix(b, c)) != 3:
                    continue
                if compose_matrix(a, c) != compose_matrix(c, a):
                    continue
                generated = {IDENTITY3}
                todo = [IDENTITY3]
                while todo:
                    x = todo.pop()
                    for gen in (a, b, c):
                        y = compose_matrix(x, gen)
                        if y not in generated:
                            generated.add(y)
                            todo.append(y)
                if len(generated) == 24:
                    triples.append((a, b, c))
    assert triples
    return min(triples)


def build_s4_isomorphism(h):
    """Map S4 permutations to H by matching Coxeter generators."""
    ha, hb, hc = find_coxeter_generators(h)
    a, b, c = (1, 0, 2, 3), (0, 2, 1, 3), (0, 1, 3, 2)
    mapping = {IDENTITY4: IDENTITY3}
    todo = [IDENTITY4]
    while todo:
        p = todo.pop(0)
        hp = mapping[p]
        for pg, hg in ((a, ha), (b, hb), (c, hc)):
            q = compose_perm(p, pg)
            hq = compose_matrix(hp, hg)
            if q in mapping:
                assert mapping[q] == hq
            else:
                mapping[q] = hq
                todo.append(q)
    assert len(mapping) == 24 and len(set(mapping.values())) == 24
    for p in mapping:
        for q in mapping:
            assert mapping[compose_perm(p, q)] == compose_matrix(mapping[p], mapping[q])
    return mapping


def signed_rotation_matrices():
    out = []
    for p in permutations(range(3)):
        for signs in product((-1, 1), repeat=3):
            if (-1 if parity(p) else 1) * signs[0] * signs[1] * signs[2] != 1:
                continue
            out.append(tuple(tuple(signs[i] if p[i] == j else 0
                                   for j in range(3)) for i in range(3)))
    assert len(out) == 24
    return out


def spatial_apply(m, v):
    return tuple(sum(m[i][j] * v[j] for j in range(3)) for i in range(3))


def normal_label(v):
    for i, n in enumerate(TETRA):
        if v == n:
            return i, 1
        if v == tuple(-x for x in n):
            return i, -1
    raise AssertionError(v)


def source_data():
    vertices = set()
    for p in permutations((2, 1, 0)):
        for signs in product((-1, 1), repeat=3):
            vertices.add(tuple(signs[i] * p[i] for i in range(3)))
    assert len(vertices) == 24

    rotation_by_sigma = {}
    vertex_to_sigma = {}
    for m in signed_rotation_matrices():
        labels = [normal_label(spatial_apply(m, n)) for n in TETRA]
        sigma = tuple(i for i, _ in labels)
        common_signs = {s for _, s in labels}
        assert len(common_signs) == 1
        vertex = spatial_apply(m, BASE_VERTEX)
        assert vertex not in vertex_to_sigma
        vertex_to_sigma[vertex] = sigma
        rotation_by_sigma[sigma] = m
    assert set(vertex_to_sigma) == vertices
    assert len(rotation_by_sigma) == 24
    return sorted(vertices), vertex_to_sigma, rotation_by_sigma


def dual_apply(g, y):
    """(g^{-1})^T y, with matrices stored by columns."""
    inv = inverse_matrix(g)
    return sum(((inv[j] & y).bit_count() & 1) << j for j in range(3))


def target_apply(g, state):
    x, y = state
    return apply_matrix(g, x), dual_apply(g, y)


def audit():
    h = build_target_group()
    s4_to_h = build_s4_isomorphism(h)
    vertices, vertex_to_sigma, rotation_by_sigma = source_data()

    seed_orbit = {target_apply(g, TARGET_SEED) for g in h}
    assert len(seed_orbit) == 12

    fibres = defaultdict(list)
    vertex_map = {}
    for v in vertices:
        sigma = vertex_to_sigma[v]
        image = target_apply(s4_to_h[sigma], TARGET_SEED)
        vertex_map[v] = image
        fibres[image].append(v)

    assert set(fibres) == seed_orbit
    assert len(fibres) == 12
    assert sorted(len(f) for f in fibres.values()) == [2] * 12

    # Stabilizer of the chosen target state has order 2.
    stabilizer = [g for g in h if target_apply(g, TARGET_SEED) == TARGET_SEED]
    assert len(stabilizer) == 2

    # Equivariance: f(R_sigma v) = rho(sigma) f(v) for every sigma and v.
    for sigma, m in rotation_by_sigma.items():
        hs = s4_to_h[sigma]
        for v in vertices:
            lhs = vertex_map[spatial_apply(m, v)]
            rhs = target_apply(hs, vertex_map[v])
            assert lhs == rhs

    # Exact Jessen oriented-circle intersection graph on the same 24 labels.
    # Each label v defines |x|^2=5 and x.v=5/2. For distinct non-antipodal
    # normals, the two circles meet iff v.w >= -2; antipodal planes are parallel.
    def circles_intersect(v, w):
        if v == w or v == tuple(-x for x in w):
            return False
        return sum(a * b for a, b in zip(v, w)) >= -2

    quotient_patterns = defaultdict(int)
    mixed_pairs = []
    fibre_states = sorted(fibres)
    for i, state_a in enumerate(fibre_states):
        for state_b in fibre_states[i + 1:]:
            pattern = tuple(circles_intersect(v, w)
                            for v in fibres[state_a] for w in fibres[state_b])
            quotient_patterns[pattern] += 1
            if len(set(pattern)) > 1:
                mixed_pairs.append((state_a, state_b, pattern))
    # A graph quotient requires each pair of distinct fibres to be uniformly
    # adjacent or uniformly non-adjacent across all four cross-pairs.
    assert mixed_pairs
    within_fibre_intersections = {
        state: circles_intersect(points[0], points[1])
        for state, points in fibres.items()
    }

    # Report the exact two-point fibres.
    ordered_fibres = sorted((state, tuple(sorted(points)))
                            for state, points in fibres.items())
    print("T317 Jessen-to-Q6 equivariant fibre quotient: PASS")
    print("source vertices:", len(vertices))
    print("target orbit size:", len(seed_orbit))
    print("target stabilizer order:", len(stabilizer))
    print("fibre sizes:", sorted(len(f) for f in fibres.values()))
    print("equivariance checks:", 24 * 24)
    print("fibres (target state -> two source vertices):")
    for state, points in ordered_fibres:
        print(f"  {state}: {points}")
    print("Jessen circle-intersection quotient patterns (4 cross-pairs):")
    for pattern, count in sorted(quotient_patterns.items()):
        print(f"  {pattern}: {count} fibre-pairs")
    print("mixed fibre-pairs (quotient graph obstruction):", len(mixed_pairs))
    print("within-fibre circle intersections:",
          sum(within_fibre_intersections.values()), "of 12")
    print("EXACT INCIDENCE RESULT: the 2:1 partition does not descend to a simple graph quotient.")
    print("BOUNDARY: this is a circle-intersection graph test, not a polyhedral edge/face or sheaf map.")


if __name__ == "__main__":
    audit()

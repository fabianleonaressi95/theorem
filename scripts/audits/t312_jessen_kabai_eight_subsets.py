#!/usr/bin/env python3
"""T312: classify Jessen 8-circle subfamilies against the Kabai/T308 source-extract graph.

Standard library only. Exact integer arithmetic throughout.
"""
from collections import Counter
from itertools import combinations, permutations, product


def jessen_vertices():
    out = set()
    for p in set(permutations((2, 1, 0))):
        for s2, s1 in product((-1, 1), repeat=2):
            out.add(tuple(s2*x if x == 2 else s1*x if x == 1 else 0 for x in p))
    return tuple(sorted(out))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def signed_permutation_group():
    # All 3! coordinate permutations and 2^3 independent sign changes.
    for p in permutations(range(3)):
        for signs in product((-1, 1), repeat=3):
            yield lambda v, p=p, signs=signs: tuple(signs[i]*v[p[i]] for i in range(3))


def kabai_normals():
    return ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))


def audit_t308_candidate_graph():
    circles = [(u, eps) for u in kabai_normals() for eps in (-1, 1)]
    # Distinct-axis pairs intersect twice; the two parallel sections on
    # one axis are disjoint. Thus the circle graph is K_{2,2,2,2}.
    nondegrees = []
    for i, (u, eps) in enumerate(circles):
        non = []
        for j, (w, delta) in enumerate(circles):
            if i != j and u == w:
                non.append(j)
        nondegrees.append(len(non))
    assert len(circles) == 8
    assert nondegrees == [1] * 8
    return circles


def main():
    vertices = jessen_vertices()
    assert len(vertices) == 24
    assert all(sum(x*x for x in v) == 5 for v in vertices)

    index = {v: i for i, v in enumerate(vertices)}
    # For Jessen sections v.x=5/2 on |x|^2=5, two distinct
    # nonparallel sections intersect iff v.w/5 > -1/2, i.e. v.w >= -2.
    # Antipodal normals give distinct parallel planes and are nonadjacent.
    nonadj = [[False]*24 for _ in range(24)]
    for i, j in combinations(range(24), 2):
        nonadj[i][j] = nonadj[j][i] = (dot(vertices[i], vertices[j]) <= -3)

    audit_t308_candidate_graph()

    candidates = set()
    for subset in combinations(range(24), 8):
        if all(sum(1 for j in subset if j != i and nonadj[i][j]) == 1
               for i in subset):
            candidates.add(subset)

    # The complement graph on a Kabai-matching 8-subfamily must be
    # exactly a perfect matching; this is precisely K_{2,2,2,2}.
    group_maps = []
    for action in signed_permutation_group():
        group_maps.append(tuple(index[action(v)] for v in vertices))

    remaining = set(candidates)
    orbit_sizes = Counter()
    representatives = []
    while remaining:
        seed = min(remaining)
        orbit = set()
        for perm_map in group_maps:
            image = tuple(sorted(perm_map[i] for i in seed))
            orbit.add(image)
        # All images must satisfy the same exact graph predicate.
        assert orbit <= candidates
        remaining.difference_update(orbit)
        orbit_sizes[len(orbit)] += 1
        representatives.append((seed, len(orbit)))

    print("T312 exact eight-circle subset classification: PASS")
    print(f"Jessen oriented circles: {len(vertices)}")
    print("Target graph: K_{2,2,2,2} (Kabai/T308 source-extract model; full notebook pending)")
    print(f"Jessen 8-subsets with target induced graph: {len(candidates)}")
    print(f"Orbits under signed coordinate permutations (order 48): {len(representatives)}")
    print("Orbit-size distribution (size: number of orbits):")
    for size, count in sorted(orbit_sizes.items()):
        print(f"  {size}: {count}")
    print("Representatives (vertex coordinates; orbit size):")
    for subset, size in representatives:
        coords = [vertices[i] for i in subset]
        print(f"  {coords} ; orbit={size}")
    print("Interpretation: matching circle-intersection graphs is necessary,")
    print("not sufficient, for a Möbius or projective equivalence.")


if __name__ == "__main__":
    main()

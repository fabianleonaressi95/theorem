#!/usr/bin/env python3
"""Exact H_0 screening for the Q6 Gray-order candidate railway.

This checks the graph-theoretic necessary condition suggested by Adiprasito
§9.3 for d=4, k=2: every initial segment and its complementary suffix must
be connected if their regular-neighbourhood thickenings are to map
injectively on H_0 into the connected ambient 3-manifold.

It does NOT construct the regular-neighbourhood manifolds N_W U, verify
railway Conditions (1)-(3), prove the deformation-retraction claims for
their complements, or establish the envelope condition (4). Therefore it
is a necessary-condition screen, not an octavian railway certificate.
"""
from collections import deque


def gray_code(n):
    return [i ^ (i >> 1) for i in range(1 << n)]


def connected(vertices, n):
    vertices = set(vertices)
    if not vertices:
        return False
    root = min(vertices)
    seen = {root}
    queue = deque([root])
    while queue:
        x = queue.popleft()
        for bit in range(n):
            y = x ^ (1 << bit)
            if y in vertices and y not in seen:
                seen.add(y)
                queue.append(y)
    return seen == vertices


def main():
    n = 6
    order = gray_code(n)
    assert len(order) == 64 and len(set(order)) == 64
    assert all((order[i] ^ order[i + 1]).bit_count() == 1
               for i in range(63))

    failures = []
    for r in range(1, 64):
        prefix = order[:r]
        suffix = order[r:]
        if not connected(prefix, n):
            failures.append((r, "prefix"))
        if suffix and not connected(suffix, n):
            failures.append((r, "suffix"))

    assert not failures, failures
    print("Q6 GRAY INITIAL-SEGMENT H0 SCREEN: PASS")
    print("ordering: 6-bit binary-reflected Gray code")
    print("vertices: 64; consecutive states differ in one bit")
    print("nonempty proper prefixes checked: 63")
    print("nonempty proper suffixes checked: 63")
    print("all induced prefix and suffix subgraphs are connected")
    print("conditional consequence: if the corresponding railway")
    print("neighbourhoods and complements deformation-retract to these")
    print("subgraphs, their H0 maps into connected M are injective.")
    print("OPEN: geometric N_W U, complements, Conditions (1)-(3),")
    print("envelope condition (4), and hereditary link compatibility.")


if __name__ == "__main__":
    main()

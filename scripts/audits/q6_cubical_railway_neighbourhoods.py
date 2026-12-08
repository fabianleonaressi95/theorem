#!/usr/bin/env python3
"""Exact block/handle model for every Q6 initial-segment neighbourhood.

The ambient handlebody H is built from 64 vertex 3-balls B_v and one
1-handle D^2 x [0,1] for each Q6 edge. For a vertex set W, cut every
W--W^c handle at t=1/2. Define N_W as:
  * all B_v with v in W;
  * full handles with both endpoints in W;
  * the [0,1/2] half of each crossing handle.
Define C_W symmetrically on W^c.

Collapsing balls to their centers and handles to their cores gives
N_W ~= Q6[W] and C_W ~= Q6[W^c]. This script certifies the complete
finite graph incidence data for all 63 proper nonempty Gray prefixes.
The geometric deformation retractions follow from the explicit
ball/1-handle product decomposition stated above.

This is a certificate for the cubical codimension-zero thickening model
and the H0 part of (5')-(6'). It does NOT certify railway Conditions
(2)-(4), local link condition (3), hereditary compatibility, or the
degree-k envelope identity.
"""
from collections import deque


def gray_code(n):
    return [i ^ (i >> 1) for i in range(1 << n)]


def q6_edges(n=6):
    return sorted({tuple(sorted((v, v ^ (1 << bit))))
                   for v in range(1 << n) for bit in range(n)
                   if not (v >> bit) & 1})


def components(vertices, edges):
    vertices = set(vertices)
    adjacency = {v: set() for v in vertices}
    for a, b in edges:
        if a in vertices and b in vertices:
            adjacency[a].add(b)
            adjacency[b].add(a)
    result = []
    unseen = set(vertices)
    while unseen:
        root = min(unseen)
        seen = {root}
        queue = deque([root])
        unseen.remove(root)
        while queue:
            v = queue.popleft()
            for u in adjacency[v]:
                if u in unseen:
                    unseen.remove(u)
                    seen.add(u)
                    queue.append(u)
        result.append(seen)
    return result


def induced_edges(vertices, edges):
    vertices = set(vertices)
    return [(a, b) for a, b in edges if a in vertices and b in vertices]


def main():
    n = 6
    vertices = set(range(1 << n))
    edges = q6_edges(n)
    order = gray_code(n)
    assert len(edges) == 192
    assert len(order) == 64 and len(set(order)) == 64
    assert all((order[i] ^ order[i + 1]).bit_count() == 1
               for i in range(63))

    rows = []
    for r in range(1, 64):
        W = set(order[:r])
        X = vertices - W
        eW = induced_edges(W, edges)
        eX = induced_edges(X, edges)
        eCross = [e for e in edges if (e[0] in W) != (e[1] in W)]

        cW = components(W, eW)
        cX = components(X, eX)
        assert len(cW) == 1, ("N_W disconnected", r, len(cW))
        assert len(cX) == 1, ("C_W disconnected", r, len(cX))
        assert len(eW) + len(eX) + len(eCross) == 192

        # A connected graph's first Betti number is E - V + 1.
        beta1_N = len(eW) - len(W) + 1
        beta1_C = len(eX) - len(X) + 1
        assert beta1_N >= 0 and beta1_C >= 0

        # Each crossing 1-handle is cut into two product half-handles.
        # Each same-side handle remains whole in exactly one side.
        assert len(eW) + len(eX) + 2 * len(eCross) == 192 + len(eCross)
        rows.append((r, len(W), len(X), len(eW), len(eX),
                     len(eCross), beta1_N, beta1_C))

    print("Q6 CUBICAL INITIAL-SEGMENT NEIGHBOURHOOD CERTIFICATE: PASS")
    print("ambient handlebody: 64 vertex 3-balls + 192 D2xI handles")
    print("crossing handles: cut at t=1/2 into two product half-handles")
    print("for each 1<=r<=63: N_W retracts to Q6[W]; C_W retracts to Q6[V\\W]")
    print("all 63 N_W connected: PASS")
    print("all 63 complementary C_W connected: PASS")
    print("all 192 handles accounted for as W-W, W-X, X-X: PASS")
    print("r | V_W | V_X | E_WW | E_XX | E_WX | beta1(N) | beta1(C)")
    for row in rows:
        print(" | ".join(map(str, row)))
    print("CONSEQUENCE: the induced maps H0(N_W;Q)->H0(M;Q) and")
    print("H0(C_W;Q)->H0(M;Q) are injective for every proper nonempty prefix,")
    print("because both source manifolds are connected and M is connected.")
    print("OPEN: boundary regular-neighbourhood condition (2), local link")
    print("condition (3), hereditary recursion, envelope (4), and full métro.")


if __name__ == "__main__":
    main()

"""T227 exact audit: top filling of the Johnson graph J(6,3).

The 2-complex is the union of tetrahedral boundary 2-spheres indexed by
4-subsets U of [6]. The audit checks cell counts, edge incidences,
vertex links, and the connected incidence graph over exact finite sets.
"""
from itertools import combinations
from collections import defaultdict, deque

GROUND = tuple(range(6))
TRIPLES = tuple(combinations(GROUND, 3))
FOURSETS = tuple(combinations(GROUND, 4))


def build():
    edges = set()
    faces = set()
    block_vertices = {}
    for u in FOURSETS:
        verts = tuple(combinations(u, 3))
        block_vertices[u] = set(verts)
        for a, b in combinations(verts, 2):
            edges.add(frozenset((a, b)))
        for face in combinations(verts, 3):
            faces.add(frozenset(face))
    return edges, faces, block_vertices


def components(adjacency):
    unseen = set(adjacency)
    out = []
    while unseen:
        root = next(iter(unseen))
        q = deque([root])
        seen = {root}
        unseen.remove(root)
        while q:
            v = q.popleft()
            for w in adjacency[v]:
                if w in unseen:
                    unseen.remove(w)
                    seen.add(w)
                    q.append(w)
        out.append(seen)
    return out


def audit():
    edges, faces, blocks = build()
    assert len(TRIPLES) == 20
    assert len(FOURSETS) == 15
    assert len(edges) == 90
    assert len(faces) == 60

    # Every interface edge is in its unique top block A union B,
    # and is incident to exactly two selected triangular faces.
    edge_faces = defaultdict(int)
    for face in faces:
        assert len(face) == 3
        for a, b in combinations(face, 2):
            edge_faces[frozenset((a, b))] += 1
    assert set(edge_faces) == edges
    assert set(edge_faces.values()) == {2}
    for edge in edges:
        a, b = tuple(edge)
        assert len(set(a) | set(b)) == 4

    # Each vertex link is exactly three disjoint 3-cycles.
    link_data = {}
    for v in TRIPLES:
        link_adj = defaultdict(set)
        for face in faces:
            if v in face:
                a, b = tuple(face - {v})
                link_adj[a].add(b)
                link_adj[b].add(a)
        assert len(link_adj) == 9
        assert set(len(nbrs) for nbrs in link_adj.values()) == {2}
        comps = components(link_adj)
        assert sorted(map(len, comps)) == [3, 3, 3]
        for comp in comps:
            assert all(len(link_adj[x] & comp) == 2 for x in comp)
        link_data[v] = [len(c) for c in comps]

    # Bipartite incidence graph: 20 triples + 15 four-sets, 60 incidences.
    inc = {("v", v): set() for v in TRIPLES}
    inc.update({("b", u): set() for u in FOURSETS})
    for u, verts in blocks.items():
        for v in verts:
            inc[("v", v)].add(("b", u))
            inc[("b", u)].add(("v", v))
    assert sum(map(len, inc.values())) == 120
    assert len(components(inc)) == 1
    incidence_cycle_rank = 60 - 35 + 1
    assert incidence_cycle_rank == 26

    # Homology from a union of 15 S^2 blocks glued at points:
    # b0=1, b1=cycle rank of incidence graph, b2=15.
    f_vector = (20, 90, 60)
    euler = f_vector[0] - f_vector[1] + f_vector[2]
    assert euler == -10
    assert 1 - incidence_cycle_rank + 15 == euler

    return {
        "f_vector": f_vector,
        "blocks": 15,
        "edge_face_incidence": "exactly 2 for every edge",
        "vertex_links": "20 copies of C3 disjoint-union C3 disjoint-union C3",
        "is_2_manifold": False,
        "incidence_graph": {"vertices": 35, "edges": 60, "connected": True,
                            "cycle_rank": 26},
        "integral_homology": {"H0": "Z", "H1": "Z^26", "H2": "Z^15",
                              "Hk_ge_3": "0", "torsion": "none"},
        "euler_characteristic": euler,
    }


if __name__ == "__main__":
    print(audit())

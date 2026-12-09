"""T228 exact audit: closed nonorientable surface with 1-skeleton J(6,3).

Checks the explicit 60-face mixed top/star system, all local manifold
conditions, nonorientability, and integral H1 via Smith normal form.
Requires sympy.
"""
from collections import defaultdict, deque
from itertools import combinations
from sympy import zeros
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

FACES = [["001101","001011","000111"],["001110","001101","001011"],["010011","001011","000111"],["010101","001101","000111"],["010110","001110","000111"],["010110","010101","000111"],["010110","010101","010011"],["011001","010101","010011"],["011010","010011","001011"],["011010","010110","001110"],["011010","011001","001011"],["011100","001110","001101"],["011100","011001","001101"],["011100","011001","010101"],["011100","011010","010110"],["100011","010011","000111"],["100101","010101","001101"],["100101","100011","000111"],["100110","001110","000111"],["100110","100101","000111"],["101001","011001","001011"],["101001","011001","001101"],["101001","100011","001011"],["101001","100101","100011"],["101010","001110","001011"],["101010","011010","001110"],["101010","100011","001011"],["101010","100110","100011"],["101100","011100","001110"],["101100","100101","001101"],["101100","100110","001110"],["101100","101001","001101"],["101100","101010","100110"],["101100","101010","101001"],["110001","011001","010011"],["110001","100011","010011"],["110001","100101","010101"],["110001","101001","100101"],["110010","010110","010011"],["110010","011010","010011"],["110010","100110","010110"],["110010","100110","100011"],["110010","101010","011010"],["110010","110001","100011"],["110100","011100","010101"],["110100","011100","010110"],["110100","100110","010110"],["110100","100110","100101"],["110100","101100","100101"],["110100","110001","010101"],["110100","110010","110001"],["111000","011010","011001"],["111000","011100","011010"],["111000","101010","101001"],["111000","101100","011100"],["111000","110001","011001"],["111000","110001","101001"],["111000","110010","101010"],["111000","110100","101100"],["111000","110100","110010"]]

VERTICES = tuple(
    "".join("1" if i in s else "0" for i in range(6))
    for s in combinations(range(6), 3)
)
VID = {v: i for i, v in enumerate(VERTICES)}
EDGES = tuple(
    tuple(sorted((a, b))) for a, b in combinations(VERTICES, 2)
    if sum(x != y for x, y in zip(a, b)) == 2
)
EID = {e: i for i, e in enumerate(EDGES)}


def edge_key(a, b):
    return tuple(sorted((a, b)))


def connected_components(adjacency):
    unseen = set(adjacency)
    comps = []
    while unseen:
        root = next(iter(unseen))
        q = [root]
        comp = set()
        while q:
            v = q.pop()
            if v in comp:
                continue
            comp.add(v)
            unseen.discard(v)
            q.extend(adjacency[v] - comp)
        comps.append(comp)
    return comps


def audit():
    assert len(VERTICES) == 20
    assert len(EDGES) == 90
    assert len(FACES) == 60
    assert len({tuple(sorted(f)) for f in FACES}) == 60
    assert all(len(set(f)) == 3 for f in FACES)
    assert all(v in VID and v.count("1") == 3 for f in FACES for v in f)

    # Every listed face is a triangle of the Johnson graph.
    for f in FACES:
        for a, b in combinations(f, 2):
            assert edge_key(a, b) in EID

    edge_faces = defaultdict(list)
    for fi, face in enumerate(FACES):
        a, b, c = sorted(face)
        # Boundary of [a,b,c] = [b,c] - [a,c] + [a,b].
        for e, coeff in ((edge_key(b, c), 1),
                         (edge_key(a, c), -1),
                         (edge_key(a, b), 1)):
            edge_faces[e].append((fi, coeff))
    assert set(edge_faces) == set(EDGES)
    assert all(len(inc) == 2 for inc in edge_faces.values())

    # Every vertex link is one connected 2-regular graph on 9 vertices.
    link_sizes = {}
    for v in VERTICES:
        link = defaultdict(set)
        for face in FACES:
            if v in face:
                a, b = [x for x in face if x != v]
                link[a].add(b)
                link[b].add(a)
        assert len(link) == 9
        assert set(map(len, link.values())) == {2}
        assert len(connected_components(link)) == 1
        link_sizes[v] = len(link)

    # The 1-skeleton is connected.
    graph = {v: set() for v in VERTICES}
    for a, b in EDGES:
        graph[a].add(b)
        graph[b].add(a)
    assert len(connected_components(graph)) == 1

    # Count top and star triangles.
    top = star = 0
    for face in FACES:
        triples = [{i for i, bit in enumerate(v) if bit == "1"}
                   for v in face]
        if len(set.union(*triples)) == 4:
            top += 1
        elif len(set.intersection(*triples)) == 2:
            star += 1
        else:
            raise AssertionError("triangle is neither top nor star")
    assert (top, star) == (30, 30)

    # Orientability: face signs must make the two induced orientations
    # cancel on each common edge. A contradiction proves nonorientability.
    dual = defaultdict(list)
    for edge, inc in edge_faces.items():
        (f, cf), (g, cg) = inc
        rel = -cf * cg
        dual[f].append((g, rel))
        dual[g].append((f, rel))
    signs = {}
    orientable = True
    for root in range(len(FACES)):
        if root in signs:
            continue
        signs[root] = 1
        q = [root]
        while q:
            f = q.pop()
            for g, rel in dual[f]:
                expected = signs[f] * rel
                if g not in signs:
                    signs[g] = expected
                    q.append(g)
                elif signs[g] != expected:
                    orientable = False
    assert not orientable

    # Integral H1: use the fundamental-cycle coordinates determined by
    # a spanning tree. Chord coefficients give an integral basis of ker d1.
    parent = {VERTICES[0]: None}
    tree_edges = set()
    q = deque([VERTICES[0]])
    while q:
        v = q.popleft()
        for w in graph[v]:
            if w not in parent:
                parent[w] = v
                tree_edges.add(edge_key(v, w))
                q.append(w)
    assert len(tree_edges) == 19
    non_tree = [e for e in EDGES if e not in tree_edges]
    assert len(non_tree) == 71
    chord_row = {e: i for i, e in enumerate(non_tree)}

    B = zeros(71, 60)
    for j, face in enumerate(FACES):
        a, b, c = sorted(face)
        boundary_terms = ((edge_key(b, c), 1),
                          (edge_key(a, c), -1),
                          (edge_key(a, b), 1))
        for edge, coeff in boundary_terms:
            if edge in chord_row:
                B[chord_row[edge], j] = coeff

    SNF = smith_normal_form(B, domain=ZZ)
    invariants = [
        abs(int(SNF[i, i]))
        for i in range(min(SNF.rows, SNF.cols))
        if SNF[i, i] != 0
    ]
    assert len(invariants) == 60
    assert invariants.count(1) == 59
    assert invariants.count(2) == 1
    assert all(d > 0 for d in invariants)

    chi = len(VERTICES) - len(EDGES) + len(FACES)
    assert chi == -10
    return {
        "f_vector": (20, 90, 60),
        "euler_characteristic": chi,
        "edge_incidence": "2 on every edge",
        "vertex_links": "20 copies of C9",
        "connected_closed_2_manifold": True,
        "top_faces": top,
        "star_faces": star,
        "orientable": False,
        "nonorientable_genus": 12,
        "cycle_lattice_rank": 71,
        "boundary2_snf": {"rank": 60, "invariants": invariants},
        "integral_homology": {
            "H0": "Z", "H1": "Z^11 + Z/2", "H2": "0", "torsion": "Z/2"
        },
    }


if __name__ == "__main__":
    print(audit())

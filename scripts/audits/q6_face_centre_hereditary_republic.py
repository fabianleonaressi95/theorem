#!/usr/bin/env python3
"""Hereditary Q6 republic with a globally compatible face-centre order.

Triangulate each cubical square by coning its boundary 4-cycle to a new
face-centre vertex. The original 64 vertices still induce exactly Q6.
Insert each face centre between the second and third (Gray-ranked) corners
of its square. This yields st-orderings on every vertex link.

The audit checks:
* f-vector (304, 1152, 960) and induced core graph Q6;
* all 2,000 prefix/suffix cuts in all 304 vertex links are connected;
* all global prefix/suffix H1 gates by exact rational ranks of the cubical
  square-boundary matrices on the 64-core Gray prefixes/suffixes;
* the local face-centre fans add no H1 (partial fans are cones on paths;
  complete fans fill the corresponding square).

This is a republic/tabula and hereditary-order certificate. It is NOT yet
the codimension-zero railway U in the ambient S6, nor Conditions (1)-(4)
or the actual manifold-piece injections (5')-(6').
"""
from collections import defaultdict, deque
from itertools import combinations
import json

from sympy import QQ
from sympy.polys.matrices import DomainMatrix


N = 6
CORE = tuple(range(1 << N))
CORE_ORDER = tuple(i ^ (i >> 1) for i in range(1 << N))
CORE_RANK = {v: i for i, v in enumerate(CORE_ORDER)}


def square_descriptors():
    out = []
    for i, j in combinations(range(N), 2):
        other = [k for k in range(N) if k not in (i, j)]
        for bits in range(1 << len(other)):
            base = sum(((bits >> q) & 1) << k
                       for q, k in enumerate(other))
            v00 = base
            v10 = base | (1 << i)
            v01 = base | (1 << j)
            v11 = base | (1 << i) | (1 << j)
            # Boundary cycle in the square.
            out.append((v00, v10, v11, v01))
    return tuple(out)


SQUARES = square_descriptors()
assert len(SQUARES) == 240


def cube_edges():
    return tuple(sorted({
        tuple(sorted((v, v ^ (1 << bit)))
        for v in CORE for bit in range(N)
        if not ((v >> bit) & 1)
    }))


CORE_EDGES = cube_edges()


def build_republic():
    """Return global vertex order, edges, triangles, and square-centre data."""
    gap_centres = defaultdict(list)
    centre_data = {}
    next_vertex = 64

    for square_id, corners in enumerate(SQUARES):
        ordered = tuple(sorted(corners, key=CORE_RANK.__getitem__))
        # The Gray order cuts every square into two adjacent pairs.
        assert (ordered[0] ^ ordered[1]).bit_count() == 1
        assert (ordered[2] ^ ordered[3]).bit_count() == 1
        centre = next_vertex
        next_vertex += 1
        gap = CORE_RANK[ordered[1]] + 1
        gap_centres[gap].append(centre)
        centre_data[centre] = {
            "square_id": square_id,
            "corners_cycle": corners,
            "corners_gray_order": ordered,
            "gap": gap,
        }

    order = []
    for gap in range(65):
        order.extend(sorted(gap_centres[gap]))
        if gap < 64:
            order.append(CORE_ORDER[gap])
    assert len(order) == 304 and len(set(order)) == 304
    global_rank = {v: i for i, v in enumerate(order)}

    edges = set(CORE_EDGES)
    triangles = set()
    for centre, data in centre_data.items():
        cycle = data["corners_cycle"]
        for v in cycle:
            edges.add(tuple(sorted((centre, v))))
        for i in range(4):
            a, b = cycle[i], cycle[(i + 1) % 4]
            triangles.add(tuple(sorted((centre, a, b))))

    assert len(edges) == 1152
    assert len(triangles) == 960
    # The induced subgraph on the original 64 vertices is exactly Q6.
    induced_core_edges = {e for e in edges if e[0] < 64 and e[1] < 64}
    assert induced_core_edges == set(CORE_EDGES)
    assert all(t[0] < 64 and t[1] < 64 and t[2] >= 64 for t in triangles)
    return tuple(order), global_rank, edges, triangles, centre_data


def connected(nodes, adjacency):
    nodes = set(nodes)
    if not nodes:
        return True
    seen = {next(iter(nodes))}
    stack = list(seen)
    while stack:
        v = stack.pop()
        for u in adjacency.get(v, set()) & nodes:
            if u not in seen:
                seen.add(u)
                stack.append(u)
    return seen == nodes


def link_graphs(triangles):
    links = {v: defaultdict(set) for v in range(304)}
    for a, b, c in triangles:
        links[a][b].add(c); links[a][c].add(b)
        links[b][a].add(c); links[b][c].add(a)
        links[c][a].add(b); links[c][b].add(a)
    return links


def audit_link_orders(order, global_rank, triangles):
    links = link_graphs(triangles)
    cuts = 0
    degree_histogram = defaultdict(int)
    for vertex, adjacency in links.items():
        neighbours = sorted(adjacency, key=global_rank.__getitem__)
        degree_histogram[len(neighbours)] += 1
        # The st-numbering criterion: every non-endpoint has both an
        # earlier and a later neighbour in its link graph.
        for i, neighbour in enumerate(neighbours):
            if i == 0 or i == len(neighbours) - 1:
                continue
            earlier = any(global_rank[u] < global_rank[neighbour]
                          for u in adjacency[neighbour])
            later = any(global_rank[u] > global_rank[neighbour]
                        for u in adjacency[neighbour])
            assert earlier and later, (vertex, neighbour, i)
        for cut in range(1, len(neighbours)):
            assert connected(neighbours[:cut], adjacency), (vertex, cut, "prefix")
            assert connected(neighbours[cut:], adjacency), (vertex, cut, "suffix")
            cuts += 1
    assert dict(degree_histogram) == {4: 240, 21: 64}
    assert cuts == 2000
    return {
        "links_checked": len(links),
        "link_degree_histogram": dict(degree_histogram),
        "prefix_suffix_cuts_checked": cuts,
        "all_link_prefixes_connected": True,
        "all_link_suffixes_connected": True,
        "all_links_have_st_ordering": True,
    }


def core_h1(vertices):
    """Exact H1 of the induced cubical 2-complex on a core vertex set."""
    vertices = set(vertices)
    edges = tuple(e for e in CORE_EDGES
                  if e[0] in vertices and e[1] in vertices)
    edge_index = {e: i for i, e in enumerate(edges)}
    faces = tuple(sq for sq in SQUARES if set(sq) <= vertices)

    # Orient each square around its boundary cycle.
    entries = {}
    for col, cycle in enumerate(faces):
        for i in range(4):
            a, b = cycle[i], cycle[(i + 1) % 4]
            edge = tuple(sorted((a, b)))
            entries[(edge_index[edge], col)] = 1 if a < b else -1

    rank_d2 = int(DomainMatrix.from_dok(
        entries, (len(edges), len(faces)), QQ
    ).rank()) if faces else 0

    if not vertices:
        components = 0
    else:
        adjacency = {v: set() for v in vertices}
        for a, b in edges:
            adjacency[a].add(b); adjacency[b].add(a)
        unseen = set(vertices)
        components = 0
        while unseen:
            components += 1
            root = unseen.pop()
            stack = [root]
            while stack:
                v = stack.pop()
                for u in adjacency[v] & unseen:
                    unseen.remove(u); stack.append(u)

    rank_d1 = len(vertices) - components
    beta1 = len(edges) - rank_d1 - rank_d2
    assert beta1 >= 0
    return {
        "vertices": len(vertices), "edges": len(edges),
        "squares": len(faces), "components": components,
        "rank_d2_over_Q": rank_d2, "beta1_over_Q": beta1,
    }


def audit_global_prefixes(order, global_rank, centre_data):
    rows = []
    for cut in range(1, len(order)):
        prefix = set(order[:cut])
        suffix = set(order[cut:])
        prefix_core = tuple(v for v in CORE_ORDER if v in prefix)
        suffix_core = tuple(v for v in CORE_ORDER if v in suffix)
        s = len(prefix_core)
        assert prefix_core == CORE_ORDER[:s]
        assert suffix_core == CORE_ORDER[s:]

        hp = core_h1(prefix_core)
        hs = core_h1(suffix_core)
        assert hp["beta1_over_Q"] == hs["beta1_over_Q"] == 0

        # Check the local fan type in every square. The centre is inserted
        # between the middle two Gray-ranked corners, so each induced
        # proper corner set is a path, never a disconnected set.
        for centre, data in centre_data.items():
            cycle = data["corners_cycle"]
            pcount = sum(v in prefix for v in cycle)
            scount = sum(v in suffix for v in cycle)
            pcentre = centre in prefix
            scentre = centre in suffix
            assert pcount + scount == 4
            if pcentre:
                assert pcount >= 2
            else:
                assert pcount <= 2
            if scentre:
                assert scount >= 2
            else:
                assert scount <= 2
            if 0 < pcount < 4:
                selected = [v for v in cycle if v in prefix]
                assert connected(selected, {
                    cycle[i]: {cycle[(i - 1) % 4], cycle[(i + 1) % 4]}
                    for i in range(4)
                })
            if 0 < scount < 4:
                selected = [v for v in cycle if v in suffix]
                assert connected(selected, {
                    cycle[i]: {cycle[(i - 1) % 4], cycle[(i + 1) % 4]}
                    for i in range(4)
                })

        rows.append({
            "cut": cut, "prefix_vertices": len(prefix),
            "suffix_vertices": len(suffix),
            "prefix_core_vertices": s,
            "suffix_core_vertices": 64 - s,
            "prefix_core_beta1": hp["beta1_over_Q"],
            "suffix_core_beta1": hs["beta1_over_Q"],
            "all_square_fans_are_path_or_cycle_cones": True,
        })
    assert len(rows) == 303
    return rows


def build_report():
    order, global_rank, edges, triangles, centre_data = build_republic()
    link_report = audit_link_orders(order, global_rank, triangles)
    global_rows = audit_global_prefixes(order, global_rank, centre_data)

    # Check the Gray square-cut property independently.
    assert len(SQUARES) == 240
    assert len(CORE_EDGES) == 192
    assert len(centre_data) == 240

    return {
        "status": "PASS_Q6_FACE_CENTRE_HEREDITARY_REPUBLIC",
        "ambient_core": "cubical 2-skeleton of the 6-cube",
        "simplicial_republic": "each square coned to its own face-centre",
        "f_vector": [304, len(edges), len(triangles)],
        "core": {
            "vertices": 64, "edges": 192,
            "induced_subcomplex": "exactly Q6 graph; no added core-core edges",
        },
        "global_order": {
            "core_order": "binary-reflected Gray code",
            "face_centre_rule": "insert between the second and third Gray-ranked corners of its square",
            "vertices_ordered": len(order),
            "global_prefix_suffix_cuts_checked": len(global_rows),
            "all_core_prefix_suffix_H1_zero_over_Q": True,
            "all_face_centre_fans_are_path_or_cycle_cones": True,
        },
        "hereditary_links": link_report,
        "scope": (
            "This is an explicit simplicial republic/tabula and hereditary "
            "link-order certificate. It does not construct the codimension-zero "
            "railway U in the ambient S6, nor verify railway Conditions (1)-(4) "
            "or the actual manifold-piece injections (5')-(6')."
        ),
        "global_rows": global_rows,
    }


if __name__ == "__main__":
    report = build_report()
    print(json.dumps(report, indent=2))
    print("Q6 FACE-CENTRE HEREDITARY REPUBLIC: PASS")
    print("f-vector: 304 vertices, 1152 edges, 960 triangles")
    print("64 core vertices induce exactly Q6 (192 edges)")
    print("all 2000 local-link prefix/suffix cuts connected")
    print("all 303 global prefix/suffix cuts pass the exact core H1 gate")

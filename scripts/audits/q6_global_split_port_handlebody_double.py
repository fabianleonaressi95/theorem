#!/usr/bin/env python3
"""Global Q6 split-port PL handlebody and its double.

The core is the 3-subdivision of Q6. Each block is a cone over the
split-port link S2. Each Q6 edge is a 3-ball handle with two subdivided
triangular attaching disks and a symmetric core-edge link. Interior faces
with only boundary vertices are stellarly subdivided before doubling, so
the double is an honest simplicial complex rather than a delta-complex.

The audit certifies the global PL manifold, induced core, all local
initial-star link types, and an st-numbering of the core. It separately
reports the H0 complement gate: local manifold links do not imply that
every star-union complement is connected.
"""
from collections import defaultdict
from itertools import combinations
import hashlib
import json
import struct

import numpy as np
import scipy.sparse as sp
from scipy.sparse.csgraph import connected_components


def connected(adj, nodes):
    """Return connectivity of the induced subgraph on nodes."""
    allowed = set(nodes)
    if not allowed:
        return True
    start = next(iter(allowed))
    seen = {start}
    todo = [start]
    while todo:
        a = todo.pop()
        for b in adj[a]:
            if b in allowed and b not in seen:
                seen.add(b)
                todo.append(b)
    return seen == allowed


def components(adj, nodes):
    remaining = set(nodes)
    sizes = []
    while remaining:
        start = next(iter(remaining))
        remaining.remove(start)
        seen = {start}
        todo = [start]
        while todo:
            a = todo.pop()
            for b in adj[a]:
                if b in remaining:
                    remaining.remove(b)
                    seen.add(b)
                    todo.append(b)
        sizes.append(len(seen))
    return sorted(sizes, reverse=True)


def local_link():
    cycle = [z for i in range(6) for z in (2*i, 2*i+1)]
    p = [2*i for i in range(6)]
    x = [2*i+1 for i in range(6)]
    P, Q = 12, 13
    faces = set()
    for i in range(12):
        a, b = cycle[i], cycle[(i+1) % 12]
        faces.add(tuple(sorted((P, a, b))))
        faces.add(tuple(sorted((Q, b, a))))
    ports = {}
    centers = {}
    nxt = 14
    for i in range(6):
        pi, xi = p[i], x[i]
        faces.remove(tuple(sorted((P, pi, xi))))
        faces.remove(tuple(sorted((P, x[i-1], pi))))
        ai, ci = nxt, nxt+1
        nxt += 2
        for tri in (
            (P, x[i-1], ai), (x[i-1], pi, ai),
            (pi, ai, ci), (ai, P, ci),
            (P, xi, ci), (xi, pi, ci),
        ):
            faces.add(tuple(sorted(tri)))
        ports[i] = (pi, ai, ci)
    # Subdivide each corner port face by an interior disk vertex.
    for i, (pi, ai, ci) in ports.items():
        face = tuple(sorted((pi, ai, ci)))
        assert face in faces
        faces.remove(face)
        b = nxt
        nxt += 1
        centers[i] = b
        for tri in ((pi, ai, b), (ai, ci, b), (ci, pi, b)):
            faces.add(tuple(sorted(tri)))
    return set(range(nxt)), faces, p, x, ports, centers


def face_incidence(tets):
    out = defaultdict(list)
    for ti, t in enumerate(tets):
        for i in range(4):
            out[tuple(sorted(t[:i] + t[i+1:]))].append(ti)
    return out


def simplex_sets(tets):
    edges = set()
    vertices = set()
    for t in tets:
        vertices.update(t)
        edges.update(tuple(sorted(e)) for e in combinations(t, 2))
    return vertices, edges


def boundary_data(tets):
    inc = face_incidence(tets)
    boundary_faces = {f for f, ids in inc.items() if len(ids) == 1}
    boundary_vertices = {v for f in boundary_faces for v in f}
    boundary_edges = {
        tuple(sorted(e))
        for f in boundary_faces
        for e in combinations(f, 2)
    }
    return inc, boundary_faces, boundary_vertices, boundary_edges


def surface_kind(triangles):
    if not triangles:
        return "empty"
    triangles = [tuple(sorted(t)) for t in triangles]
    edge_inc = defaultdict(list)
    vlinks = defaultdict(list)
    vertices = set()
    for i, tri in enumerate(triangles):
        vertices.update(tri)
        for e in combinations(tri, 2):
            edge_inc[tuple(sorted(e))].append(i)
        for v in tri:
            vlinks[v].append(tuple(z for z in tri if z != v))
    if any(len(ids) not in (1, 2) for ids in edge_inc.values()):
        return "bad-edge-incidence"
    dual = defaultdict(set)
    for ids in edge_inc.values():
        if len(ids) == 2:
            a, b = ids
            dual[a].add(b)
            dual[b].add(a)
    if not connected(dual, set(range(len(triangles)))):
        return "disconnected"
    for v, local in vlinks.items():
        adj = defaultdict(set)
        for a, b in local:
            adj[a].add(b)
            adj[b].add(a)
        if not all(len(adj[z]) in (1, 2) for z in adj):
            return "bad-vertex-link-degree"
        if not connected(adj, set(adj)):
            return "disconnected-vertex-link"
    boundary = [e for e, ids in edge_inc.items() if len(ids) == 1]
    chi = len(vertices) - len(edge_inc) + len(triangles)
    if not boundary:
        if chi != 2:
            return "closed-euler-not-sphere"
        for local in vlinks.values():
            adj = defaultdict(set)
            for a, b in local:
                adj[a].add(b)
                adj[b].add(a)
            if not all(len(adj[z]) == 2 for z in adj):
                return "closed-not-sphere"
        return "sphere"
    badj = defaultdict(set)
    for a, b in boundary:
        badj[a].add(b)
        badj[b].add(a)
    if not all(len(badj[z]) == 2 for z in badj):
        return "bad-boundary-link"
    if not connected(badj, set(badj)):
        return "multiple-boundary-circles"
    return "disk" if chi == 1 else "boundary-euler-not-disk"


def audit_surface(triangles, expected_chi):
    triangles = [tuple(sorted(t)) for t in triangles]
    edge_inc = defaultdict(list)
    vlinks = defaultdict(list)
    vertices = set()
    for i, tri in enumerate(triangles):
        vertices.update(tri)
        for e in combinations(tri, 2):
            edge_inc[tuple(sorted(e))].append(i)
        for v in tri:
            vlinks[v].append(tuple(z for z in tri if z != v))
    assert all(len(ids) == 2 for ids in edge_inc.values()), "boundary not closed"
    dual = defaultdict(set)
    for ids in edge_inc.values():
        a, b = ids
        dual[a].add(b)
        dual[b].add(a)
    assert connected(dual, set(range(len(triangles)))), "boundary disconnected"
    for v, local in vlinks.items():
        adj = defaultdict(set)
        for a, b in local:
            adj[a].add(b)
            adj[b].add(a)
        assert all(len(adj[z]) == 2 for z in adj), ("boundary vertex link", v)
        assert connected(adj, set(adj)), ("boundary vertex link disconnected", v)
    chi = len(vertices) - len(edge_inc) + len(triangles)
    assert chi == expected_chi, (chi, expected_chi)
    return {"vertices": len(vertices), "edges": len(edge_inc),
            "triangles": len(triangles), "euler_characteristic": chi}


def audit_orientability(tets, closed):
    inc = face_incidence(tets)
    expected = (2,) if closed else (1, 2)
    assert all(len(ids) in expected for ids in inc.values())
    adj = defaultdict(list)
    for f, ids in inc.items():
        if len(ids) == 2:
            a, b = ids
            i = next(i for i, v in enumerate(tets[a]) if v not in f)
            j = next(j for j, v in enumerate(tets[b]) if v not in f)
            relation = -((-1) ** (i+j))
            adj[a].append((b, relation))
            adj[b].append((a, relation))
    signs = {}
    for start in range(len(tets)):
        if start in signs:
            continue
        signs[start] = 1
        todo = [start]
        while todo:
            a = todo.pop()
            for b, rel in adj[a]:
                wanted = signs[a] * rel
                if b in signs:
                    assert signs[b] == wanted, "orientation conflict"
                else:
                    signs[b] = wanted
                    todo.append(b)
    return True


def audit_3manifold_with_boundary(tets):
    inc, boundary_faces, boundary_vertices, boundary_edges = boundary_data(tets)
    assert all(len(ids) in (1, 2) for ids in inc.values())
    vertices, edges = simplex_sets(tets)
    vertex_links = defaultdict(list)
    edge_links = defaultdict(list)
    for t in tets:
        for v in t:
            vertex_links[v].append(tuple(z for z in t if z != v))
        for a, b in combinations(t, 2):
            edge_links[tuple(sorted((a, b)))].append(
                tuple(sorted(z for z in t if z not in (a, b)))
            )
    for v, link in vertex_links.items():
        kind = surface_kind(link)
        assert kind in ("disk", "sphere"), ("bad vertex link", v, kind)
    for e, segments in edge_links.items():
        adj = defaultdict(set)
        for a, b in segments:
            adj[a].add(b)
            adj[b].add(a)
        deg = [len(adj[z]) for z in adj]
        circle = all(d == 2 for d in deg) and connected(adj, set(adj))
        interval = (deg.count(1) == 2 and all(d in (1, 2) for d in deg)
                    and connected(adj, set(adj)))
        assert circle or interval, ("bad edge link", e, deg)
    dual = defaultdict(set)
    for ids in inc.values():
        if len(ids) == 2:
            a, b = ids
            dual[a].add(b)
            dual[b].add(a)
    assert connected(dual, set(range(len(tets)))), "handlebody disconnected"
    audit_orientability(tets, closed=False)
    chi = len(vertices) - len(edges) + len(inc) - len(tets)
    return {
        "vertices": len(vertices), "edges": len(edges),
        "triangles": len(inc), "tetrahedra": len(tets),
        "euler_characteristic": chi,
        "boundary_triangles": len(boundary_faces),
        "boundary_vertices": len(boundary_vertices),
    }


def audit_closed_3manifold(tets):
    inc = face_incidence(tets)
    assert all(len(ids) == 2 for ids in inc.values()), "not closed"
    vertices, edges = simplex_sets(tets)
    vertex_links = defaultdict(list)
    edge_links = defaultdict(list)
    for t in tets:
        for v in t:
            vertex_links[v].append(tuple(z for z in t if z != v))
        for a, b in combinations(t, 2):
            edge_links[tuple(sorted((a, b)))].append(
                tuple(sorted(z for z in t if z not in (a, b)))
            )
    for v, link in vertex_links.items():
        kind = surface_kind(link)
        assert kind == "sphere", ("bad closed vertex link", v, kind)
    for e, segments in edge_links.items():
        adj = defaultdict(set)
        for a, b in segments:
            adj[a].add(b)
            adj[b].add(a)
        assert all(len(adj[z]) == 2 for z in adj)
        assert connected(adj, set(adj)), ("bad edge link", e)
    dual = defaultdict(set)
    for ids in inc.values():
        a, b = ids
        dual[a].add(b)
        dual[b].add(a)
    assert connected(dual, set(range(len(tets)))), "double disconnected"
    audit_orientability(tets, closed=True)
    chi = len(vertices) - len(edges) + len(inc) - len(tets)
    assert chi == 0, ("closed orientable 3-manifold chi", chi)
    return {"vertices": len(vertices), "edges": len(edges),
            "triangles": len(inc), "tetrahedra": len(tets),
            "euler_characteristic": chi,
            "vertex_links": "S2", "edge_links": "S1",
            "orientable": True}



def sha256_simplices(simplices):
    """Hash a canonical set of simplices with length-prefixed little-endian uint32 labels."""
    canonical = sorted({
        tuple(sorted(int(v) for v in simplex))
        for simplex in simplices
    })
    digest = hashlib.sha256()
    for simplex in canonical:
        digest.update(struct.pack("<I", len(simplex)))
        digest.update(struct.pack("<" + "I" * len(simplex), *simplex))
    return digest.hexdigest()


def sha256_integer_sequence(values):
    """Hash an ordered integer sequence with an explicit length prefix."""
    values = tuple(int(v) for v in values)
    digest = hashlib.sha256()
    digest.update(struct.pack("<Q", len(values)))
    if values:
        digest.update(struct.pack("<" + "I" * len(values), *values))
    return digest.hexdigest()


def st_numbering(adj, s, t):
    """Even-Tarjan st-numbering for a 2-connected graph."""
    n = len(adj)
    pre = [-1] * n
    parent = [-1] * n
    low = [0] * n
    dfs_order = []
    pre[s] = 0
    dfs_order.append(s)
    pre[t] = 1
    parent[t] = s
    dfs_order.append(t)
    low[s], low[t] = 0, 1
    stack = [(t, iter(adj[t]))]
    while stack:
        v, it = stack[-1]
        advanced = False
        for w in it:
            if pre[w] == -1:
                pre[w] = len(dfs_order)
                parent[w] = v
                low[w] = pre[w]
                dfs_order.append(w)
                stack.append((w, iter(adj[w])))
                advanced = True
                break
            if w != parent[v] and pre[w] < low[v]:
                low[v] = pre[w]
        if advanced:
            continue
        stack.pop()
        if parent[v] != -1 and low[v] < low[parent[v]]:
            low[parent[v]] = low[v]
    assert len(dfs_order) == n, "core graph disconnected"
    for v in dfs_order[2:]:
        assert low[v] < pre[parent[v]], ("core graph not 2-connected", v)
    sign = [True] * n
    nxt = [-1] * n
    prv = [-1] * n
    nxt[s], prv[t] = t, s
    sign[s] = False
    for v in dfs_order[2:]:
        p = parent[v]
        if sign[dfs_order[low[v]]] is False:
            a = prv[p]
            nxt[a], prv[v], nxt[v], prv[p] = v, a, p, v
            sign[p] = True
        else:
            b = nxt[p]
            nxt[p], prv[v], nxt[v] = v, p, b
            if b != -1:
                prv[b] = v
            sign[p] = False
    result = []
    v = s
    while v != -1:
        result.append(v)
        v = nxt[v]
    assert len(result) == n and len(set(result)) == n
    return result


def star_union(link_triangles, selected):
    if not selected:
        return []
    return [t for t in link_triangles if any(v in selected for v in t)]



def relative_star_regularization(double_tets, core, core_edges, core_order, core_rank):
    """Relative subdivision preserving local star bands while opening H0 corridors.

    Protect the common link edges of consecutive core-neighbour stars, together
    with their incident tetrahedra. Subdivide every other edge/face/tetrahedron
    relatively: protected simplices stay fixed; each unprotected face is fanned
    from a new face centre and each unprotected tetrahedron is coned from a new
    interior centre to its triangulated boundary.
    """
    orig_tets = sorted(set(tuple(sorted(t)) for t in double_tets))
    orig_faces = sorted({
        tuple(sorted(t[:i] + t[i+1:]))
        for t in orig_tets for i in range(4)
    })
    orig_edges = sorted({
        tuple(sorted(e))
        for t in orig_tets for e in combinations(t, 2)
    })

    # Determine the shared link edge for every consecutive pair of core
    # neighbours. Its corresponding 2-face is protected from subdivision.
    vertex_tets_orig = defaultdict(list)
    adj_orig = defaultdict(set)
    for tet in orig_tets:
        for v in tet:
            vertex_tets_orig[v].append(tet)
        for a, b in combinations(tet, 2):
            adj_orig[a].add(b)
            adj_orig[b].add(a)

    protected_triangles = set()
    for vertex in core:
        neighbours = sorted(
            (z for z in adj_orig[vertex] if z in core),
            key=lambda z: core_rank[z]
        )
        link_triangles = [
            tuple(z for z in tet if z != vertex)
            for tet in vertex_tets_orig[vertex]
        ]
        for left, right in zip(neighbours, neighbours[1:]):
            left_star = [tri for tri in link_triangles if left in tri]
            right_star = [tri for tri in link_triangles if right in tri]
            left_edges = {
                tuple(sorted(e))
                for tri in left_star for e in combinations(tri, 2)
            }
            right_edges = {
                tuple(sorted(e))
                for tri in right_star for e in combinations(tri, 2)
            }
            shared = sorted(left_edges & right_edges)
            assert shared, (
                "consecutive core-neighbour stars have no common link edge",
                vertex, left, right
            )
            protected_triangles.add(
                tuple(sorted((vertex,) + shared[0]))
            )

    original_face_to_tets = face_incidence(orig_tets)
    protected_tet_indices = set()
    for face in protected_triangles:
        ids = original_face_to_tets[face]
        assert len(ids) == 2, ("protected band face not interior", face)
        protected_tet_indices.update(ids)
    protected_tets = {orig_tets[i] for i in protected_tet_indices}

    # Keep every face/edge of a protected tetrahedron fixed so adjacent
    # subdivided tetrahedra induce exactly the same boundary triangulation.
    protected_faces = set(protected_triangles)
    protected_edges = set(tuple(sorted(e)) for e in core_edges)
    for tet in protected_tets:
        for i in range(4):
            face = tuple(sorted(tet[:i] + tet[i+1:]))
            protected_faces.add(face)
        protected_edges.update(
            tuple(sorted(e)) for e in combinations(tet, 2)
        )

    next_vertex = max(max(t) for t in orig_tets) + 1
    edge_midpoint = {}
    for edge in orig_edges:
        if edge not in protected_edges:
            edge_midpoint[edge] = next_vertex
            next_vertex += 1
    face_centre = {}
    for face in orig_faces:
        if face not in protected_faces:
            face_centre[face] = next_vertex
            next_vertex += 1
    tet_centre = {}
    for tet in orig_tets:
        if tet not in protected_tets:
            tet_centre[tet] = next_vertex
            next_vertex += 1

    face_triangles = {}
    for face in orig_faces:
        if face in protected_faces:
            face_triangles[face] = [face]
            continue
        a, b, c = face
        cycle = [a]
        for edge, following in (
            ((a, b), b), ((b, c), c), ((a, c), a)
        ):
            edge = tuple(sorted(edge))
            if edge not in protected_edges:
                cycle.append(edge_midpoint[edge])
            cycle.append(following)
        cycle = cycle[:-1]
        centre = face_centre[face]
        face_triangles[face] = [
            tuple(sorted((centre, cycle[i], cycle[(i+1) % len(cycle)])))
            for i in range(len(cycle))
        ]

    relative_tets = []
    for tet in orig_tets:
        if tet in protected_tets:
            relative_tets.append(tet)
            continue
        centre = tet_centre[tet]
        for i in range(4):
            face = tuple(sorted(tet[:i] + tet[i+1:]))
            for tri in face_triangles[face]:
                relative_tets.append(tuple(sorted((centre,) + tri)))
    assert len(set(relative_tets)) == len(relative_tets), "relative subdivision has duplicate tetrahedra"

    # Vectorized exact face-incidence and dual graph construction.
    tet_array = np.asarray(relative_tets, dtype=np.int32)
    n_tets = len(tet_array)
    faces_array = np.concatenate((
        tet_array[:, [1, 2, 3]],
        tet_array[:, [0, 2, 3]],
        tet_array[:, [0, 1, 3]],
        tet_array[:, [0, 1, 2]],
    ), axis=0)
    owners = np.tile(np.arange(n_tets, dtype=np.int32), 4)
    faces_array.sort(axis=1)
    face_order = np.lexsort((
        faces_array[:, 2], faces_array[:, 1], faces_array[:, 0]
    ))
    sorted_faces = faces_array[face_order]
    sorted_owners = owners[face_order]
    changes = np.any(sorted_faces[1:] != sorted_faces[:-1], axis=1)
    starts = np.r_[0, np.flatnonzero(changes) + 1]
    ends = np.r_[starts[1:], len(sorted_faces)]
    incidence = ends - starts
    assert np.all(incidence == 2), "relative subdivision is not a closed 3-pseudomanifold"

    first_owner = sorted_owners[starts]
    second_owner = sorted_owners[ends - 1]
    dual = sp.coo_matrix(
        (
            np.ones(2 * len(first_owner), dtype=np.int8),
            (
                np.r_[first_owner, second_owner],
                np.r_[second_owner, first_owner],
            ),
        ),
        shape=(n_tets, n_tets),
    ).tocsr()

    # Each small tetrahedron is in N_W iff it contains a core vertex whose
    # st-number is below the prefix cut.
    rank_array = np.full(int(tet_array.max()) + 1, 10**9, dtype=np.int32)
    for vertex in core:
        rank_array[vertex] = core_rank[vertex]
    min_rank = rank_array[tet_array].min(axis=1)

    # Exact Euler-characteristic comparison with the graph neighbourhood
    # N_W Delta for every proper prefix. This is a necessary consistency
    # check for the requested strong deformation retraction.
    face_min_rank = np.minimum.reduceat(
        min_rank[sorted_owners], starts
    )
    edge_array = np.concatenate((
        tet_array[:, [0, 1]], tet_array[:, [0, 2]],
        tet_array[:, [0, 3]], tet_array[:, [1, 2]],
        tet_array[:, [1, 3]], tet_array[:, [2, 3]],
    ), axis=0)
    edge_owners = np.tile(np.arange(n_tets, dtype=np.int32), 6)
    edge_array.sort(axis=1)
    edge_order = np.lexsort((edge_array[:, 1], edge_array[:, 0]))
    sorted_edges = edge_array[edge_order]
    sorted_edge_owners = edge_owners[edge_order]
    edge_changes = np.any(sorted_edges[1:] != sorted_edges[:-1], axis=1)
    edge_starts = np.r_[0, np.flatnonzero(edge_changes) + 1]
    edge_min_rank = np.minimum.reduceat(
        min_rank[sorted_edge_owners], edge_starts
    )
    vertex_min_rank = np.full(
        int(tet_array.max()) + 1, 10**9, dtype=np.int32
    )
    np.minimum.at(
        vertex_min_rank, tet_array.reshape(-1),
        np.repeat(min_rank, 4)
    )

    def cumulative_rank_counts(values):
        values = np.asarray(values, dtype=np.int32)
        values = values[values < len(core_order)]
        return np.cumsum(np.bincount(values, minlength=len(core_order)))

    n_vertex_cum = cumulative_rank_counts(vertex_min_rank)
    n_edge_cum = cumulative_rank_counts(edge_min_rank)
    n_face_cum = cumulative_rank_counts(face_min_rank)
    n_tet_cum = cumulative_rank_counts(min_rank)

    core_adjacency = defaultdict(set)
    for a, b in core_edges:
        core_adjacency[a].add(b)
        core_adjacency[b].add(a)
    graph_vertex_thresholds = [
        min([core_rank[v]] + [core_rank[z] for z in core_adjacency[v]])
        for v in core
    ]
    graph_edge_thresholds = [
        min(core_rank[a], core_rank[b]) for a, b in core_edges
    ]
    graph_vertex_cum = cumulative_rank_counts(graph_vertex_thresholds)
    graph_edge_cum = cumulative_rank_counts(graph_edge_thresholds)
    euler_mismatches = []
    for cut in range(1, len(core_order)):
        chi_neighbourhood = int(
            n_vertex_cum[cut-1] - n_edge_cum[cut-1]
            + n_face_cum[cut-1] - n_tet_cum[cut-1]
        )
        chi_graph = int(graph_vertex_cum[cut-1] - graph_edge_cum[cut-1])
        if chi_neighbourhood != chi_graph:
            euler_mismatches.append((cut, chi_neighbourhood, chi_graph))
    assert not euler_mismatches, euler_mismatches[:5]

    h0_failures = []
    for cut in range(1, len(core_order)):
        complement_mask = min_rank >= cut
        neighbourhood_mask = ~complement_mask
        complement_components = connected_components(
            dual[complement_mask][:, complement_mask],
            directed=False, return_labels=False
        )
        neighbourhood_components = connected_components(
            dual[neighbourhood_mask][:, neighbourhood_mask],
            directed=False, return_labels=False
        )
        if complement_components != 1 or neighbourhood_components != 1:
            h0_failures.append({
                "prefix_size": cut,
                "neighbourhood_components": int(neighbourhood_components),
                "complement_components": int(complement_components),
            })
    assert not h0_failures, h0_failures[:5]

    # Exhaustive local link tests. Vertices with no core neighbours still get
    # a full S2-link check; all other vertices are tested at every prefix cut.
    vertex_tets = defaultdict(list)
    core_neighbours = defaultdict(set)
    for tet in relative_tets:
        core_vertices = [z for z in tet if z in core]
        for vertex in tet:
            vertex_tets[vertex].append(tet)
            core_neighbours[vertex].update(
                z for z in core_vertices if z != vertex
            )

    local_checks = 0
    neighbourhood_failures = []
    complement_failures = []
    full_vertex_links = 0
    all_vertices = sorted(vertex_tets)
    for vertex in all_vertices:
        link_triangles = [
            tuple(z for z in tet if z != vertex)
            for tet in vertex_tets[vertex]
        ]
        neighbours = sorted(
            core_neighbours[vertex],
            key=lambda z: core_rank[z]
        )
        if not neighbours and vertex not in core:
            assert surface_kind(link_triangles) == "sphere", (
                "non-core vertex link is not S2", vertex
            )
            full_vertex_links += 1
            continue
        max_cut = (
            len(neighbours) if vertex not in core
            else sum(core_rank[z] < core_rank[vertex] for z in neighbours)
        )
        for cut in range(max_cut + 1):
            selected = set(neighbours[:cut])
            n_link = surface_kind(star_union(link_triangles, selected))
            c_link = surface_kind([
                tri for tri in link_triangles
                if not any(z in selected for z in tri)
            ])
            local_checks += 1
            if n_link not in ("empty", "disk", "sphere"):
                neighbourhood_failures.append((vertex, cut, n_link))
                break
            if c_link not in ("empty", "disk", "sphere"):
                complement_failures.append((vertex, cut, c_link))
                break
        assert not neighbourhood_failures, neighbourhood_failures[:5]
        assert not complement_failures, complement_failures[:5]

    # The core remains exactly the same induced graph: no new core vertices,
    # edges or triangles are introduced by this relative subdivision.
    actual_core_edges = set()
    actual_core_triangles = set()
    for tet in relative_tets:
        for edge in combinations(tet, 2):
            edge = tuple(sorted(edge))
            if edge[0] in core and edge[1] in core:
                actual_core_edges.add(edge)
        for tri in combinations(tet, 3):
            tri = tuple(sorted(tri))
            if all(z in core for z in tri):
                actual_core_triangles.add(tri)
    assert actual_core_edges == set(core_edges)
    assert not actual_core_triangles

    # Exact simplex counts.
    vertex_count = int(np.unique(tet_array).size)
    edge_count = int(len(edge_starts))
    face_count = int(len(starts))
    euler = vertex_count - edge_count + face_count - n_tets
    assert euler == 0, ("relative subdivision Euler characteristic", euler)

    return {
        "status": "PASS_RELATIVE_STAR_H0_AND_LOCAL_LINKS",
        "protected_band_triangles": len(protected_triangles),
        "protected_tetrahedra": len(protected_tets),
        "protected_faces": len(protected_faces),
        "protected_edges": len(protected_edges),
        "relative_subdivision": "protected band tets unchanged; all other tets coned from interior centres over relatively triangulated faces",
        "relative_triangulation_sha256": sha256_simplices(relative_tets),
        "relative_triangulation_hash_encoding": "canonical sorted unique tetrahedra; each record is length-prefixed little-endian uint32 vertex IDs",

        "vertices": vertex_count,
        "edges": edge_count,
        "triangles": face_count,
        "tetrahedra": n_tets,
        "euler_characteristic": euler,
        "core_vertices": len(core),
        "core_edges": len(core_edges),
        "core_triangles": 0,
        "core_cycle_rank": len(core_edges) - len(core) + 1,
        "proper_prefixes_checked": len(core_order) - 1,
        "h0_failures": len(h0_failures),
        "euler_characteristic_matches_core_neighbourhood_prefixes": len(core_order) - 1 - len(euler_mismatches),
        "euler_characteristic_mismatches": len(euler_mismatches),
        "local_link_cuts": local_checks,
        "full_links_checked_for_vertices_without_core_neighbours": full_vertex_links,
        "neighbourhood_link_failures": len(neighbourhood_failures),
        "complement_link_failures": len(complement_failures),
        "scope": "all proper-prefix H0 maps and local manifold-link cuts pass; strong deformation retractions, full Condition (3) homotopy equivalences, degree-two envelope and Lefschetz gates remain OPEN",
    }

def main():
    local_vertices, local_faces, p, x, ports, centers = local_link()
    assert len(local_vertices) == 32 and len(local_faces) == 60
    local_edges = {
        tuple(sorted(e)) for tri in local_faces for e in combinations(tri, 2)
    }
    assert len(local_edges) == 90
    assert surface_kind(list(local_faces)) == "sphere"

    gray = [i ^ (i >> 1) for i in range(64)]
    q6_neighbors = lambda v: [v ^ (1 << k) for k in range(6)]
    # Abstract 3-subdivision of Q6: 64 apices and 384 oriented edge ports.
    apex = {w: w for w in range(64)}
    port_id = {}
    next_core = 64
    for w in range(64):
        for q in q6_neighbors(w):
            port_id[(w, q)] = next_core
            next_core += 1
    core = set(apex.values()) | set(port_id.values())
    core_edges = set()
    for w in range(64):
        for q in q6_neighbors(w):
            core_edges.add(tuple(sorted((apex[w], port_id[(w, q)]))))
            if w < q:
                core_edges.add(tuple(sorted((port_id[(w, q)], port_id[(q, w)]))))
    assert len(core) == 448 and len(core_edges) == 576

    core_list = sorted(core)
    index = {v: i for i, v in enumerate(core_list)}
    adj = [[] for _ in core_list]
    for a, b in core_edges:
        adj[index[a]].append(index[b])
        adj[index[b]].append(index[a])
    for row in adj:
        row.sort()
    s_vertex = apex[gray[0]]
    t_vertex = port_id[(gray[0], gray[1])]
    st_idx = st_numbering(adj, index[s_vertex], index[t_vertex])
    core_order = [core_list[i] for i in st_idx]
    core_rank = {v: i for i, v in enumerate(core_order)}
    for v in core:
        if v in (s_vertex, t_vertex):
            continue
        neighbours = [core_list[z] for z in adj[index[v]]]
        assert any(core_rank[n] < core_rank[v] for n in neighbours)
        assert any(core_rank[n] > core_rank[v] for n in neighbours)

    port_order = {
        w: sorted(q6_neighbors(w), key=lambda q: core_rank[port_id[(w, q)]])
        for w in range(64)
    }
    port_index = {(w, q): i for w in range(64) for i, q in enumerate(port_order[w])}

    # Map each local split-port S2 into its block, assigning p_i in st-order.
    next_id = next_core
    block_map = {}
    block_tets = []
    for w in range(64):
        mp = {}
        for z in sorted(local_vertices):
            if z in p:
                i = p.index(z)
                mp[z] = port_id[(w, port_order[w][i])]
            else:
                mp[z] = next_id
                next_id += 1
        block_map[w] = mp
        for tri in local_faces:
            block_tets.append(tuple(sorted((apex[w],) + tuple(mp[z] for z in tri))))

    # Symmetric 9-tetrahedron handle block: join core edge p-q with a path,
    # and cap the two port-center triangles. Three middle tets are stellarly
    # subdivided so every non-boundary simplex is representable in the double.
    handle_tets = []
    for u in range(64):
        for v in q6_neighbors(u):
            if u >= v:
                continue
            iu, iv = port_index[(u, v)], port_index[(v, u)]
            pu, au, cu = ports[iu]
            pv, av, cv = ports[iv]
            bu, bv = centers[iu], centers[iv]
            mu, mv = block_map[u], block_map[v]
            Pid, Qid = mu[pu], mv[pv]
            r, s = next_id, next_id+1
            next_id += 2
            path = [mu[au], mu[bu], mu[cu], r, s, mv[av], mv[bv], mv[cv]]
            edge_tets = [
                tuple(sorted((Pid, Qid, a, b)))
                for a, b in zip(path, path[1:])
            ]
            for j, tet in enumerate(edge_tets):
                if j in (2, 3, 4):
                    z = next_id
                    next_id += 1
                    for face in combinations(tet, 3):
                        handle_tets.append(tuple(sorted((z,) + face)))
                else:
                    handle_tets.append(tet)
            handle_tets.append(tuple(sorted((Qid, mu[au], mu[bu], mu[cu]))))
            handle_tets.append(tuple(sorted((Pid, mv[av], mv[bv], mv[cv]))))

    H = set(block_tets + handle_tets)
    assert len(H) == len(block_tets) + len(handle_tets), "duplicate H tetrahedra"
    # Subdivide every interior 2-face whose vertices all lie on the boundary.
    inc, bfaces, bverts, bedges = boundary_data(list(H))
    all_vertices, all_edges = simplex_sets(H)
    bad_edges = [e for e in all_edges if set(e) <= bverts and e not in bedges]
    assert not bad_edges, ("interior edge with only boundary vertices", bad_edges[:5])
    bad_faces = sorted(
        f for f, ids in inc.items()
        if len(ids) == 2 and set(f) <= bverts
    )
    for face in bad_faces:
        containing = [t for t in H if set(face) <= set(t)]
        assert len(containing) == 2, (face, len(containing))
        z = next_id
        next_id += 1
        a, b, c = face
        for tet in containing:
            d = next(v for v in tet if v not in face)
            H.remove(tet)
            H.update({
                tuple(sorted((z, a, b, d))),
                tuple(sorted((z, b, c, d))),
                tuple(sorted((z, c, a, d))),
            })
    inc, bfaces2, bverts2, bedges2 = boundary_data(list(H))
    assert bfaces2 == bfaces and bverts2 == bverts and bedges2 == bedges
    all_vertices, all_edges = simplex_sets(H)
    residual_bad_edges = [e for e in all_edges if set(e) <= bverts2 and e not in bedges2]
    residual_bad_faces = [
        f for f, ids in inc.items()
        if len(ids) == 2 and set(f) <= bverts2
    ]
    residual_bad_tets = [t for t in H if set(t) <= bverts2]
    assert not residual_bad_edges and not residual_bad_faces and not residual_bad_tets

    handlebody = audit_3manifold_with_boundary(list(H))
    boundary = audit_surface(list(bfaces2), -256)
    chi_H = handlebody["euler_characteristic"]
    assert chi_H == -128, chi_H

    # Double along the full boundary; all non-boundary simplices now contain
    # an interior vertex, so the two copies do not create duplicate simplices.
    interior_vertices = all_vertices - bverts2
    mirror = {z: z for z in bverts2}
    for z in sorted(interior_vertices):
        mirror[z] = next_id
        next_id += 1
    double_tets = list(H) + [
        tuple(sorted(mirror[z] for z in t)) for t in H
    ]
    assert len(set(double_tets)) == 2 * len(H), "double is not simplicial"
    double_tets = list(set(double_tets))
    closed = audit_closed_3manifold(double_tets)

    # Exact induced core check.
    actual_edges = set()
    actual_triangles = set()
    for tet in double_tets:
        for e in combinations(tet, 2):
            e = tuple(sorted(e))
            if set(e) <= core:
                actual_edges.add(e)
        for tri in combinations(tet, 3):
            tri = tuple(sorted(tri))
            if set(tri) <= core:
                actual_triangles.add(tri)
    assert actual_edges == core_edges, (
        "induced core edge mismatch", len(actual_edges), len(core_edges)
    )
    assert not actual_triangles, ("core contains triangles", len(actual_triangles))
    cycle_rank = len(actual_edges) - len(core) + 1
    assert cycle_rank == 129

    # Every prefix and suffix of the st-numbering is connected in the core.
    core_adj = defaultdict(set)
    for a, b in core_edges:
        core_adj[a].add(b)
        core_adj[b].add(a)
    prefix_suffix_connected = True
    for r in range(1, len(core_order)+1):
        assert connected(core_adj, set(core_order[:r])), ("prefix disconnected", r)
    for r in range(len(core_order)):
        assert connected(core_adj, set(core_order[r:])), ("suffix disconnected", r)

    # Local PL-link test for N_W and its complement at every ambient vertex
    # and every possible prefix cut through that vertex's core neighbours.
    vertex_tets = defaultdict(list)
    all_adj = defaultdict(set)
    for tet in double_tets:
        for z in tet:
            vertex_tets[z].append(tet)
        for a, b in combinations(tet, 2):
            all_adj[a].add(b)
            all_adj[b].add(a)
    local_checks = 0
    bad_neighbourhood_links = []
    bad_complement_links = []
    for vertex in sorted(all_adj):
        link_triangles = [
            tuple(z for z in tet if z != vertex)
            for tet in vertex_tets[vertex]
        ]
        neighbours = sorted(
            (z for z in all_adj[vertex] if z in core),
            key=lambda z: core_rank[z]
        )
        max_cut = (
            len(neighbours) if vertex not in core
            else sum(core_rank[z] < core_rank[vertex] for z in neighbours)
        )
        for cut in range(max_cut + 1):
            selected = set(neighbours[:cut])
            n_link = surface_kind(star_union(link_triangles, selected))
            c_link = surface_kind([
                tri for tri in link_triangles
                if not any(z in selected for z in tri)
            ])
            local_checks += 1
            if n_link not in ("empty", "disk", "sphere"):
                bad_neighbourhood_links.append((vertex, cut, n_link))
                break
            if c_link not in ("empty", "disk", "sphere"):
                bad_complement_links.append((vertex, cut, c_link))
                break
    assert not bad_neighbourhood_links, bad_neighbourhood_links[:5]
    assert not bad_complement_links, bad_complement_links[:5]

    # H0 screen for the actual closed-star unions. This is deliberately
    # separate from local link checks: a locally manifold complement can
    # still have multiple global components.
    tet_list = double_tets
    f2t = face_incidence(tet_list)
    dual = [set() for _ in tet_list]
    for ids in f2t.values():
        a, b = ids
        dual[a].add(b)
        dual[b].add(a)
    min_core_rank = []
    for tet in tet_list:
        ranks = [core_rank[z] for z in tet if z in core]
        min_core_rank.append(min(ranks) if ranks else 10**9)
    h0_failures = []
    first_h0_failure = None
    for r in range(1, len(core_order)):
        selected_tets = [i for i, mr in enumerate(min_core_rank) if mr < r]
        complement_tets = [i for i, mr in enumerate(min_core_rank) if mr >= r]
        ncomp = len(components(dual, selected_tets))
        ccomp = len(components(dual, complement_tets))
        if ncomp != 1 or ccomp != 1:
            item = {"prefix_size": r, "neighbourhood_components": ncomp,
                    "complement_components": ccomp}
            h0_failures.append(item)
            if first_h0_failure is None:
                first_h0_failure = item

    relative_star_certificate = relative_star_regularization(
        double_tets, core, core_edges, core_order, core_rank
    )

    # Freeze all inputs needed to reconstruct the same ambient face ring and
    # every prefix piece. The triangulation is represented canonically by its
    # sorted tetrahedron set; all lower-dimensional faces are its closure.
    double_tetrahedra_sha256 = sha256_simplices(double_tets)
    core_edges_sha256 = sha256_simplices(core_edges)
    core_order_sha256 = sha256_integer_sequence(core_order)

    cert = {
        "status": "PASS_GLOBAL_PL_DOUBLE_AND_RELATIVE_STAR_H0_LOCAL_LINKS",
        "q6_core": {
            "vertices": 64, "edges": 192, "squares": 240,
            "subdivision_vertices": len(core), "subdivision_edges": len(core_edges),
            "triangles": 0, "cycle_rank": cycle_rank,
            "subdivision": "each Q6 edge is a 3-edge path",
            "st_numbering": True,
            "prefixes_and_suffixes_connected": prefix_suffix_connected,
        },
        "local_link": {
            "vertices": len(local_vertices), "edges": len(local_edges),
            "triangles": len(local_faces), "euler_characteristic": 2,
            "six_pairwise_disjoint_corner_ports": True,
            "port_centers_interior_after_gluing": True,
        },
        "handlebody": {
            **handlebody,
            "handles": 192,
            "handle_tetrahedra_before_face_repair": len(handle_tets),
            "interior_faces_subdivided_for_simplicial_double": len(bad_faces),
            "boundary_surface": boundary,
            "euler_characteristic": chi_H,
        },
        "closed_double": closed,
        "induced_core_exact": True,
        "frozen_input_manifest": {
            "schema": "q6-pl-m3-input-v1",
            "ambient": "M3 = double of the explicit genus-129 PL handlebody",
            "ambient_homeomorphism_type": "#^129(S1 x S2)",
            "generator": "scripts/audits/q6_global_split_port_handlebody_double.py",
            "coefficient_field_for_theorem_application": "Q",
            "simplicial_dimension": 3,
            "core_encoding": "apex IDs 0..63; oriented port IDs 64..447 assigned by base vertex ascending, then coordinate-bit index 0..5",
            "core_vertex_count": len(core),
            "core_edge_count": len(core_edges),
            "core_edges_sha256": core_edges_sha256,
            "gray_vertex_order": gray,
            "core_st_numbering": core_order,
            "core_st_numbering_sha256": core_order_sha256,
            "prefix_convention": "W_r is the first r vertices of core_st_numbering; 1 <= r <= 447",
            "star_union_convention": "a tetrahedron belongs to the prefix star union iff it contains a core vertex of rank < r",
            "unrefined_double": {
                "tetrahedra": len(double_tets),
                "tetrahedra_sha256": double_tetrahedra_sha256
            },
            "relative_ambient_triangulation": {
                "vertices": relative_star_certificate["vertices"],
                "edges": relative_star_certificate["edges"],
                "triangles": relative_star_certificate["triangles"],
                "tetrahedra": relative_star_certificate["tetrahedra"],
                "tetrahedra_sha256": relative_star_certificate["relative_triangulation_sha256"],
                "hash_encoding": relative_star_certificate["relative_triangulation_hash_encoding"]
            },
            "face_ring_reconstruction": "the Stanley-Reisner complex is the downward closure of the frozen relative ambient tetrahedron set; do not use the unrefined double or the cubical CW complex",
            "chain_conventions": "unoriented simplex labels sorted increasingly for hashes; orient simplicial boundary columns by increasing vertex order and alternating deletion signs",
            "mathematical_scope": "freezes the Track A ambient simplicial complex, embedded core, order and conventions; does not certify Conditions (1)-(3) or Theorem 9.2"
        },
        "ambient_initial_star_link_checks": local_checks,
        "neighbourhood_link_failures": len(bad_neighbourhood_links),
        "complement_link_failures": len(bad_complement_links),
        "unrefined_h0_prefix_gate": {
            "status": "OPEN_ORDER_FAIL" if h0_failures else "PASS",
            "proper_prefixes_checked": len(core_order)-1,
            "failing_prefixes": len(h0_failures),
            "first_failure": first_h0_failure,
            "note": "H0 injectivity requires connected neighbourhood and complement; local link tests alone do not prove it.",
        },
        "relative_star_regularization": relative_star_certificate,
        "scope": "global PL 3-manifold and induced subdivided Q6 core certified; relative subdivision passes all proper-prefix H0 maps and local link cuts; strong deformation retractions, full Condition (3), envelope and Lefschetz gates remain OPEN"
    }
    with open("q6_global_split_port_double_certificate.json", "w") as f:
        json.dump(cert, f, indent=2)
    print("Q6 GLOBAL SPLIT-PORT HANDLEBODY DOUBLE: PASS")
    print(f"handlebody: {len(H)} tetrahedra, chi={chi_H}, boundary chi=-256")
    print(f"double: {closed['vertices']} vertices, {closed['tetrahedra']} tetrahedra, chi=0")
    print(f"induced core: {len(core)} vertices, {len(core_edges)} edges, 0 triangles, cycle rank={cycle_rank}")
    print(f"ambient initial-star local link checks: {local_checks}; failures=0")
    print(f"H0 gate: {len(h0_failures)} failing proper prefixes; first={first_h0_failure}")
    print("relative star regularization: PASS")
    print(f"protected bands: {relative_star_certificate['protected_band_triangles']} triangles, {relative_star_certificate['protected_tetrahedra']} tetrahedra")
    print(f"relative complex: {relative_star_certificate['vertices']} vertices, {relative_star_certificate['edges']} edges, {relative_star_certificate['triangles']} triangles, {relative_star_certificate['tetrahedra']} tetrahedra")
    print(f"relative H0 prefixes: {relative_star_certificate['proper_prefixes_checked']}; failures={relative_star_certificate['h0_failures']}")
    print(f"Euler characteristic matches: {relative_star_certificate['euler_characteristic_matches_core_neighbourhood_prefixes']}; mismatches={relative_star_certificate['euler_characteristic_mismatches']}")
    print(f"relative local link cuts: {relative_star_certificate['local_link_cuts']}; failures=0")
    print("OPEN: exact strong deformation retractions, full Condition (3) homotopy equivalences, degree-two envelope and Lefschetz gates")


if __name__ == "__main__":
    main()

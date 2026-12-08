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
import json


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

    cert = {
        "status": "PASS_GLOBAL_PL_DOUBLE_AND_LOCAL_STAR_LINKS",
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
        "ambient_initial_star_link_checks": local_checks,
        "neighbourhood_link_failures": len(bad_neighbourhood_links),
        "complement_link_failures": len(bad_complement_links),
        "h0_prefix_gate": {
            "status": "OPEN_ORDER_FAIL" if h0_failures else "PASS",
            "proper_prefixes_checked": len(core_order)-1,
            "failing_prefixes": len(h0_failures),
            "first_failure": first_h0_failure,
            "note": "H0 injectivity requires connected neighbourhood and complement; local link tests alone do not prove it.",
        },
        "scope": "global PL 3-manifold and induced subdivided Q6 core certified; this st-order passes all local link tests but does not yet satisfy the global H0 complement gate, so no Adiprasito metro or Theorem 9.2 application is claimed"
    }
    with open("q6_global_split_port_double_certificate.json", "w") as f:
        json.dump(cert, f, indent=2)
    print("Q6 GLOBAL SPLIT-PORT HANDLEBODY DOUBLE: PASS")
    print(f"handlebody: {len(H)} tetrahedra, chi={chi_H}, boundary chi=-256")
    print(f"double: {closed['vertices']} vertices, {closed['tetrahedra']} tetrahedra, chi=0")
    print(f"induced core: {len(core)} vertices, {len(core_edges)} edges, 0 triangles, cycle rank={cycle_rank}")
    print(f"ambient initial-star local link checks: {local_checks}; failures=0")
    print(f"H0 gate: {len(h0_failures)} failing proper prefixes; first={first_h0_failure}")
    print("OPEN: find a star order/relative subdivision with connected complements, then verify railway conditions and envelope")


if __name__ == "__main__":
    main()

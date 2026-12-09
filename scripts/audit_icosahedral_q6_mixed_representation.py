"""Exact C3 x C3 comparison: truncated icosahedron (soccer ball) and Q6.

The spatial C3 is a 120-degree rotation of the icosahedron about a
face-centre axis, induced on the 60 directed edges of the icosahedron.
Those directed edges are the vertices of the truncated icosahedron.

The second C3 is an independent internal three-state cycle.  The script
constructs the nine character projectors and an explicit isometric
intertwiner from the 64-dimensional Q6 vertex representation into the
180-dimensional mixed representation.  It does NOT assert that the
icosahedral and Q6 graph Laplacians are intertwined.
"""
from __future__ import annotations

from itertools import combinations
import numpy as np

OMEGA = np.exp(2j * np.pi / 3)
TOL = 1e-10

# NetworkX's standard icosahedral graph, fixed labelled realization.
ICOSAHEDRON_EDGES = (
    (0, 1), (0, 5), (0, 7), (0, 8), (0, 11),
    (1, 2), (1, 5), (1, 6), (1, 8),
    (2, 3), (2, 6), (2, 8), (2, 9),
    (3, 4), (3, 6), (3, 9), (3, 10),
    (4, 5), (4, 6), (4, 10), (4, 11),
    (5, 6), (5, 11),
    (7, 8), (7, 9), (7, 10), (7, 11),
    (8, 9), (9, 10), (10, 11),
)

# An order-three, fixed-point-free automorphism of the icosahedral graph.
# It is a proper icosahedral rotation (an odd-order orthogonal symmetry
# cannot be orientation reversing).
ICOSAHEDRON_C3 = {
    0: 5, 1: 0, 2: 7, 3: 9, 4: 2, 5: 1,
    6: 8, 7: 4, 8: 11, 9: 10, 10: 3, 11: 6,
}


def _icosahedron():
    adj = {v: set() for v in range(12)}
    for a, b in ICOSAHEDRON_EDGES:
        adj[a].add(b)
        adj[b].add(a)
    return adj


def _truncated_icosahedron_graph():
    """Return directed-edge vertices and the 60-vertex soccer-ball graph."""
    adj = _icosahedron()
    directed_edges = tuple(
        e for a, b in ICOSAHEDRON_EDGES for e in ((a, b), (b, a))
    )
    index = {e: i for i, e in enumerate(directed_edges)}
    graph = [set() for _ in directed_edges]

    def add_edge(e1, e2):
        i, j = index[e1], index[e2]
        graph[i].add(j)
        graph[j].add(i)

    # The 30 shortened original edges.
    for a, b in ICOSAHEDRON_EDGES:
        add_edge((a, b), (b, a))

    # Each triangular icosahedron face becomes a hexagonal soccer-ball face.
    triangles = [
        tri for tri in combinations(range(12), 3)
        if all(b in adj[a] for a, b in combinations(tri, 2))
    ]
    assert len(triangles) == 20
    for a, b, c in triangles:
        add_edge((a, b), (a, c))
        add_edge((b, a), (b, c))
        add_edge((c, a), (c, b))

    return directed_edges, graph


def _permutation_matrix(permutation):
    """Matrix P with P e_j = e_{permutation[j]}."""
    n = len(permutation)
    P = np.zeros((n, n), dtype=complex)
    for j, k in enumerate(permutation):
        P[k, j] = 1
    return P


def _cycles_of_permutation(permutation):
    seen = set()
    cycles = []
    for start in range(len(permutation)):
        if start in seen:
            continue
        cycle = []
        x = start
        while x not in seen:
            seen.add(x)
            cycle.append(x)
            x = permutation[x]
        assert x == start
        cycles.append(tuple(cycle))
    return cycles


def _fourier_orbit_basis(permutation, character, preferred_first=None):
    """Orthonormal eigenbasis for eigenvalue omega**character."""
    cycles = _cycles_of_permutation(permutation)
    assert all(len(cycle) == 3 for cycle in cycles)
    columns = []
    for cycle in cycles:
        v = np.zeros(len(permutation), dtype=complex)
        for k, vertex in enumerate(cycle):
            v[vertex] = OMEGA ** (-character * k) / np.sqrt(3)
        columns.append(v)

    # For the invariant spatial sector, put the uniform vector first.
    if preferred_first is not None:
        q = np.asarray(preferred_first, dtype=complex)
        q = q / np.linalg.norm(q)
        ordered = [q]
        for v in columns:
            w = v.copy()
            for u in ordered:
                w -= u * np.vdot(u, w)
            norm = np.linalg.norm(w)
            if norm > TOL:
                ordered.append(w / norm)
        columns = ordered

    B = np.column_stack(columns)
    assert B.shape[1] == len(cycles)
    assert np.linalg.norm(B.conj().T @ B - np.eye(B.shape[1])) < TOL
    return B


def _trigram_eigenbases():
    """Eigenbases of U|b1 b2 b3> = |b3 b1 b2>."""
    permutation = []
    for n in range(8):
        b = ((n >> 2) & 1, (n >> 1) & 1, n & 1)
        target = (b[2], b[0], b[1])
        permutation.append(4 * target[0] + 2 * target[1] + target[2])

    cycles = _cycles_of_permutation(permutation)
    fixed = [c[0] for c in cycles if len(c) == 1]
    moving = [c for c in cycles if len(c) == 3]
    assert set(fixed) == {0, 7}
    assert len(moving) == 2

    bases = {}
    for r in range(3):
        cols = []
        if r == 0:
            for n in (0, 7):
                e = np.zeros(8, dtype=complex)
                e[n] = 1
                cols.append(e)
        for cycle in moving:
            v = np.zeros(8, dtype=complex)
            for k, n in enumerate(cycle):
                v[n] = OMEGA ** (-r * k) / np.sqrt(3)
            cols.append(v)
        bases[r] = np.column_stack(cols)
    return permutation, bases


def build_model():
    directed_edges, soccer_adj = _truncated_icosahedron_graph()
    edge_index = {e: i for i, e in enumerate(directed_edges)}

    # Validate the original icosahedral C3 automorphism.
    p = ICOSAHEDRON_C3
    adj = _icosahedron()
    assert all(p[p[p[v]]] == v for v in range(12))
    assert all(p[v] != v for v in range(12))
    assert all(
        ((p[a] in adj[p[b]]) == (a in adj[b]))
        for a in range(12) for b in range(12)
    )

    induced = []
    for a, b in directed_edges:
        induced.append(edge_index[(p[a], p[b])])
    assert all(induced[induced[induced[i]]] == i for i in range(60))
    assert all(induced[i] != i for i in range(60))
    soccer_cycles = _cycles_of_permutation(induced)
    assert len(soccer_cycles) == 20
    assert all(len(cycle) == 3 for cycle in soccer_cycles)
    assert all(
        induced[j] in soccer_adj[induced[i]]
        for i in range(60) for j in soccer_adj[i]
    )
    soccer_faces = 2 - 60 + 90
    assert soccer_faces == 32

    # The dual dodecahedron has one vertex for each icosahedral
    # triangular face.  The same 3-fold rotation fixes the two axial
    # faces and cycles the remaining 18 faces in six triples.
    triangles = tuple(
        tri for tri in combinations(range(12), 3)
        if all(y in adj[x] for x, y in combinations(tri, 2))
    )
    triangle_index = {tri: i for i, tri in enumerate(triangles)}
    dodeca_perm = [
        triangle_index[tuple(sorted(p[v] for v in tri))]
        for tri in triangles
    ]
    dodeca_cycles = _cycles_of_permutation(dodeca_perm)
    assert sum(len(cycle) == 1 for cycle in dodeca_cycles) == 2
    assert sum(len(cycle) == 3 for cycle in dodeca_cycles) == 6
    R_dod = _permutation_matrix(dodeca_perm)

    # Dual dodecahedral graph: triangular icosahedron faces are adjacent
    # exactly when they share an icosahedron edge.
    dodeca_adj = [set() for _ in triangles]
    for i, j in combinations(range(20), 2):
        if len(set(triangles[i]) & set(triangles[j])) == 2:
            dodeca_adj[i].add(j)
            dodeca_adj[j].add(i)
    assert all(len(neighbors) == 3 for neighbors in dodeca_adj)
    dodeca_faces = 2 - 20 + 30
    assert dodeca_faces == 12
    A_dod = np.zeros((20, 20), dtype=float)
    for i, neighbors in enumerate(dodeca_adj):
        for j in neighbors:
            A_dod[i, j] = 1
    L_dod = 3*np.eye(20) - A_dod
    assert np.linalg.norm(R_dod @ L_dod - L_dod @ R_dod) < TOL

    R = _permutation_matrix(induced)
    C = np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]], dtype=complex)
    I60, I3 = np.eye(60), np.eye(3)
    S_sp = np.kron(R, I3)
    S_int = np.kron(I60, C)

    # Spatial and internal character projectors.
    P_sp, P_int = {}, {}
    for r in range(3):
        P_sp[r] = (I60 + OMEGA**(-r) * R +
                   OMEGA**(-2*r) * (R @ R)) / 3
        P_int[r] = (I3 + OMEGA**(-r) * C +
                    OMEGA**(-2*r) * (C @ C)) / 3

    P = {
        (r, s): np.kron(P_sp[r], P_int[s])
        for r in range(3) for s in range(3)
    }
    P_dod = {
        r: (np.eye(20) + OMEGA**(-r)*R_dod +
            OMEGA**(-2*r)*(R_dod @ R_dod)) / 3
        for r in range(3)
    }

    # Soccer-ball graph Laplacian: every vertex has degree 3.
    A_soc = np.zeros((60, 60), dtype=float)
    for i, neighbors in enumerate(soccer_adj):
        for j in neighbors:
            A_soc[i, j] = 1
    assert np.all(A_soc.sum(axis=1) == 3)
    L_soc = 3*np.eye(60) - A_soc
    L_int = 2*np.eye(3) - C - C.conj().T
    L_tot = np.kron(L_soc, I3) + np.kron(I60, L_int)

    # Q6 vertex Laplacian and its two cyclic line-position rotations.
    trigram_perm, trigram_bases = _trigram_eigenbases()
    U8 = _permutation_matrix(trigram_perm)
    UL = np.kron(U8, np.eye(8))
    UU = np.kron(np.eye(8), U8)
    X = np.array([[0, 1], [1, 0]], dtype=float)
    flips = []
    for j in range(6):
        factors = [np.eye(2)] * 6
        factors[j] = X
        M = factors[0]
        for factor in factors[1:]:
            M = np.kron(M, factor)
        flips.append(M)
    L_q6 = 6*np.eye(64) - sum(flips)

    P_q6 = {}
    for r in range(3):
        Pr = (np.eye(8) + OMEGA**(-r)*U8 +
              OMEGA**(-2*r)*(U8 @ U8)) / 3
        P_q6[r] = Pr
    Pi_q6 = {
        (r, s): np.kron(P_q6[r], P_q6[s])
        for r in range(3) for s in range(3)
    }

    # Target eigenbases.  The uniform spatial vector is first in the
    # trivial character sector; it will be paired with the Q6 constant mode.
    cycles = _cycles_of_permutation(induced)
    uniform60 = np.ones(60, dtype=complex) / np.sqrt(60)
    target_sp_bases = {
        r: _fourier_orbit_basis(induced, r,
             preferred_first=uniform60 if r == 0 else None)
        for r in range(3)
    }
    target_int_bases = {
        s: _fourier_orbit_basis((1, 2, 0), s)
        for s in range(3)
    }

    # Source Q6 character-sector bases before choosing the constant mode.
    source_bases = {}
    for r in range(3):
        for s in range(3):
            source_bases[(r, s)] = np.column_stack([
                np.kron(trigram_bases[r][:, i], trigram_bases[s][:, j])
                for i in range(trigram_bases[r].shape[1])
                for j in range(trigram_bases[s].shape[1])
            ])

    # In the trivial character sector, put the normalized constant
    # vector first and K'un second.  They are distinct states:
    # <uniform|K'un> = 1/8, not 1.
    B00 = source_bases[(0, 0)]
    q_uniform = np.ones(64, dtype=complex) / 8
    k_un = np.zeros(64, dtype=complex)
    k_un[0] = 1
    k_perp = k_un - np.vdot(q_uniform, k_un) * q_uniform
    cols00 = [q_uniform, k_perp / np.linalg.norm(k_perp)]
    for v in B00.T:
        w = v.copy()
        for u in cols00:
            w -= u * np.vdot(u, w)
        norm = np.linalg.norm(w)
        if norm > TOL:
            cols00.append(w / norm)
    assert len(cols00) == B00.shape[1]
    source_bases[(0, 0)] = np.column_stack(cols00)

    # Explicit isometric intertwiner J: C^64 -> C^60 tensor C^3.
    # It sends the constant mode to the constant mode; K'un is kept as
    # a distinct invariant reference state in the same (0,0) sector.
    J = np.zeros((180, 64), dtype=complex)
    col = 0
    sector_dims = {}
    for r in range(3):
        for s in range(3):
            Bsrc = source_bases[(r, s)]
            Bsp = target_sp_bases[r]
            Bint = target_int_bases[s]
            Bdst = np.column_stack([
                np.kron(Bsp[:, i], Bint[:, 0])
                for i in range(Bsp.shape[1])
            ])
            d = Bsrc.shape[1]
            sector_dims[(r, s)] = d
            assert Bdst.shape[1] == 20
            # Map the actual source eigenbasis vectors, not their ordinal
            # column positions in the canonical Q6 basis.
            J += Bdst[:, :d] @ Bsrc.conj().T
            col += d
    assert col == 64

    return {
        "R": R, "R_dod": R_dod, "P_dod": P_dod,
        "C": C, "S_sp": S_sp, "S_int": S_int,
        "P": P, "L_dod": L_dod, "L_soc": L_soc, "L_int": L_int,
        "L_tot": L_tot, "U8": U8, "UL": UL, "UU": UU,
        "L_q6": L_q6, "Pi_q6": Pi_q6, "J": J,
        "sector_dims": sector_dims,
        "target_sp_bases": target_sp_bases,
        "dodeca_faces": dodeca_faces,
        "soccer_faces": soccer_faces,
        "spatial_C3_orbits": len(soccer_cycles),
    }


def run_audit():
    m = build_model()
    R, C = m["R"], m["C"]
    R_dod, P_dod = m["R_dod"], m["P_dod"]
    S_sp, S_int = m["S_sp"], m["S_int"]
    P, L_tot = m["P"], m["L_tot"]
    UL, UU, L_q6 = m["UL"], m["UU"], m["L_q6"]
    Pi_q6, J = m["Pi_q6"], m["J"]

    # Exact finite-group identities, checked numerically to roundoff.
    assert np.linalg.norm(R @ R @ R - np.eye(60)) < TOL
    assert np.linalg.norm(C @ C @ C - np.eye(3)) < TOL
    assert np.linalg.norm(S_sp @ S_int - S_int @ S_sp) < TOL

    # Dodecahedral C3 character multiplicities: 8, 6, 6.
    expected_dodeca = (8, 6, 6)
    for r in range(3):
        assert np.linalg.norm(P_dod[r] @ P_dod[r] - P_dod[r]) < TOL
        assert abs(np.trace(P_dod[r]).real - expected_dodeca[r]) < TOL
    assert np.linalg.norm(sum(P_dod.values()) - np.eye(20)) < TOL

    for (r, s), Q in P.items():
        assert np.linalg.norm(Q @ Q - Q) < TOL
        assert np.linalg.norm(Q.conj().T - Q) < TOL
        assert np.linalg.norm(Q @ L_tot - L_tot @ Q) < TOL
        for (t, u), Q2 in P.items():
            if (r, s) != (t, u):
                assert np.linalg.norm(Q @ Q2) < TOL
    assert np.linalg.norm(sum(P.values()) - np.eye(180)) < TOL

    # Q6 sectors and exact dimensions.
    expected = {
        (0, 0): 16, (0, 1): 8, (0, 2): 8,
        (1, 0): 8, (1, 1): 4, (1, 2): 4,
        (2, 0): 8, (2, 1): 4, (2, 2): 4,
    }
    for key, Q in Pi_q6.items():
        assert np.linalg.norm(Q @ Q - Q) < TOL
        assert np.linalg.norm(Q @ L_q6 - L_q6 @ Q) < TOL
        assert abs(np.trace(Q).real - expected[key]) < TOL
        for key2, Q2 in Pi_q6.items():
            if key != key2:
                assert np.linalg.norm(Q @ Q2) < TOL
    assert np.linalg.norm(sum(Pi_q6.values()) - np.eye(64)) < TOL

    # Isometric equivariant embedding; every Q6 sector fits in its
    # 20-dimensional target sector.
    assert np.linalg.norm(J.conj().T @ J - np.eye(64)) < TOL
    assert np.linalg.norm(S_sp @ J - J @ UL) < TOL
    assert np.linalg.norm(S_int @ J - J @ UU) < TOL

    # The normalized constant vector maps to the normalized constant
    # target vector.  K'un is a separate invariant state, not the
    # graph-Laplacian zero mode.
    q_uniform = np.ones(64, dtype=complex) / 8
    K = np.zeros(64, dtype=complex)
    K[0] = 1
    Omega = np.ones(180, dtype=complex) / np.sqrt(180)
    assert np.linalg.norm(J @ q_uniform - Omega) < TOL
    assert abs(np.vdot(Omega, J @ K) - 1/8) < TOL
    assert np.linalg.norm(J @ K - Omega) > 0.9

    # Do not claim Laplacian intertwining: only group representations
    # and the nine character sectors are identified by J.
    return {
        "dodeca_vertices": 20,
        "dodeca_edges": 30,
        "dodeca_faces": m["dodeca_faces"],
        "dodeca_C3_sector_dimensions": [8, 6, 6],
        "soccer_vertices": 60,
        "soccer_edges": 90,
        "soccer_faces": m["soccer_faces"],
        "spatial_C3_orbits": m["spatial_C3_orbits"],
        "mixed_dimension": 180,
        "mixed_sector_dimensions": {
            str(k): 20 for k in P
        },
        "q6_sector_dimensions": {
            str(k): v for k, v in expected.items()
        },
        "embedding_isometry_residual":
            float(np.linalg.norm(J.conj().T @ J - np.eye(64))),
        "spatial_intertwining_residual":
            float(np.linalg.norm(S_sp @ J - J @ UL)),
        "internal_intertwining_residual":
            float(np.linalg.norm(S_int @ J - J @ UU)),
        "constant_mode_intertwining_residual":
            float(np.linalg.norm(J @ q_uniform - Omega)),
        "kun_uniform_overlap": float(abs(np.vdot(Omega, J @ K))),
        "kun_is_distinct_from_constant_mode": True,
        "laplacian_intertwining_claimed": False,
    }


if __name__ == "__main__":
    result = run_audit()
    for key, value in result.items():
        print(f"{key}: {value}")


def _q6_vertex_permutation(block):
    """Cyclically rotate bit positions in the lower (0) or upper (1) trigram."""
    permutation = []
    for n in range(64):
        bits = tuple((n >> (5-k)) & 1 for k in range(6))
        offset = 0 if block == 0 else 3
        triple = bits[offset:offset+3]
        rotated = (triple[2], triple[0], triple[1])
        out = list(bits)
        out[offset:offset+3] = rotated
        m = 0
        for bit in out:
            m = (m << 1) | bit
        permutation.append(m)
    return permutation


def _source_q6_edges_and_faces():
    """Oriented cubical 1- and 2-cells of the six-cube 2-skeleton."""
    edges = []
    edge_index = {}
    for base in range(64):
        for axis in range(6):
            if ((base >> (5-axis)) & 1) == 0:
                edge_index[(base, axis)] = len(edges)
                edges.append((base, axis))

    B1 = np.zeros((64, len(edges)), dtype=float)
    for k, (base, axis) in enumerate(edges):
        head = base | (1 << (5-axis))
        B1[base, k] = -1
        B1[head, k] = 1

    faces = []
    for i in range(6):
        for j in range(i+1, 6):
            for base in range(64):
                if ((base >> (5-i)) & 1) or ((base >> (5-j)) & 1):
                    continue
                faces.append((base, i, j))
    assert len(edges) == 192 and len(faces) == 240

    B2 = np.zeros((len(edges), len(faces)), dtype=float)
    for k, (base, i, j) in enumerate(faces):
        bi = base | (1 << (5-i))
        bj = base | (1 << (5-j))
        B2[edge_index[(base, i)], k] += 1
        B2[edge_index[(bi, j)], k] += 1
        B2[edge_index[(bj, i)], k] -= 1
        B2[edge_index[(base, j)], k] -= 1
    assert np.linalg.norm(B1 @ B2) == 0
    return edges, faces, edge_index, B1, B2


def _signed_edge_action(edges, edge_index, vertex_permutation):
    """Induced signed permutation on oriented cube edges."""
    p = np.zeros((len(edges), len(edges)), dtype=float)
    for source_index, (base, axis) in enumerate(edges):
        tail = base
        head = base | (1 << (5-axis))
        mt, mh = vertex_permutation[tail], vertex_permutation[head]
        target_base = min(mt, mh)
        differing = mt ^ mh
        target_axis = 5 - int(np.log2(differing))
        target_index = edge_index[(target_base, target_axis)]
        sign = 1 if mt < mh else -1
        p[target_index, source_index] = sign
    return p


def _soccer_spatial_faces():
    """Oriented pentagon/hexagon face cycles of the truncated icosahedron."""
    adj = _icosahedron()
    directed, _ = _truncated_icosahedron_graph()
    vertex_index = {e: i for i, e in enumerate(directed)}
    faces = []

    # Twelve pentagons: the five neighbours of each original icosahedron
    # vertex form a 5-cycle in its vertex link.
    for u in range(12):
        neighbors = set(adj[u])
        start = min(neighbors)
        nxt = min(adj[start] & neighbors)
        cycle = [start, nxt]
        prev, cur = start, nxt
        while True:
            choices = (adj[cur] & neighbors) - {prev}
            following = next(iter(choices))
            if following == start:
                break
            cycle.append(following)
            prev, cur = cur, following
        assert len(cycle) == 5
        faces.append([vertex_index[(u, v)] for v in cycle])

    # Twenty hexagons, one for each triangular face (a,b,c) of the
    # original icosahedron.
    triangles = [
        tri for tri in combinations(range(12), 3)
        if all(y in adj[x] for x, y in combinations(tri, 2))
    ]
    for a, b, c in triangles:
        cycle = [
            (a, b), (a, c), (c, a),
            (c, b), (b, c), (b, a),
        ]
        faces.append([vertex_index[e] for e in cycle])

    assert len(faces) == 32
    return faces


def _soccer_product_graph_and_actions(induced):
    """2-skeleton of truncated-icosahedron x three-cycle."""
    _, graph = _truncated_icosahedron_graph()
    spatial_edges = sorted(
        (i, j) for i, neighbors in enumerate(graph)
        for j in neighbors if i < j
    )
    spatial_faces = _soccer_spatial_faces()
    assert len(spatial_edges) == 90 and len(spatial_faces) == 32

    # Vertex ordering agrees with np.kron(spatial, internal): (v,a).
    vertex_index = lambda v, a: 3*v + a
    edge_cells = []
    edge_index = {}
    # Spatial edges at each of the three internal vertices.
    for a in range(3):
        for i, j in spatial_edges:
            edge_index[("sp", i, j, a)] = len(edge_cells)
            edge_cells.append(("sp", i, j, a))
    # Internal cycle edges, oriented a -> a+1 mod 3.
    for v in range(60):
        for a in range(3):
            edge_index[("int", v, a)] = len(edge_cells)
            edge_cells.append(("int", v, a))
    assert len(edge_cells) == 450

    B1 = np.zeros((180, 450), dtype=float)
    for k, cell in enumerate(edge_cells):
        if cell[0] == "sp":
            _, i, j, a = cell
            B1[vertex_index(i, a), k] = -1
            B1[vertex_index(j, a), k] = 1
        else:
            _, v, a = cell
            B1[vertex_index(v, a), k] = -1
            B1[vertex_index(v, (a+1) % 3), k] = 1

    # Spatial action on the 180 vertices and 450 oriented edges.
    S0sp = np.zeros((180, 180), dtype=float)
    S1sp = np.zeros((450, 450), dtype=float)
    for v in range(60):
        for a in range(3):
            S0sp[vertex_index(induced[v], a), vertex_index(v, a)] = 1
    for k, cell in enumerate(edge_cells):
        if cell[0] == "sp":
            _, i, j, a = cell
            mi, mj = induced[i], induced[j]
            lo, hi = min(mi, mj), max(mi, mj)
            target = edge_index[("sp", lo, hi, a)]
            S1sp[target, k] = 1 if mi < mj else -1
        else:
            _, v, a = cell
            S1sp[edge_index[("int", induced[v], a)], k] = 1

    # Internal action: rotate the three copies and the oriented 3-cycle.
    S0int = np.zeros((180, 180), dtype=float)
    S1int = np.zeros((450, 450), dtype=float)
    for v in range(60):
        for a in range(3):
            S0int[vertex_index(v, (a+1) % 3), vertex_index(v, a)] = 1
    for k, cell in enumerate(edge_cells):
        if cell[0] == "sp":
            _, i, j, a = cell
            S1int[edge_index[("sp", i, j, (a+1) % 3)], k] = 1
        else:
            _, v, a = cell
            S1int[edge_index[("int", v, (a+1) % 3)], k] = 1

    # Product 2-cells: (spatial face x internal vertex) and
    # (spatial edge x internal edge).  The latter uses the Koszul sign
    # d(e_sp x e_int) = d(e_sp) x e_int - e_sp x d(e_int).
    face_cells = []
    for a in range(3):
        for face in spatial_faces:
            face_cells.append(("face", tuple(face), a))
    for i, j in spatial_edges:
        for a in range(3):
            face_cells.append(("mixed", i, j, a))
    assert len(face_cells) == 366

    B2 = np.zeros((450, 366), dtype=float)
    for k, cell in enumerate(face_cells):
        if cell[0] == "face":
            _, face, a = cell
            for x, y in zip(face, face[1:] + face[:1]):
                lo, hi = min(x, y), max(x, y)
                B2[edge_index[("sp", lo, hi, a)], k] += (
                    1 if x < y else -1
                )
        else:
            _, i, j, a = cell
            # + e_sp at internal vertex a; - e_sp at a+1.
            B2[edge_index[("sp", i, j, a)], k] += 1
            B2[edge_index[("sp", i, j, (a+1) % 3)], k] -= 1
            # + internal edge at spatial vertex j; - at i.
            B2[edge_index[("int", j, a)], k] += 1
            B2[edge_index[("int", i, a)], k] -= 1

    assert np.linalg.norm(B1 @ B2) < TOL
    assert np.linalg.norm(B1 @ S1sp - S0sp @ B1) < TOL
    assert np.linalg.norm(B1 @ S1int - S0int @ B1) < TOL
    assert np.linalg.norm(S0sp @ S0int - S0int @ S0sp) < TOL
    return B1, B2, S0sp, S0int, S1sp, S1int


def audit_equivariant_chain_map():
    """Construct and audit a degree-0/1 chain map; degree 2 is zero.

    This is deliberately the canonical minimum-norm lift.  It maps every
    Q6 edge cycle to zero, so it is NOT a Hodge-harmonic or 2-cell transfer.
    """
    model = build_model()
    J = model["J"]
    induced = [
        next(i for i in range(60) if abs(model["R"][i, j]) > 0.5)
        for j in range(60)
    ]
    source_edges, source_faces, source_edge_index, B1q, B2q = (
        _source_q6_edges_and_faces()
    )
    B1m, B2m, S0sp, S0int, S1sp, S1int = (
        _soccer_product_graph_and_actions(induced)
    )

    # Q6 vertex and signed edge actions.
    pL = _q6_vertex_permutation(0)
    pU = _q6_vertex_permutation(1)
    U0L = np.zeros((64, 64), dtype=float)
    U0U = np.zeros((64, 64), dtype=float)
    for j in range(64):
        U0L[pL[j], j] = 1
        U0U[pU[j], j] = 1
    U1L = _signed_edge_action(source_edges, source_edge_index, pL)
    U1U = _signed_edge_action(source_edges, source_edge_index, pU)

    assert np.linalg.norm(B1q @ U1L - U0L @ B1q) < TOL
    assert np.linalg.norm(B1q @ U1U - U0U @ B1q) < TOL
    assert np.linalg.norm(B1q @ B2q) < TOL
    assert np.linalg.norm(S0sp @ J - J @ U0L) < TOL
    assert np.linalg.norm(S0int @ J - J @ U0U) < TOL

    # The target product graph is connected, so im(B1m) is the
    # codimension-one zero-sum subspace.  J maps the Q6 constant vector
    # to the target constant vector, hence the following lift exists.
    F1 = np.linalg.pinv(B1m) @ J @ B1q
    residual_chain = np.linalg.norm(B1m @ F1 - J @ B1q)
    residual_cycle = np.linalg.norm(F1 @ B2q)
    residual_sp = np.linalg.norm(S1sp @ F1 - F1 @ U1L)
    residual_int = np.linalg.norm(S1int @ F1 - F1 @ U1U)
    rank_B1q = int(np.linalg.matrix_rank(B1q))
    rank_B2q = int(np.linalg.matrix_rank(B2q))
    source_cycle_dim = B1q.shape[1] - rank_B1q
    source_H1_dim = source_cycle_dim - rank_B2q
    source_H2_dim = B2q.shape[1] - rank_B2q

    # The canonical lift factors through the vertex boundary, and
    # therefore annihilates all source 1-cycles (including face boundaries).
    assert rank_B1q == 63 and rank_B2q == 129
    assert source_cycle_dim == 129 and source_H1_dim == 0
    assert source_H2_dim == 111
    assert residual_chain < 1e-8
    assert residual_cycle < 1e-8
    assert residual_sp < 1e-8
    assert residual_int < 1e-8

    return {
        "source_chain_dimensions": [64, 192, 240],
        "target_product_chain_dimensions": [180, 450, 366],
        "source_boundary_squared_residual": float(np.linalg.norm(B1q @ B2q)),
        "target_boundary_squared_residual": float(np.linalg.norm(B1m @ B2m)),
        "degree_1_chain_map_residual": float(residual_chain),
        "face_boundary_annihilation_residual": float(residual_cycle),
        "spatial_equivariance_residual": float(residual_sp),
        "internal_equivariance_residual": float(residual_int),
        "degree_2_map": "zero map (not a Hodge transfer)",
        "source_boundary_ranks": [rank_B1q, rank_B2q],
        "source_cycle_space_dimension": source_cycle_dim,
        "source_betti_1": source_H1_dim,
        "source_betti_2": source_H2_dim,
        "transferred_source_cycle_rank": 0,
    }


if __name__ == "__main__":
    print("equivariant_chain_map:")
    for key, value in audit_equivariant_chain_map().items():
        print(f"{key}: {value}")

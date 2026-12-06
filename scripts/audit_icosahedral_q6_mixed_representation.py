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

    # Target eigenbases.  In the trivial spatial sector, choose the
    # uniform vector first so K'un maps to the global Earth reference.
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

    # Source Q6 sector bases; the first (0,0) vector is |000;000>.
    source_bases = {}
    for r in range(3):
        for s in range(3):
            source_bases[(r, s)] = np.column_stack([
                np.kron(trigram_bases[r][:, i], trigram_bases[s][:, j])
                for i in range(trigram_bases[r].shape[1])
                for j in range(trigram_bases[s].shape[1])
            ])

    # Explicit isometric intertwiner J: C^64 -> C^60 tensor C^3.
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

    # The K'un basis vector maps to the uniform global Earth mode.
    K = np.zeros(64, dtype=complex)
    K[0] = 1
    Omega = np.ones(180, dtype=complex) / np.sqrt(180)
    assert np.linalg.norm(J @ K - Omega) < TOL

    # Do not claim Laplacian intertwining: only group representations
    # and the nine character sectors are identified by J.
    return {
        "dodeca_vertices": 20,
        "dodeca_edges": 30,
        "dodeca_faces": dodeca_faces,
        "dodeca_C3_sector_dimensions": [8, 6, 6],
        "soccer_vertices": 60,
        "soccer_edges": 90,
        "soccer_faces": soccer_faces,
        "spatial_C3_orbits": len(soccer_cycles),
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
        "earth_reference_residual":
            float(np.linalg.norm(J @ K - Omega)),
        "laplacian_intertwining_claimed": False,
    }


if __name__ == "__main__":
    result = run_audit()
    for key, value in result.items():
        print(f"{key}: {value}")

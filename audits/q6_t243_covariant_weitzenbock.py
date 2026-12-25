"""T243 exact audit: covariance-support geometry and Hodge baseline on J(6,3).

This deliberately stops before calling the result a Weitzenboeck identity.
The local covariance tensors define rank-four support spaces in R^6.
For every Johnson edge, the adjacent supports intersect in dimension three,
leaving a one-dimensional normal line whose transport needs an extra
orientation/gauge convention. The audit also builds the exact simplicial
Hodge 1-Laplacian as a baseline, not as a covariant Laplacian.
"""
from collections import Counter
import importlib.util
from pathlib import Path
import sys

import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

_spec = importlib.util.spec_from_file_location(
    "t243_t228", ROOT / "audits/q6_t228_nonorientable_johnson_surface.py"
)
T228 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(T228)


def audit():
    vertices = list(T228.VERTICES)
    edges = list(T228.EDGES)
    faces = [tuple(sorted(face)) for face in T228.FACES]
    vid = {v: i for i, v in enumerate(vertices)}
    edge_id = {edge: i for i, edge in enumerate(edges)}
    assert (len(vertices), len(edges), len(faces)) == (20, 90, 60)

    x = {v: sp.Matrix([int(bit) for bit in v]) for v in vertices}
    neighbors = {v: set() for v in vertices}
    for a, b in edges:
        neighbors[a].add(b)
        neighbors[b].add(a)
    assert {len(nbrs) for nbrs in neighbors.values()} == {9}

    # Exact equal-weight covariance on the nine link landmarks.
    covariance = {}
    covariance_ranks = []
    support_kernel_dimensions = []
    for v in vertices:
        X = sp.Matrix.vstack(*(x[w].T for w in sorted(neighbors[v])))
        mean = sum((X[i, :] for i in range(X.rows)), sp.zeros(1, 6)) / X.rows
        centered = X - sp.ones(X.rows, 1) * mean
        Sigma = centered.T * centered / X.rows
        assert Sigma == Sigma.T
        covariance[v] = Sigma
        covariance_ranks.append(Sigma.rank())
        support_kernel_dimensions.append(len(Sigma.nullspace()))

    # The support of Sigma_v is im(Sigma_v). For adjacent vertices,
    # dim(U_v intersect U_w) = rank(U_v)+rank(U_w)-rank(U_v+U_w).
    intersection_dimensions = []
    joined_support_ranks = []
    for a, b in edges:
        joined_rank = covariance[a].row_join(covariance[b]).rank()
        joined_support_ranks.append(joined_rank)
        intersection_dimensions.append(
            covariance[a].rank() + covariance[b].rank() - joined_rank
        )

    # Canonical edge transport: if S and T differ by exchanging a in S
    # with b outside S, use the ambient coordinate transposition (a b).
    # It maps U_S isometrically onto U_T and fixes U_S intersect U_T pointwise.
    def exchange_indices(u, v):
        return [i for i, (p, q) in enumerate(zip(u, v)) if p != q]

    def swap_matrix(i, j):
        P = sp.eye(6)
        P[i, i] = 0
        P[j, j] = 0
        P[i, j] = 1
        P[j, i] = 1
        return P

    transport = {}
    edge_transport_checks = []
    fiber_bases = {}
    for v in vertices:
        fiber_bases[v] = sp.Matrix.hstack(*covariance[v].columnspace())
        assert fiber_bases[v].shape == (6, 4)

    # Cache exact fibre metrics and left inverses once per base vertex.
    # This replaces hundreds of repeated Gauss-Jordan coordinate solves.
    fiber_grams = {v: fiber_bases[v].T * fiber_bases[v] for v in vertices}
    fiber_gram_inverses = {v: fiber_grams[v].inv() for v in vertices}
    fiber_left_inverses = {
        v: fiber_gram_inverses[v] * fiber_bases[v].T for v in vertices
    }

    def fiber_coordinates(target_base, source_base, ambient_map):
        """Exact coordinate map for ambient_map: U_source -> U_target."""
        target = fiber_bases[target_base]
        source = fiber_bases[source_base]
        coords = fiber_left_inverses[target_base] * ambient_map * source
        assert target * coords == ambient_map * source
        return coords

    for u, v in edges:
        i, j = exchange_indices(u, v)
        assert len((i, j)) == 2
        P = swap_matrix(i, j)
        transport[(u, v)] = P
        transport[(v, u)] = P
        Bu, Bv = fiber_bases[u], fiber_bases[v]
        assert sp.Matrix.hstack(Bv, P * Bu).rank() == 4
        # The intersection is obtained from the nullspace of [Bu|-Bv].
        relation_basis = sp.Matrix.hstack(Bu, -Bv).nullspace()
        assert len(relation_basis) == 3
        intersection = sp.Matrix.hstack(
            *(Bu * z[:4, :] for z in relation_basis)
        )
        assert (P - sp.eye(6)) * intersection == sp.zeros(6, 3)
        assert P.T * P == sp.eye(6)
        edge_transport_checks.append(True)

    # Face holonomy along u -> v -> w -> u. The product is an exact
    # O(4)-reflection on the base fiber: eigenvalues (+1,+1,+1,-1).
    face_holonomy_orders = []
    face_holonomy_traces = []
    face_holonomy_determinants = []
    face_holonomy_ranks = []
    face_holonomy_matrices = []
    for u, v, w in faces:
        H = transport[(w, u)] * transport[(v, w)] * transport[(u, v)]
        Bu = fiber_bases[u]
        assert sp.Matrix.hstack(Bu, H * Bu).rank() == 4
        C = fiber_coordinates(u, u, H)
        assert C**2 == sp.eye(4)
        assert sp.trace(C) == 2
        assert C.det() == -1
        assert (C - sp.eye(4)).rank() == 1
        face_holonomy_orders.append(2)
        face_holonomy_traces.append(int(sp.trace(C)))
        face_holonomy_determinants.append(int(C.det()))
        face_holonomy_ranks.append(int((C - sp.eye(4)).rank()))
        face_holonomy_matrices.append(C)

    # Build the exact connection energy on sections of the rank-four bundle.
    # For edge uv its contribution is ||B_u x_u - P_uv B_v x_v||^2.
    # The assembled 80x80 stiffness matrix is symmetric by construction.
    fiber_index = {v: i for i, v in enumerate(vertices)}
    Kconn = sp.zeros(4 * len(vertices), 4 * len(vertices))
    Gbundle = sp.zeros(4 * len(vertices), 4 * len(vertices))
    for vi, v in enumerate(vertices):
        sl = slice(4 * vi, 4 * vi + 4)
        Gbundle[sl, sl] = fiber_bases[v].T * fiber_bases[v]
    for u, v in edges:
        iu, iv = fiber_index[u], fiber_index[v]
        su, sv = slice(4 * iu, 4 * iu + 4), slice(4 * iv, 4 * iv + 4)
        Bu, Bv = fiber_bases[u], fiber_bases[v]
        P = transport[(u, v)]
        Kconn[su, su] += Bu.T * Bu
        Kconn[sv, sv] += Bv.T * Bv
        cross = -Bu.T * P * Bv
        Kconn[su, sv] += cross
        Kconn[sv, su] += cross.T
    assert Kconn.shape == (80, 80)
    assert Kconn == Kconn.T
    assert (Kconn - Kconn.T).is_zero_matrix

    # Bundle-valued cellular cochains with fibers based at the least
    # vertex of each simplex. Curvature is retained: d_A^1 d_A^0 need
    # not vanish for this non-flat connection.
    edge_bases = {edge: fiber_bases[edge[0]] for edge in edges}
    face_bases = {face: fiber_bases[face[0]] for face in faces}
    edge_coord_transport = {}
    for u, v in edges:
        edge_coord_transport[(u, v)] = fiber_coordinates(u, v, transport[(u, v)])
    edge_coord_transport_inverse = {
        edge: matrix.inv() for edge, matrix in edge_coord_transport.items()
    }

    vertex_block = {v: 4 * i for i, v in enumerate(vertices)}
    edge_block = {e: 4 * i for i, e in enumerate(edges)}
    face_block = {f: 4 * i for i, f in enumerate(faces)}
    DA0 = sp.MutableSparseMatrix(4 * len(edges), 4 * len(vertices), {})
    DA1 = sp.MutableSparseMatrix(4 * len(faces), 4 * len(edges), {})
    G0 = sp.MutableSparseMatrix(4 * len(vertices), 4 * len(vertices), {})
    G1 = sp.MutableSparseMatrix(4 * len(edges), 4 * len(edges), {})
    G2 = sp.MutableSparseMatrix(4 * len(faces), 4 * len(faces), {})
    G0inv = sp.MutableSparseMatrix(4 * len(vertices), 4 * len(vertices), {})
    G1inv = sp.MutableSparseMatrix(4 * len(edges), 4 * len(edges), {})
    G2inv = sp.MutableSparseMatrix(4 * len(faces), 4 * len(faces), {})

    def put_block(M, row, col, block):
        for i in range(4):
            for j in range(4):
                if block[i, j] != 0:
                    M[row + i, col + j] = block[i, j]

    def add_block(M, row, col, block):
        for i in range(4):
            for j in range(4):
                if block[i, j] != 0:
                    M[row + i, col + j] += block[i, j]

    def put_gram(M, Minv, offset, base_vertex):
        put_block(M, offset, offset, fiber_grams[base_vertex])
        put_block(Minv, offset, offset, fiber_gram_inverses[base_vertex])

    for v in vertices:
        put_gram(G0, G0inv, vertex_block[v], v)
    for edge in edges:
        put_gram(G1, G1inv, edge_block[edge], edge[0])
        u, v = edge
        row = edge_block[edge]
        put_block(DA0, row, vertex_block[u], -sp.eye(4))
        put_block(DA0, row, vertex_block[v], edge_coord_transport[(u, v)])
    for face in faces:
        put_gram(G2, G2inv, face_block[face], face[0])
        u, v, w = face
        row = face_block[face]
        e_uv, e_uw, e_vw = (u, v), (u, w), (v, w)
        put_block(DA1, row, edge_block[e_uv], sp.eye(4))
        put_block(DA1, row, edge_block[e_uw], -sp.eye(4))
        put_block(
            DA1, row, edge_block[e_vw],
            edge_coord_transport[(u, v)]
        )

    curvature_defects = []
    for u, v, w in faces:
        defect = (
            edge_coord_transport[(u, v)] * edge_coord_transport[(v, w)]
            - edge_coord_transport[(u, w)]
        )
        assert defect.rank() == 1
        curvature_defects.append(defect)
    DA2DA0 = DA1 * DA0
    assert DA0.shape == (360, 80)
    assert DA1.shape == (240, 360)
    assert DA2DA0.shape == (240, 80)

    # Metric adjoints and the degree-one bundle Hodge operator. This is
    # well-defined as a positive self-adjoint operator even though d_A^2
    # is the nonzero curvature defect above.
    DA0_star = G0inv * DA0.T * G1
    DA1_star = G1inv * DA1.T * G2
    DeltaA1 = DA0 * DA0_star + DA1_star * DA1
    assert DeltaA1.shape == (360, 360)
    assert G1 * DeltaA1 == DeltaA1.T * G1

    # Resolve the full vertex-star contribution independently, rather than
    # truncating it to pairs of edges that share a triangular face.
    # For each vertex v, assemble the local divergence map from its incident
    # edge fibers to the v-fiber, then form its metric adjoint product.
    # This reproduces the complete d_A^0(d_A^0)^* block pattern.
    vertex_star_term = DA0 * DA0_star
    face_curl_term = DA1_star * DA1
    assert DeltaA1 == vertex_star_term + face_curl_term

    def nonzero_block_positions(matrix, block_size=4):
        """Return exact nonzero block coordinates without dense block slicing."""
        sparse = sp.SparseMatrix(matrix)
        return {
            (row // block_size, col // block_size)
            for (row, col), value in sparse.todok().items()
            if value != 0
        }

    def offdiag_edge_pairs(matrix):
        return {
            tuple(sorted((edges[i], edges[j])))
            for i, j in nonzero_block_positions(matrix)
            if i < j
        }

    vertex_star_offdiag_pairs = offdiag_edge_pairs(vertex_star_term)
    face_curl_offdiag_pairs = offdiag_edge_pairs(face_curl_term)

    # Rough connection Laplacian on the edge-adjacency graph (line graph
    # induced by the triangular faces). For adjacent edge-cells e,f with
    # common vertex z, transport from base(f) to base(e) along
    # base(f) -> z -> base(e). This is an independently specified
    # graph-connection energy, not defined as a residual of DeltaA1.
    edge_face_pairs = set()
    edge_faces = {edge: [] for edge in edges}
    for fi, (u, v, w) in enumerate(faces):
        tri_edges = [(u, v), (u, w), (v, w)]
        for edge in tri_edges:
            edge_faces[edge].append(fi)
        for ii in range(3):
            for jj in range(ii + 1, 3):
                e, fedge = sorted((tri_edges[ii], tri_edges[jj]))
                edge_face_pairs.add((e, fedge))

    edge_basis_index = {edge: i for i, edge in enumerate(edges)}
    Krough = sp.MutableSparseMatrix(4 * len(edges), 4 * len(edges), {})
    rough_transports = {}
    for e, fedge in sorted(edge_face_pairs):
        common = set(e).intersection(fedge)
        assert len(common) == 1
        z = next(iter(common))
        be, bf = e[0], fedge[0]
        Q = sp.eye(6)
        if be != z:
            Q = transport[(be, z)] * Q
        if z != bf:
            Q = Q * transport[(z, bf)]
        Be, Bf = fiber_bases[be], fiber_bases[bf]
        assert sp.Matrix.hstack(Be, Q * Bf).rank() == 4
        Tef = fiber_coordinates(be, bf, Q)
        assert Tef.T * (Be.T * Be) * Tef == Bf.T * Bf
        rough_transports[(e, fedge)] = Tef
        ie, jf = edge_basis_index[e], edge_basis_index[fedge]
        re, rf = 4 * ie, 4 * jf
        Ge, Gf = Be.T * Be, Bf.T * Bf
        cross = -Be.T * Q * Bf
        add_block(Krough, re, re, Ge)
        add_block(Krough, rf, rf, Gf)
        add_block(Krough, re, rf, cross)
        add_block(Krough, rf, re, cross.T)
    assert Krough == Krough.T
    Lrough = G1inv * Krough
    assert G1 * Lrough == Lrough.T * G1


    # Structural obstruction: Hodge couples every pair of distinct edges
    # sharing a vertex through d_A^0 (d_A^0)^*. The line graph includes only
    # pairs that are sides of a common triangle. A diagonal curvature term
    # cannot repair these missing off-diagonal couplings.
    all_incident_edge_pairs = set()
    for v in vertices:
        incident = [edge for edge in edges if v in edge]
        for ii in range(len(incident)):
            for jj in range(ii + 1, len(incident)):
                all_incident_edge_pairs.add(tuple(sorted((incident[ii], incident[jj]))))
    nonfacial_incident_pairs = sorted(all_incident_edge_pairs - edge_face_pairs)
    assert len(all_incident_edge_pairs) == 20 * (9 * 8 // 2)
    assert len(edge_face_pairs) == 3 * len(faces)
    assert len(nonfacial_incident_pairs) == 540

    # Second independent rough candidate: complete vertex-star graph.
    # Unlike the rejected face-line graph, every unordered pair of edges
    # sharing a vertex is included. Transport follows base(f)->z->base(e).
    full_star_pairs = set(all_incident_edge_pairs)
    Kfullstar = sp.MutableSparseMatrix(4 * len(edges), 4 * len(edges), {})
    full_star_transports = {}
    for e, fedge in sorted(full_star_pairs):
        common = set(e).intersection(fedge)
        assert len(common) == 1
        z = next(iter(common))
        be, bf = e[0], fedge[0]
        Q = sp.eye(6)
        if be != z:
            Q = transport[(be, z)] * Q
        if z != bf:
            Q = Q * transport[(z, bf)]
        Be, Bf = fiber_bases[be], fiber_bases[bf]
        Tef = fiber_coordinates(be, bf, Q)
        assert Tef.T * (Be.T * Be) * Tef == Bf.T * Bf
        full_star_transports[(e, fedge)] = Tef
        ie, jf = edge_basis_index[e], edge_basis_index[fedge]
        re, rf = 4 * ie, 4 * jf
        Ge, Gf = Be.T * Be, Bf.T * Bf
        cross = -Be.T * Q * Bf
        add_block(Kfullstar, re, re, Ge)
        add_block(Kfullstar, rf, rf, Gf)
        add_block(Kfullstar, re, rf, cross)
        add_block(Kfullstar, rf, re, cross.T)
    assert Kfullstar == Kfullstar.T
    Lfullstar = G1inv * Kfullstar
    assert G1 * Lfullstar == Lfullstar.T * G1


    assert vertex_star_offdiag_pairs == all_incident_edge_pairs
    assert face_curl_offdiag_pairs == edge_face_pairs
    assert len(vertex_star_offdiag_pairs) == 720
    assert len(face_curl_offdiag_pairs) == 180

    # Canonical complete-star covariant divergence. For an oriented edge
    # e=(u,v), its fiber is based at u. The local divergence contributes
    # -x_e at u and transports x_e back to v with T_uv^{-1}. Assemble this
    # map directly from incidence orientation and edge transports.
    StarDiv = sp.MutableSparseMatrix(4 * len(vertices), 4 * len(edges), {})
    for edge in edges:
        u, v = edge
        row = edge_block[edge]
        Tuv = edge_coord_transport[(u, v)]  # coordinates at v -> coordinates at u
        put_block(StarDiv, vertex_block[u], row, -sp.eye(4))
        put_block(StarDiv, vertex_block[v], row, edge_coord_transport_inverse[edge])
    assert StarDiv.shape == (80, 360)
    star_divergence_matches_metric_adjoint = StarDiv == DA0_star
    assert star_divergence_matches_metric_adjoint
    Lstar_divergence = DA0 * StarDiv
    assert Lstar_divergence == vertex_star_term
    face_residual = DeltaA1 - Lstar_divergence
    assert face_residual == face_curl_term

    face_residual_offdiag_pairs = offdiag_edge_pairs(face_residual)
    assert face_residual_offdiag_pairs == edge_face_pairs
    assert len(face_residual_offdiag_pairs) == 180
    face_residual_is_block_diagonal = not face_residual_offdiag_pairs

    # Independent local curvature candidate: sum (I-Hol_face) over
    # incident triangles, parallel-transported from the face basepoint
    # to the basepoint of each edge-cell. Each summand is positive
    # semidefinite and metric-self-adjoint. No coefficient is fitted.
    Rholonomy = sp.MutableSparseMatrix(4 * len(edges), 4 * len(edges), {})
    for edge in edges:
        ie = edge_basis_index[edge]
        be = edge[0]
        Be = fiber_bases[be]
        block = sp.zeros(4, 4)
        for fi in edge_faces[edge]:
            u, v, w = faces[fi]
            Bu = fiber_bases[u]
            Hcoords = face_holonomy_matrices[fi]
            Q = sp.eye(6) if be == u else transport[(be, u)]
            T = fiber_coordinates(be, u, Q)
            block += T * (sp.eye(4) - Hcoords) * T.inv()
        put_block(Rholonomy, 4 * ie, 4 * ie, block)
    assert G1 * Rholonomy == Rholonomy.T * G1

    # Test the complete-star rough candidate against the independently
    # defined face-holonomy endomorphism. Keep the residual explicit.
    full_star_residual = DeltaA1 - Lfullstar - Rholonomy
    full_star_residual_positions = nonzero_block_positions(full_star_residual)
    full_star_residual_nonzero_blocks = len(full_star_residual_positions)
    full_star_residual_diagonal_blocks = sum(
        1 for i, j in full_star_residual_positions if i == j
    )
    full_star_candidate_exact = full_star_residual.is_zero_matrix

    # Test the non-tautological candidate identity. The curvature term
    # above comes from face holonomy, while Lrough comes from edge
    # adjacency; neither is defined using the Hodge residual.
    weitzenboeck_residual = DeltaA1 - Lrough - Rholonomy
    weitzenboeck_candidate_exact = weitzenboeck_residual.is_zero_matrix
    residual_positions = nonzero_block_positions(weitzenboeck_residual)
    residual_nonzero_blocks = len(residual_positions)
    residual_diagonal_blocks = sum(
        1 for i, j in residual_positions if i == j
    )
    assert weitzenboeck_residual == DeltaA1 - Lrough - Rholonomy

    # Exact witness outside the line graph: DeltaA1 has a nonzero block,
    # while both proposed right-hand-side terms have zero in that block.
    witness_e, witness_f = nonfacial_incident_pairs[0]
    wi, wj = edge_basis_index[witness_e], edge_basis_index[witness_f]
    witness_block = DeltaA1[4*wi:4*wi+4, 4*wj:4*wj+4]
    assert witness_block != sp.zeros(4, 4)
    assert (witness_e, witness_f) not in edge_face_pairs
    assert Lrough[4*wi:4*wi+4, 4*wj:4*wj+4] == sp.zeros(4, 4)
    assert Rholonomy[4*wi:4*wi+4, 4*wj:4*wj+4] == sp.zeros(4, 4)
    assert weitzenboeck_residual[4*wi:4*wi+4, 4*wj:4*wj+4] == witness_block

    # Canonically oriented simplicial coboundaries on the T228 surface.
    D0 = sp.zeros(len(edges), len(vertices))
    for ei, (a, b) in enumerate(edges):
        D0[ei, vid[a]] = -1
        D0[ei, vid[b]] = 1

    D1 = sp.zeros(len(faces), len(edges))
    for fi, (a, b, c) in enumerate(faces):
        D1[fi, edge_id[(b, c)]] = 1
        D1[fi, edge_id[(a, c)]] = -1
        D1[fi, edge_id[(a, b)]] = 1
    assert D1 * D0 == sp.zeros(len(faces), len(vertices))

    # Unweighted Euclidean cochain inner products. This is the ordinary
    # combinatorial Hodge Laplacian, not a connection Laplacian.
    Delta1 = D0 * D0.T + D1.T * D1
    assert Delta1 == Delta1.T
    assert Delta1.rank() == 79
    assert D0.rank() == 19
    assert D1.rank() == 60
    harmonic_dimension = Delta1.cols - Delta1.rank()
    assert harmonic_dimension == 11

    return {
        "surface_f_vector": [len(vertices), len(edges), len(faces)],
        "link_landmarks_per_vertex": 9,
        "local_covariance_ranks": covariance_ranks,
        "local_covariance_kernel_dimensions": support_kernel_dimensions,
        "adjacent_support_join_ranks": dict(sorted(Counter(joined_support_ranks).items())),
        "adjacent_support_intersection_dimensions": dict(sorted(Counter(intersection_dimensions).items())),
        "coboundary_D0_shape": list(D0.shape),
        "coboundary_D1_shape": list(D1.shape),
        "D1D0_zero": True,
        "rank_D0": D0.rank(),
        "rank_D1": D1.rank(),
        "hodge_1_laplacian_shape": list(Delta1.shape),
        "hodge_1_laplacian_rank": Delta1.rank(),
        "hodge_1_harmonic_dimension": harmonic_dimension,
        "connection_status": "EXACT_CERTIFICATE: coordinate-swap transport is an isometry and fixes every adjacent support intersection",
        "weitzenboeck_status": ("EXACT_CERTIFICATE: specified rough Laplacian plus independently defined holonomy curvature equals bundle Hodge operator" if weitzenboeck_candidate_exact else "OPEN: canonical edge-graph rough Laplacian plus face-holonomy curvature candidate does not equal bundle Hodge operator"),
        "edge_transport_checks": len(edge_transport_checks),
        "face_holonomy_orders": dict(sorted(Counter(face_holonomy_orders).items())),
        "face_holonomy_traces_on_fiber": dict(sorted(Counter(face_holonomy_traces).items())),
        "face_holonomy_determinants_on_fiber": dict(sorted(Counter(face_holonomy_determinants).items())),
        "face_holonomy_rank_minus_identity": dict(sorted(Counter(face_holonomy_ranks).items())),
        "connection_stiffness_shape": list(Kconn.shape),
        "connection_stiffness_symmetric": Kconn == Kconn.T,
        "bundle_DA0_shape": list(DA0.shape),
        "bundle_DA1_shape": list(DA1.shape),
        "bundle_curvature_defect_shape": list(DA2DA0.shape),
        "bundle_curvature_face_ranks": dict(sorted(Counter(d.rank() for d in curvature_defects).items())),
        "bundle_hodge_1_shape": list(DeltaA1.shape),
        "bundle_hodge_1_selfadjoint_in_metric": G1 * DeltaA1 == DeltaA1.T * G1,
        "rough_edge_adjacency_count": len(edge_face_pairs),
        "all_incident_edge_pair_count": len(all_incident_edge_pairs),
        "nonfacial_incident_edge_pair_count": len(nonfacial_incident_pairs),
        "vertex_star_offdiag_pair_count": len(vertex_star_offdiag_pairs),
        "vertex_star_support_matches_all_incident_pairs": vertex_star_offdiag_pairs == all_incident_edge_pairs,
        "face_curl_offdiag_pair_count": len(face_curl_offdiag_pairs),
        "face_curl_support_matches_face_pairs": face_curl_offdiag_pairs == edge_face_pairs,
        "hodge_split_exact": DeltaA1 == vertex_star_term + face_curl_term,
        "star_divergence_shape": list(StarDiv.shape),
        "star_divergence_matches_metric_adjoint": star_divergence_matches_metric_adjoint,
        "star_divergence_laplacian_matches_vertex_term": Lstar_divergence == vertex_star_term,
        "star_divergence_offdiag_pair_count": len(vertex_star_offdiag_pairs),
        "face_residual_offdiag_pair_count": len(face_residual_offdiag_pairs),
        "face_residual_is_block_diagonal": face_residual_is_block_diagonal,
        "nonfacial_hodge_witness_edges": [list(witness_e), list(witness_f)],
        "nonfacial_hodge_witness_block_nonzero": witness_block != sp.zeros(4, 4),
        "full_star_pair_count": len(full_star_pairs),
        "full_star_rough_shape": list(Lfullstar.shape),
        "full_star_rough_selfadjoint_in_metric": G1 * Lfullstar == Lfullstar.T * G1,
        "full_star_candidate_exact": full_star_candidate_exact,
        "full_star_residual_nonzero_blocks": full_star_residual_nonzero_blocks,
        "full_star_residual_diagonal_blocks": full_star_residual_diagonal_blocks,
        "rough_laplacian_shape": list(Lrough.shape),
        "rough_laplacian_selfadjoint_in_metric": G1 * Lrough == Lrough.T * G1,
        "holonomy_curvature_shape": list(Rholonomy.shape),
        "holonomy_curvature_selfadjoint_in_metric": G1 * Rholonomy == Rholonomy.T * G1,
        "weitzenboeck_candidate_exact": weitzenboeck_candidate_exact,
        "weitzenboeck_candidate_status": ("EXACT_IDENTITY" if weitzenboeck_candidate_exact else "REJECTED_BY_NONFACIAL_VERTEX_COUPLING"),
        "weitzenboeck_residual_nonzero_blocks": residual_nonzero_blocks,
        "weitzenboeck_residual_diagonal_blocks": residual_diagonal_blocks,
        "scope": "Exact rational support-space, edge transport, face holonomy, bundle Hodge, face-line and complete-vertex-star rough candidates. Neither candidate is called a Weitzenboeck identity unless its exact residual vanishes; no teleparallel construction is claimed."
    }


if __name__ == "__main__":
    print(audit())

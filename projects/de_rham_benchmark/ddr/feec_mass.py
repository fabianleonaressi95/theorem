"""Consistent tensor-product cubical FEEC mass matrices.

Lowest-order tensor-product de Rham spaces: Q1 vertices, edge/face
tensor-product forms, and cellwise top forms. Degrees of freedom are
oriented integrals over cubical k-faces.
"""
from __future__ import annotations
from itertools import combinations
import numpy as np
import scipy.sparse as sp


def _minor_matrix(inv_g, components):
    """Exterior-power metric (Lambda^k g^{-1})_{I,J}."""
    nq = inv_g.shape[0]
    ncomp = len(components)
    W = np.empty((nq, ncomp, ncomp), dtype=float)
    if not components:
        W[:, 0, 0] = 1.0
        return W
    for a, I in enumerate(components):
        for b, J in enumerate(components):
            W[:, a, b] = np.linalg.det(inv_g[:, I, :][:, :, J])
    return W


def assemble_consistent_masses(mesh, geometry):
    """Assemble sparse consistent Gram matrices for all form degrees."""
    d = mesh.dim
    pts, qw = geometry.xiq, geometry.wq
    masses, diagnostics = [], []
    for k in range(d + 1):
        components = list(combinations(range(d), k))
        comp_id = {I: j for j, I in enumerate(components)}
        rows, cols, data = [], [], []
        for cid in range(mesh.nk[d]):
            ci = np.asarray(mesh.cell_lo[cid], dtype=int)
            _, g, _, _ = geometry._cell_frame(cid, pts)
            detg = np.linalg.det(g)
            if np.any(detg <= 0):
                raise ValueError(f"non-positive pullback metric determinant in cell {cid}")
            rho = np.sqrt(detg)
            invg = np.linalg.inv(g)
            W = _minor_matrix(invg, components)
            local_faces = ([cid] if k == d else mesh.cell_to_faces[cid][k])
            ndof = len(local_faces)
            phi = np.ones((ndof, len(pts)), dtype=float)
            cids = np.empty(ndof, dtype=int)
            for a, fid in enumerate(local_faces):
                f = mesh.faces[k][fid]
                cids[a] = comp_id[tuple(f.vary)]
                for axis, line in dict(f.fixed).items():
                    side = int(line - ci[axis])
                    if side not in (0, 1):
                        raise ValueError("face is not a facet of its listed cell")
                    x = pts[:, axis]
                    phi[a] *= x if side else (1.0 - x)
            local = np.empty((ndof, ndof), dtype=float)
            weighted_volume = qw * rho
            for a in range(ndof):
                Wa = W[:, cids[a], :]
                for b in range(a, ndof):
                    value = float(np.sum(weighted_volume * phi[a] * phi[b]
                                         * Wa[:, cids[b]]))
                    local[a, b] = local[b, a] = value
            rr, cc = np.meshgrid(local_faces, local_faces, indexing="ij")
            rows.extend(rr.ravel().tolist())
            cols.extend(cc.ravel().tolist())
            data.extend(local.ravel().tolist())
        M = sp.coo_matrix((data, (rows, cols)),
                          shape=(mesh.nk[k], mesh.nk[k])).tocsr()
        M.sum_duplicates()
        M.eliminate_zeros()
        asym = M - M.T
        asym_norm = float(np.max(np.abs(asym.data))) if asym.nnz else 0.0
        masses.append(M)
        diagnostics.append({"k": k, "n": int(mesh.nk[k]), "nnz": int(M.nnz),
                            "max_abs_asymmetry": asym_norm})
    return masses, diagnostics


def consistent_hodge_matrices(mesh, masses):
    """Build symmetric energy matrices B_k=M_k Delta_k using dense solves.

    B_k = D_{k-1} M_{k-1}^{-1} D_{k-1}^T M_k
          + D_k^T M_{k+1} D_k.
    Intended for moderate-size audit problems, not large production runs.
    """
    import scipy.linalg as la
    d = mesh.dim
    result = []
    for k in range(d + 1):
        Mk = masses[k].toarray()
        energy = np.zeros_like(Mk)
        if k > 0:
            Dm = mesh.dmat[k - 1].toarray()
            rhs = Dm.T @ Mk
            y = la.solve(masses[k - 1].toarray(), rhs, assume_a="pos")
            energy += Mk @ Dm @ y
        if k < d:
            Dp = mesh.dmat[k].toarray()
            energy += Dp.T @ masses[k + 1].toarray() @ Dp
        result.append(energy)
    return result


def assemble_q6_surface_masses(mesh):
    """Assemble consistent FEEC M0, M1, M2 on a refined Q6 2-skeleton.

    mesh follows the Q6WhitneyMesh data contract: n, vertices, edges
    (oriented endpoint pairs), and faces (oriented (p00,p10,p11,p01)
    square cycles). Each square is intrinsically a unit Euclidean square
    subdivided into n-by-n cells. This is a singular 2-complex embedded in
    R^6, not a six-dimensional volume mesh.

    The local matrices are the exact tensor-product lowest-order FEEC
    matrices: Q1 Lambda^0, Q^-_1 Lambda^1, and Q^-_1 Lambda^2. Edge
    orientation changes are handled by congruence with the local sign
    matrix. The routine deliberately assembles only degrees 0,1,2.
    """
    n = int(mesh.n)
    if n < 1:
        raise ValueError("mesh.n must be a positive integer")
    vertices = tuple(tuple(int(x) for x in v) for v in mesh.vertices)
    edges = tuple((tuple(int(x) for x in e[0]),
                   tuple(int(x) for x in e[1])) for e in mesh.edges)
    faces = tuple(tuple(tuple(int(x) for x in p) for p in f)
                  for f in mesh.faces)
    if any(len(v) != 6 for v in vertices):
        raise ValueError("Q6 surface vertices must have six coordinates")
    if len(set(vertices)) != len(vertices):
        raise ValueError("duplicate Q6 surface vertices")
    if any(len(f) != 4 for f in faces):
        raise ValueError("each Q6 2-cell must be an oriented four-vertex square")

    vertex_index = {v: i for i, v in enumerate(vertices)}
    edge_index = {}
    for i, (a, b) in enumerate(edges):
        key = tuple(sorted((a, b)))
        if key in edge_index:
            raise ValueError("duplicate geometric edge")
        edge_index[key] = i

    # Reference Q1 tensor-product nodal mass, in vertex order 00,10,11,01.
    one_d = np.asarray([[2.0, 1.0], [1.0, 2.0]], dtype=float) / 6.0
    coords = ((0, 0), (1, 0), (1, 1), (0, 1))
    local_m0 = np.asarray([
        [one_d[x, xx] * one_d[y, yy] for xx, yy in coords]
        for x, y in coords
    ]) / (n * n)

    # Q^-_1 Lambda^1 basis: (1-y)dx, x dy, y dx, (1-x)dy.
    local_m1 = np.zeros((4, 4), dtype=float)
    for a, b in ((0, 2), (1, 3)):
        local_m1[a, a] = local_m1[b, b] = 1.0 / 3.0
        local_m1[a, b] = local_m1[b, a] = 1.0 / 6.0

    r0, c0, v0 = [], [], []
    r1, c1, v1 = [], [], []
    r2, c2, v2 = [], [], []
    for fid, face in enumerate(faces):
        p00, p10, p11, p01 = face
        if any(p not in vertex_index for p in face):
            raise ValueError(f"face {fid} references an unknown vertex")
        dx = tuple(b - a for a, b in zip(p00, p10))
        dy = tuple(b - a for a, b in zip(p00, p01))
        ax_dx = [i for i, value in enumerate(dx) if value]
        ax_dy = [i for i, value in enumerate(dy) if value]
        if (len(ax_dx) != 1 or len(ax_dy) != 1
                or ax_dx[0] == ax_dy[0]
                or abs(dx[ax_dx[0]]) != 1 or abs(dy[ax_dy[0]]) != 1):
            raise ValueError(f"face {fid} is not an axis-aligned unit square")
        expected_p10 = tuple(a + b for a, b in zip(p00, dx))
        expected_p01 = tuple(a + b for a, b in zip(p00, dy))
        expected_p11 = tuple(a + b + c for a, b, c in zip(p00, dx, dy))
        if p10 != expected_p10 or p01 != expected_p01 or p11 != expected_p11:
            raise ValueError(f"face {fid} has inconsistent square-cycle ordering")

        local_vertices = [vertex_index[p] for p in face]
        local_edges, signs = [], []
        # All local basis edges are oriented in the positive coordinate direction.
        for a, b in ((p00, p10), (p10, p11), (p01, p11), (p00, p01)):
            key = tuple(sorted((a, b)))
            if key not in edge_index:
                raise ValueError(f"face {fid} references an unknown edge")
            eid = edge_index[key]
            local_edges.append(eid)
            signs.append(1 if edges[eid] == (a, b) else -1)
        signed_m1 = local_m1 * np.outer(signs, signs)

        for a in range(4):
            for b in range(4):
                r0.append(local_vertices[a]); c0.append(local_vertices[b])
                v0.append(local_m0[a, b])
                r1.append(local_edges[a]); c1.append(local_edges[b])
                v1.append(signed_m1[a, b])
        r2.append(fid); c2.append(fid); v2.append(float(n * n))

    nv, ne, nf = len(vertices), len(edges), len(faces)
    masses = [
        sp.coo_matrix((v0, (r0, c0)), shape=(nv, nv)).tocsr(),
        sp.coo_matrix((v1, (r1, c1)), shape=(ne, ne)).tocsr(),
        sp.coo_matrix((v2, (r2, c2)), shape=(nf, nf)).tocsr(),
    ]
    diagnostics = []
    for k, M in enumerate(masses):
        M.sum_duplicates()
        M.eliminate_zeros()
        asym = M - M.T
        diagnostics.append({
            "k": k, "n": int(M.shape[0]), "nnz": int(M.nnz),
            "max_abs_asymmetry": float(np.max(np.abs(asym.data))) if asym.nnz else 0.0,
            "min_diagonal": float(np.min(M.diagonal())) if M.shape[0] else 0.0,
        })
    return masses, diagnostics

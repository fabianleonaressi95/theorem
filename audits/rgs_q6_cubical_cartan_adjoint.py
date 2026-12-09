"""Weighted adjoint of Q6 covariant cubical coboundary D_A:C^2->C^3.

The Frobenius/diagonal-weight adjoint maps 3-cochains to 2-cochains. It is
not the link Euler-Lagrange covector and does not identify that covector with
D_A(E wedge_h E).
"""
from __future__ import annotations
from audits import rgs_q6_cubical_cartan_3cochain as c
from audits import rgs_q6_link_cartan_feec as q

def bivector_inner(A, B):
    return sum(A[a][b] * B[a][b] for a in range(4) for b in range(4))

def adjoint_transport_bivector(G, C):
    """Adjoint of B -> L(G) B L(G)^T under Frobenius pairing."""
    L = c.lorentz_matrix(G)
    return tuple(tuple(sum(L[x][a] * C[x][y] * L[y][b]
                           for x in range(4) for y in range(4))
                        for b in range(4)) for a in range(4))

def covariant_coboundary_adjoint_3_to_2(
        three_cochain, links=q.LINKS, cell_weights=None, face_weights=None):
    """Weighted Hilbert adjoint D_A*:C^3->C^2 for positive diagonal weights."""
    cells, faces = c.q6_three_cells(), c.q6_face_indices()
    cell_weights = {} if cell_weights is None else cell_weights
    face_weights = {} if face_weights is None else face_weights
    result = {face: c.ZERO_BIVECTOR for face in faces}
    for base, axes in cells:
        cell = (base, axes)
        if cell not in three_cochain:
            continue
        wc = float(cell_weights.get(cell, 1.0))
        if wc <= 0:
            raise ValueError("cell weights must be strictly positive")
        C = three_cochain[cell]
        for position, fixed_axis in enumerate(axes):
            remaining = tuple(axis for axis in axes if axis != fixed_axis)
            i, j = remaining
            sign = (-1) ** position
            lower = (base, i, j)
            upper_base = base | (1 << fixed_axis)
            upper = (upper_base, i, j)
            result[lower] = c._add4(result[lower], c._scale4(-sign * wc, C))
            P = c._path_to_face(base, upper_base, axes, links)
            pulled = adjoint_transport_bivector(P, C)
            result[upper] = c._add4(
                result[upper], c._scale4(sign * wc, pulled))
    for face in faces:
        wf = float(face_weights.get(face, 1.0))
        if wf <= 0:
            raise ValueError("face weights must be strictly positive")
        result[face] = antisymmetrize_bivector(
            c._scale4(1.0 / wf, result[face]))
    return result

def antisymmetrize_bivector(B):
    """Orthogonal projection onto Lambda^2 under the Frobenius pairing."""
    return tuple(tuple(0.5 * (B[a][b] - B[b][a])
                       for b in range(4)) for a in range(4))

def weighted_pairing(left, right, weights=None):
    weights = {} if weights is None else weights
    return sum(float(weights.get(key, 1.0)) * bivector_inner(value, right[key])
               for key, value in left.items() if key in right)

def adjoint_identity_residual(face_cochain, three_test, links=q.LINKS,
                              cell_weights=None, face_weights=None):
    """Return <D_A B,C>_3 - <B,D_A* C>_2."""
    cw = {} if cell_weights is None else cell_weights
    fw = {} if face_weights is None else face_weights
    forward = {cell: c.covariant_coboundary_2_to_3(
        cell[0], cell[1], face_cochain, links) for cell in c.q6_three_cells()}
    adjoint = covariant_coboundary_adjoint_3_to_2(
        three_test, links, cw, fw)
    return (weighted_pairing(forward, three_test, cw)
            - weighted_pairing(face_cochain, adjoint, fw))

"""Cubical Q6 wedge product E^a wedge_h E^b and covariant d_A on 3-cells.

Convention:
- canonical links U_uv transport the frame at v to the frame at u;
- canonical edge coframes are based at their source;
- all face and 3-cell outputs are based at their lexicographic lower vertex;
- face wedge coefficients are exact integrals of tensor-product cubical
  Whitney 1-form interpolants on each unit square;
- upper faces are parallel-transported to the 3-cell base before the
  oriented cubical boundary sum is taken.

This constructs a gauge-covariant 3-cochain D_A(E wedge_h E). It does not
assert equality with the Euler-Lagrange derivative of the separate
Log-holonomy Palatini action.
"""
from __future__ import annotations

import itertools
from audits import rgs_q6_link_cartan_feec as q

ZERO_BIVECTOR = tuple(tuple(0.0 for _ in range(4)) for _ in range(4))


def _add4(A, B):
    return tuple(tuple(A[a][b] + B[a][b] for b in range(4))
                 for a in range(4))


def _scale4(c, A):
    return tuple(tuple(c * A[a][b] for b in range(4))
                 for a in range(4))


def _vector(G, x):
    return q.vector_from_hermitian(q.spin_action(G, q.hermitian_vector(x)))


def _wedge_vectors(A, B):
    """Internal Lorentz bivector A^[a B^b], without a 1/2 convention."""
    return tuple(tuple(A[a] * B[b] - A[b] * B[a]
                       for b in range(4)) for a in range(4))


def q6_three_cells():
    """All positively oriented coordinate 3-cubes: C(6,3)*2^3 = 160."""
    cells = []
    for axes in itertools.combinations(range(6), 3):
        fixed = tuple(i for i in range(6) if i not in axes)
        for bits in itertools.product((0, 1), repeat=3):
            base = sum(bit << axis for bit, axis in zip(bits, fixed))
            cells.append((base, tuple(axes)))
    return tuple(cells)


def q6_face_indices():
    """All square faces as (base, i, j), with i<j and lower base bits zero."""
    faces = []
    for i, j in itertools.combinations(range(6), 2):
        fixed = tuple(k for k in range(6) if k not in (i, j))
        for bits in itertools.product((0, 1), repeat=4):
            base = sum(bit << axis for bit, axis in zip(bits, fixed))
            faces.append((base, i, j))
    return tuple(faces)


def _face_edge_vectors(base, i, j, links, edge_values):
    """Return Whitney-interpolant endpoint vectors for E_i(x_j), E_j(x_i)."""
    vi = base | (1 << i)
    vj = base | (1 << j)

    Ei0 = q.vector_from_hermitian(q.edge_coframe(
        base, vi, edge_values, links))
    Ei1_local = q.vector_from_hermitian(q.edge_coframe(
        vj, vj | (1 << i), edge_values, links))
    Pj = q.link(base, vj, links)
    Ei1 = _vector(Pj, Ei1_local)

    Ej0 = q.vector_from_hermitian(q.edge_coframe(
        base, vj, edge_values, links))
    Ej1_local = q.vector_from_hermitian(q.edge_coframe(
        vi, vi | (1 << j), edge_values, links))
    Pi = q.link(base, vi, links)
    Ej1 = _vector(Pi, Ej1_local)
    return (Ei0, Ei1), (Ej0, Ej1)


def face_wedge_coframe(base, i, j, links=q.LINKS,
                       edge_values=q.EDGE_COFRAMES):
    r"""Exact square integral of W_h(E)^a wedge W_h(E)^b.

    On the unit square:
      E_i(x_j)=(1-x_j)E_i^0+x_j E_i^1,
      E_j(x_i)=(1-x_i)E_j^0+x_i E_j^1.
    Their wedge coefficient integrates to the average of the four endpoint
    bivectors. This is the tensor-product cubical Whitney product.
    """
    if not (0 <= i < j < 6):
        raise ValueError("face directions must satisfy 0 <= i < j < 6")
    if base & ((1 << i) | (1 << j)):
        raise ValueError("face base must have zero bits in its free directions")
    (Ei0, Ei1), (Ej0, Ej1) = _face_edge_vectors(
        base, i, j, links, edge_values)
    total = ZERO_BIVECTOR
    for A in (Ei0, Ei1):
        for B in (Ej0, Ej1):
            total = _add4(total, _wedge_vectors(A, B))
    return _scale4(0.25, total)


def all_face_wedge_coframes(links=q.LINKS, edge_values=q.EDGE_COFRAMES):
    return {(base, i, j): face_wedge_coframe(
        base, i, j, links, edge_values)
        for base, i, j in q6_face_indices()}


def lorentz_matrix(G):
    """Finite vector representation induced by X -> G X G^dagger."""
    columns = []
    for basis in q.SIGMA:
        columns.append(q.vector_from_hermitian(q.spin_action(G, basis)))
    return tuple(tuple(columns[mu][a] for mu in range(4))
                 for a in range(4))


def transport_bivector(G, B):
    """Transport a Lorentz bivector from the endpoint frame to the base."""
    L = lorentz_matrix(G)
    return tuple(tuple(
        sum(L[a][c] * L[b][d] * B[c][d]
            for c in range(4) for d in range(4))
        for b in range(4)) for a in range(4))


def _path_to_face(base, face_base, axes, links):
    path = [base]
    current = base
    for axis in axes:
        if face_base & (1 << axis):
            current |= 1 << axis
            path.append(current)
    if current != face_base:
        raise ValueError("face base is not in the 3-cell")
    return q.path_transport(path, links)


def covariant_coboundary_2_to_3(base, axes, face_data,
                                links=q.LINKS):
    r"""Compute (D_A B) on an oriented coordinate 3-cell.

    For axes (i,j,k), the boundary convention is
      (B_jk|i=1 - B_jk|i=0)
    - (B_ik|j=1 - B_ik|j=0)
    + (B_ij|k=1 - B_ij|k=0).
    Each upper face is transported to the 3-cell base frame.
    """
    if len(axes) != 3 or tuple(sorted(axes)) != tuple(axes):
        raise ValueError("axes must be a sorted triple")
    if any(base & (1 << axis) for axis in axes):
        raise ValueError("3-cell base must have zero bits in free directions")
    result = ZERO_BIVECTOR
    for position, fixed_axis in enumerate(axes):
        remaining = tuple(axis for axis in axes if axis != fixed_axis)
        face_axes = tuple(sorted(remaining))
        sign = (-1) ** position
        lower_key = (base, face_axes[0], face_axes[1])
        upper_base = base | (1 << fixed_axis)
        upper_key = (upper_base, face_axes[0], face_axes[1])
        lower = face_data[lower_key]
        upper_local = face_data[upper_key]
        P = _path_to_face(base, upper_base, axes, links)
        upper = transport_bivector(P, upper_local)
        result = _add4(result, _scale4(sign, _add4(upper, _scale4(-1, lower))))
    return result


def all_covariant_three_cell_residuals(links=q.LINKS,
                                       edge_values=q.EDGE_COFRAMES):
    face_data = all_face_wedge_coframes(links, edge_values)
    return {(base, axes): covariant_coboundary_2_to_3(
        base, axes, face_data, links)
        for base, axes in q6_three_cells()}


def max_bivector_norm(data):
    return max((abs(value) for B in data.values()
                for row in B for value in row), default=0.0)


def gauge_covariance_error(gauge, links=q.LINKS,
                           edge_values=q.EDGE_COFRAMES):
    Uprime = q.gauge_transform_links(links, gauge)
    Eprime = q.gauge_transform_coframe(edge_values, gauge)
    before = all_covariant_three_cell_residuals(links, edge_values)
    after = all_covariant_three_cell_residuals(Uprime, Eprime)
    error = 0.0
    for key, B in before.items():
        expected = transport_bivector(gauge[key[0]], B)
        error = max(error, max(abs(after[key][a][b] - expected[a][b])
                               for a in range(4) for b in range(4)))
    return error


if __name__ == "__main__":
    import json
    residuals = all_covariant_three_cell_residuals()
    print(json.dumps({
        "three_cells": len(residuals),
        "face_wedge_cochains": len(all_face_wedge_coframes()),
        "max_abs_DA_EwedgeE": max_bivector_norm(residuals),
        "note": "nonzero is a discrete Einstein-Cartan torsion-side residual, not the link Euler-Lagrange covector",
    }, indent=2))

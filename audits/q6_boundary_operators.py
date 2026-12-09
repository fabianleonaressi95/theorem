"""Exact oriented boundary operators for the cubical 2-skeleton of Q6.

Conventions
-----------
Vertices are ordered lexicographically by their six bits.
Each edge is oriented from bit 0 to bit 1 along its varying axis.
Each square (i,j), i<j, is oriented by +e_i wedge +e_j.
D1 has shape (64, 192), mapping edge chains to vertex chains.
D2 has shape (192, 240), mapping face chains to edge chains.

Thus D1 @ D2 == 0 is the exact chain-complex identity ∂1∂2 = 0.
No physical coil or circuit assignment is inferred.
"""
from itertools import combinations, product

import numpy as np


def q6_vertices():
    """Return all 64 Q6 vertices in the canonical lexicographic order."""
    return tuple(product((0, 1), repeat=6))


def q6_edges():
    """Return 192 oriented edges as (axis, fixed_bits), oriented 0 -> 1."""
    edges = []
    for axis in range(6):
        other_axes = tuple(k for k in range(6) if k != axis)
        for fixed in product((0, 1), repeat=5):
            edges.append((axis, tuple(fixed)))
    return tuple(edges)


def _edge_index(axis, lower_vertex):
    """Index the positively oriented edge based at a vertex with axis bit 0."""
    fixed = tuple(lower_vertex[k] for k in range(6) if k != axis)
    return axis * 32 + sum(bit << (4 - n) for n, bit in enumerate(fixed))


def q6_boundary_operators():
    """Construct integer incidence matrices D1 (64x192), D2 (192x240).

    D1 uses -1 at an edge tail and +1 at its head.
    D2 uses the positively oriented square boundary
    v0 -> v1 -> v2 -> v3 -> v0 for i<j.
    """
    vertices = q6_vertices()
    edges = q6_edges()
    faces = tuple(
        (i, j, tuple(bits))
        for i, j in combinations(range(6), 2)
        for bits in product((0, 1), repeat=4)
    )
    vertex_index = {vertex: n for n, vertex in enumerate(vertices)}

    d1 = np.zeros((len(vertices), len(edges)), dtype=np.int8)
    for edge_number, (axis, fixed) in enumerate(edges):
        other_axes = tuple(k for k in range(6) if k != axis)
        tail = [0] * 6
        for k, bit in zip(other_axes, fixed):
            tail[k] = bit
        head = tail.copy()
        head[axis] = 1
        d1[vertex_index[tuple(tail)], edge_number] = -1
        d1[vertex_index[tuple(head)], edge_number] = 1

    d2 = np.zeros((len(edges), len(faces)), dtype=np.int8)
    for face_number, (i, j, fixed) in enumerate(faces):
        other_axes = tuple(k for k in range(6) if k not in (i, j))
        base = [0] * 6
        for k, bit in zip(other_axes, fixed):
            base[k] = bit
        v0 = tuple(base)
        v1 = list(base)
        v1[i] = 1
        v1 = tuple(v1)
        v2 = list(v1)
        v2[j] = 1
        v2 = tuple(v2)
        v3 = list(base)
        v3[j] = 1
        v3 = tuple(v3)

        # The four boundary edges, with signs relative to 0 -> 1.
        d2[_edge_index(i, v0), face_number] += 1
        d2[_edge_index(j, v1), face_number] += 1
        d2[_edge_index(i, v3), face_number] -= 1
        d2[_edge_index(j, v0), face_number] -= 1

    return {
        "vertices": vertices,
        "edges": edges,
        "faces": faces,
        "D1": d1,
        "D2": d2,
    }


def q6_face_chain_boundary(face_chain, operators=None):
    """Return the oriented edge-chain boundary D2 @ face_chain."""
    operators = q6_boundary_operators() if operators is None else operators
    chain = np.asarray(face_chain)
    if chain.shape != (len(operators["faces"]),):
        raise ValueError("face_chain must have one coefficient per Q6 square")
    if not np.all(np.isfinite(chain)):
        raise ValueError("face_chain coefficients must be finite")
    return operators["D2"] @ chain


def q6_three_cell_boundary_operator():
    """Construct D3 (240x160), the oriented 3-cube to square boundary.

    A 3-cell with axes i<j<k is oriented by +e_i wedge +e_j wedge +e_k.
    Its boundary is the alternating sum of its six coordinate square faces.
    Face ordering is exactly the same as q6_boundary_operators()['faces'].
    """
    faces = tuple(
        (i, j, tuple(bits))
        for i, j in combinations(range(6), 2)
        for bits in product((0, 1), repeat=4)
    )
    face_index = {face: n for n, face in enumerate(faces)}
    cells = tuple(
        (i, j, k, tuple(bits))
        for i, j, k in combinations(range(6), 3)
        for bits in product((0, 1), repeat=3)
    )
    d3 = np.zeros((len(faces), len(cells)), dtype=np.int8)

    for cell_number, (i, j, k, fixed) in enumerate(cells):
        other_axes = tuple(axis for axis in range(6)
                           if axis not in (i, j, k))
        coordinates = {axis: bit for axis, bit in zip(other_axes, fixed)}

        def add_face(a, b, fixed_axis, fixed_value, sign):
            coords = dict(coordinates)
            coords[fixed_axis] = fixed_value
            bits = tuple(coords[axis] for axis in range(6)
                         if axis not in (a, b))
            d3[face_index[(a, b, bits)], cell_number] += sign

        # ∂(e_i ∧ e_j ∧ e_k) =
        # (face_jk at i=1 - face_jk at i=0)
        # -(face_ik at j=1 - face_ik at j=0)
        # +(face_ij at k=1 - face_ij at k=0).
        add_face(j, k, i, 1, +1)
        add_face(j, k, i, 0, -1)
        add_face(i, k, j, 1, -1)
        add_face(i, k, j, 0, +1)
        add_face(i, j, k, 1, +1)
        add_face(i, j, k, 0, -1)

    return {"cells": cells, "D3": d3}

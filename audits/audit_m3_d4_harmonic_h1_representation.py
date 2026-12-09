"""Exact D4 representation on the three harmonic 1-cochains of the M3 orbit complex.

The harmonic space is computed as ker(B1) intersect ker(B2.T), not inferred
from Betti numbers alone.  The induced D4 character is then decomposed over
the five irreducible real/complex character types of D4.
"""
from __future__ import annotations

import json
import sympy as sp

from models.q6_topological_synchronization import build_q6_complex
from audits.audit_m3_d4_orbit_edge_hodge import _group, _r, _s, _compose, _canon, _sign


def _orbit_boundaries():
    K = build_q6_complex()
    R, S, G = _group(K)
    edge_set = set()
    for g in G:
        for a, b in K.edges:
            edge_set.add(tuple(sorted((g[a], g[b]))))
    edges = tuple(sorted(edge_set))
    if len(edges) != 256:
        raise ArithmeticError(f"expected 256 orbit edges, got {len(edges)}")
    edge_index = {e: i for i, e in enumerate(edges)}

    face_set = set()
    for g in G:
        for face in K.faces:
            face_set.add(_canon(tuple(g[v] for v in face)))
    faces = tuple(sorted(face_set))
    if len(faces) != 384:
        raise ArithmeticError(f"expected 384 orbit square cells, got {len(faces)}")

    B1 = sp.zeros(64, len(edges))
    for j, (u, v) in enumerate(edges):
        B1[u, j] = -1
        B1[v, j] = 1

    B2 = sp.zeros(len(edges), len(faces))
    for j, face in enumerate(faces):
        for u, v in zip(face, face[1:] + face[:1]):
            key = (min(u, v), max(u, v))
            B2[edge_index[key], j] += 1 if u < v else -1

    if B1 * B2 != sp.zeros(64, len(faces)):
        raise ArithmeticError("B1*B2 != 0")
    return K, R, S, G, edges, B1, B2


def _edge_action(g, edges):
    edge_index = {e: i for i, e in enumerate(edges)}
    J = sp.zeros(len(edges), len(edges))
    for j, (u, v) in enumerate(edges):
        gu, gv = g[u], g[v]
        J[edge_index[(min(gu, gv), max(gu, gv))], j] = 1 if gu < gv else -1
    return J


def _d4_elements(R, S):
    identity = tuple(range(64))
    R2 = _compose(R, R)
    R3 = _compose(R, R2)
    powers = (identity, R, R2, R3)
    elements = powers + tuple(_compose(S, p) for p in powers)
    if len(set(elements)) != 8:
        raise ArithmeticError("the proposed D4 word list does not contain 8 elements")
    return elements


def run_audit():
    K, R, S, G, edges, B1, B2 = _orbit_boundaries()
    if len(G) != 8:
        raise ArithmeticError("D4 group order is not 8")

    # H1 = ker(B1) intersect ker(B2.T), computed exactly over QQ.
    constraints = B1.col_join(B2.T)
    harmonic_basis = sp.Matrix.hstack(*constraints.nullspace())
    if harmonic_basis.cols != 3:
        raise ArithmeticError(
            f"expected harmonic dimension 3, got {harmonic_basis.cols}"
        )
    if B1 * harmonic_basis != sp.zeros(B1.rows, 3):
        raise ArithmeticError("harmonic basis is not closed")
    if B2.T * harmonic_basis != sp.zeros(B2.cols, 3):
        raise ArithmeticError("harmonic basis is not coclosed")

    gram_inverse = (harmonic_basis.T * harmonic_basis).inv()
    elements = _d4_elements(R, S)
    if set(elements) != set(G):
        raise ArithmeticError("D4 word list differs from generated group")

    traces = []
    matrices = []
    for g in elements:
        J1 = _edge_action(g, edges)
        image = J1 * harmonic_basis
        coordinates = gram_inverse * harmonic_basis.T * image
        if harmonic_basis * coordinates != image:
            raise ArithmeticError("D4 does not preserve the harmonic subspace")
        matrices.append(coordinates)
        traces.append(int(sp.trace(coordinates)))

    # D4 = <R,S | R^4=S^2=1, SRS=R^-1>.
    # Element order: 1,R,R^2,R^3,S,SR,SR^2,SR^3.
    irreps = {
        "A1": (1, 1, 1),
        "A2": (1, -1, 1),
        "B1": (-1, 1, 1),
        "B2": (-1, -1, 1),
    }
    multiplicities = {}
    for name, (r, s, dimension) in irreps.items():
        character = [r**k for k in range(4)] + [s * r**k for k in range(4)]
        multiplicities[name] = sum(a * b for a, b in zip(traces, character)) // 8

    # The unique 2D irreducible representation E has trace 2cos(k*pi/2)
    # on R^k and trace zero on every reflection.
    e_character = [2, 0, -2, 0, 0, 0, 0, 0]
    multiplicities["E"] = sum(a * b for a, b in zip(traces, e_character)) // 8

    represented_dimension = sum(
        multiplicities[name] * (2 if name == "E" else 1)
        for name in multiplicities
    )
    if represented_dimension != 3 or any(m < 0 for m in multiplicities.values()):
        raise ArithmeticError(
            f"invalid D4 decomposition {multiplicities}, dimension={represented_dimension}"
        )

    # Check the defining relations on the computed 3x3 representation.
    rho_R, rho_R2, rho_R3 = matrices[1], matrices[2], matrices[3]
    rho_S = matrices[4]
    identity3 = sp.eye(3)
    if rho_R**4 != identity3 or rho_S**2 != identity3:
        raise ArithmeticError("D4 generator order relation failed")
    if rho_S * rho_R * rho_S != rho_R.inv():
        raise ArithmeticError("D4 conjugation relation failed")
    if any(not entry.is_Integer for matrix in (rho_R, rho_S) for entry in matrix):
        raise ArithmeticError("generator matrices are not integral in the computed basis")
    if rho_R != -identity3 or rho_S != identity3:
        raise ArithmeticError("unexpected harmonic D4 generator matrices")

    return {
        "audit": "M3_D4_HARMONIC_H1_REPRESENTATION",
        "arithmetic": "exact rational linear algebra",
        "complex": {
            "vertices": 64,
            "edges": len(edges),
            "square_2_cells": B2.cols,
            "rank_B1": B1.rank(),
            "rank_B2": B2.rank(),
            "B1B2_zero": True,
        },
        "harmonic_space": {
            "dimension": harmonic_basis.cols,
            "definition": "ker(B1) intersect ker(B2.T)",
            "closed_and_coclosed_exactly": True,
        },
        "D4": {
            "order": 8,
            "element_order": ["1", "R", "R^2", "R^3", "S", "SR", "SR^2", "SR^3"],
            "character": traces,
            "generator_matrices": {
                "R": [[int(x) for x in row] for row in rho_R.tolist()],
                "S": [[int(x) for x in row] for row in rho_S.tolist()],
            },
            "relations_exact": True,
        },
        "irreducible_decomposition": multiplicities,
        "dimension_check": represented_dimension,
        "interpretation": (
            "The three harmonic 1-cochains form the D4 module specified by "
            "the character and irreducible multiplicities above."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(run_audit(), indent=2, sort_keys=True))

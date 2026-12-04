"""Exact D4-equivariant edge Hodge audit on the full M3 orbit graph.

The 2-cells are distinct unoriented cyclic square boundaries in the D4
orbit of the original Q6 square faces. Different cyclic boundaries with
the same four vertices remain distinct labelled 2-cells.

All boundary ranks, spectra, nullspaces and character traces are computed
over exact SymPy integers/rationals.
"""
from __future__ import annotations

import json
from collections import Counter

import sympy as sp
from models.q6_topological_synchronization import build_q6_complex


def _r(v):
    b1, b2, b3, s1, s2, s3 = v
    return (b1, b2, b3 ^ b1 ^ b2, s2, 1 ^ s1, s3)


def _s(v):
    b1, b2, b3, s1, s2, s3 = v
    return (b1, b2, b3, 1 ^ s1, s2, s3)


def _compose(g, h):
    return tuple(g[h[i]] for i in range(64))


def _group(K):
    R = tuple(K.vertex_index[_r(v)] for v in K.vertices)
    S = tuple(K.vertex_index[_s(v)] for v in K.vertices)
    identity = tuple(range(64))
    group = {identity}
    todo = [identity]
    while todo:
        g = todo.pop()
        for generator in (R, S):
            for candidate in (_compose(generator, g), _compose(g, generator)):
                if candidate not in group:
                    group.add(candidate)
                    todo.append(candidate)
    if len(group) != 8:
        raise ArithmeticError(f"D4 order is {len(group)}, not 8")
    return R, S, tuple(sorted(group))


def _canon(cycle):
    cycle = tuple(cycle)
    forms = []
    for oriented in (cycle, tuple(reversed(cycle))):
        forms.extend(oriented[i:] + oriented[:i] for i in range(4))
    return min(forms)


def _sign(cycle, canonical):
    cycle = tuple(cycle)
    canonical = tuple(canonical)
    for i in range(4):
        if cycle[i:] + cycle[:i] == canonical:
            return 1
    reverse = tuple(reversed(canonical))
    for i in range(4):
        if cycle[i:] + cycle[:i] == reverse:
            return -1
    raise ArithmeticError("not the same unoriented cyclic cell")


def _spectrum_report(operator, spectral_data, maps):
    details = {}
    identity = sp.eye(operator.rows)
    for eigenvalue, multiplicity in sorted(spectral_data.items(), key=lambda item: int(item[0])):
        basis = sp.Matrix.hstack(
            *((operator - eigenvalue * identity).nullspace())
        )
        traces = []
        invariant = True
        gram_inverse = (basis.T * basis).inv()
        for _J0, J1, _J2 in maps:
            image = J1 * basis
            coefficients = gram_inverse * basis.T * image
            if basis * coefficients != image:
                invariant = False
            traces.append(int(sp.trace(coefficients)))
        details[str(eigenvalue)] = {
            "multiplicity": int(multiplicity),
            "D4_invariant": invariant,
            "character_traces_in_group_order": traces,
        }
    return details


def run_audit():
    K = build_q6_complex()
    _R, _S, group = _group(K)

    edge_set = set()
    for g in group:
        for a, b in K.edges:
            edge_set.add(tuple(sorted((g[a], g[b]))))
    edges = tuple(sorted(edge_set))
    edge_index = {edge: i for i, edge in enumerate(edges)}
    if len(edges) != 256:
        raise ArithmeticError(f"orbit graph has {len(edges)} edges")

    face_set = set()
    for g in group:
        for face in K.faces:
            face_set.add(_canon(tuple(g[v] for v in face)))
    faces = tuple(sorted(face_set))
    face_index = {face: i for i, face in enumerate(faces)}

    # Count distinct vertex sets separately from cyclic 2-cell labels.
    vertex_set_multiplicities = Counter(tuple(sorted(face)) for face in faces)

    B1 = sp.zeros(64, len(edges))
    for j, (u, v) in enumerate(edges):
        B1[u, j] = -1
        B1[v, j] = 1

    B2 = sp.zeros(len(edges), len(faces))
    for j, face in enumerate(faces):
        for u, v in zip(face, face[1:] + face[:1]):
            key = (min(u, v), max(u, v))
            if key not in edge_index:
                raise ArithmeticError("missing orbit edge")
            B2[edge_index[key], j] += 1 if u < v else -1

    if B1 * B2 != sp.zeros(64, len(faces)):
        raise ArithmeticError("B1 B2 is not zero")

    def edge_action(g):
        action = sp.zeros(len(edges), len(edges))
        for j, (u, v) in enumerate(edges):
            gu, gv = g[u], g[v]
            action[edge_index[(min(gu, gv), max(gu, gv))], j] = (
                1 if gu < gv else -1
            )
        return action

    def face_action(g):
        action = sp.zeros(len(faces), len(faces))
        for j, face in enumerate(faces):
            image = tuple(g[v] for v in face)
            target = _canon(image)
            action[face_index[target], j] = _sign(image, target)
        return action

    maps = []
    for g in group:
        J0 = sp.zeros(64)
        for i in range(64):
            J0[g[i], i] = 1
        J1 = edge_action(g)
        J2 = face_action(g)
        if J0 * B1 != B1 * J1 or J1 * B2 != B2 * J2:
            raise ArithmeticError("D4 action fails to be a chain map")
        maps.append((J0, J1, J2))

    # Hodge Laplacian and its coexact part.
    H1 = B1.T * B1 + B2 * B2.T
    Hco = B2 * B2.T
    rank_B1 = B1.rank()
    rank_B2 = B2.rank()
    beta1 = len(edges) - rank_B1 - rank_B2
    full_spectrum = H1.eigenvals()
    co_spectrum = Hco.eigenvals()

    full_positive = [
        {"eigenvalue": str(eigenvalue), "multiplicity": int(multiplicity)}
        for eigenvalue, multiplicity in sorted(
            full_spectrum.items(), key=lambda item: int(item[0])
        )
        if eigenvalue != 0
    ]
    co_positive = [
        {"eigenvalue": str(eigenvalue), "multiplicity": int(multiplicity)}
        for eigenvalue, multiplicity in sorted(
            co_spectrum.items(), key=lambda item: int(item[0])
        )
        if eigenvalue != 0
    ]

    full_details = _spectrum_report(H1, full_spectrum, maps)
    co_details = _spectrum_report(Hco, co_spectrum, maps)

    # Moore-Penrose trace on im(B2), excluding the three harmonic modes.
    coexact_inverse_trace = sum(
        (sp.Rational(multiplicity, eigenvalue)
         for eigenvalue, multiplicity in co_spectrum.items()
         if eigenvalue != 0),
        sp.Rational(0),
    )

    five_dimensional_positive = [
        {
            "eigenvalue": eigenvalue,
            "multiplicity": entry["multiplicity"],
            "character_traces": entry["character_traces_in_group_order"],
        }
        for eigenvalue, entry in co_details.items()
        if eigenvalue != "0" and entry["multiplicity"] == 5
    ]

    return {
        "audit": "M3_D4_ORBIT_EDGE_HODGE_EXACT",
        "arithmetic": "SymPy exact integer/rational",
        "counts": {
            "vertices": 64,
            "edges": len(edges),
            "labelled_square_2_cells": len(faces),
            "distinct_square_vertex_sets": len(vertex_set_multiplicities),
            "vertex_sets_with_multiple_cyclic_cells": sum(
                multiplicity > 1 for multiplicity in vertex_set_multiplicities.values()
            ),
            "max_cyclic_cells_per_vertex_set": max(vertex_set_multiplicities.values()),
        },
        "boundary": {
            "B1_shape": [64, len(edges)],
            "B2_shape": [len(edges), len(faces)],
            "rank_B1": rank_B1,
            "rank_B2": rank_B2,
            "B1B2_zero": True,
            "beta1": beta1,
            "harmonic_edge_dimension": beta1,
        },
        "edge_hodge": {
            "definition": "B1.T*B1 + B2*B2.T",
            "positive_spectrum": full_positive,
            "zero_multiplicity": int(full_spectrum.get(0, 0)),
            "eigenspaces": full_details,
        },
        "coexact_hodge": {
            "definition": "B2*B2.T",
            "positive_spectrum": co_positive,
            "zero_multiplicity": int(co_spectrum.get(0, 0)),
            "gauge_zero_modes": rank_B1,
            "harmonic_zero_modes": beta1,
            "positive_subspace_inverse_trace": str(coexact_inverse_trace),
            "positive_subspace_inverse_trace_float": float(coexact_inverse_trace),
            "eigenspaces": co_details,
        },
        "D4": {
            "order": len(group),
            "all_eight_signed_chain_maps_exact": True,
        },
        "five_dimensional_positive_eigenspaces": five_dimensional_positive,
        "interpretation": {
            "transverse_space": "ker(B1)",
            "transverse_decomposition": "im(B2) orthogonal direct-sum harmonic H1",
            "warning": (
                "B2*B2.T is singular on the full transverse space because "
                "beta1=3. Its inverse trace is finite only after restricting "
                "to the coexact subspace im(B2), excluding harmonic modes."
            ),
        },
    }


if __name__ == "__main__":
    print(json.dumps(run_audit(), indent=2, sort_keys=True))

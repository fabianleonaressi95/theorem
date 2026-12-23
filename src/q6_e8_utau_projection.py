"""Exact Q6 -> E8 -> U_tau cut projection over Q(tau).

The source E8/H3 intertwiner is the exact audit from the II_{9,1}
parabolic branch. Projection coefficients are computed in Q(tau);
only the final unit-sphere normalization is floating point.
"""
from __future__ import annotations

from collections import defaultdict
from itertools import product
from typing import Any

import numpy as np
import sympy as sp

from scripts.audit_e8_h3_e10_intertwiner import (
    TAU, e10_gram, d6_root_basis, reduce_q, run_audit,
)

E8_NODES = [0, 1, 2, 3, 4, 5, 8, 9]


def _exact_matrices() -> tuple[sp.Matrix, sp.Matrix, sp.Matrix]:
    audit = run_audit()
    if not audit["all_exact_checks_pass"]:
        raise ArithmeticError("the upstream exact E8/H3 intertwiner audit failed")
    S = e10_gram()
    inclusion = sp.eye(10)[:, E8_NODES]
    # The audit serializes the three basis columns as three row-lists.
    U = sp.Matrix(audit["E10_coordinates_of_H3_three_space_basis"]).T.applyfunc(
        lambda x: reduce_q(sp.sympify(x))
    )
    T = sp.Matrix(audit["isometric_D6_to_E8_intertwiner"]).applyfunc(
        lambda x: reduce_q(sp.sympify(x))
    )
    G = reduce_q(1) * (U.T * S * U)
    if reduce_q(G.det()) == 0:
        raise ArithmeticError("U_tau Gram matrix is singular")
    return U, T, inclusion


def _key(vector: sp.Matrix, signed: bool) -> tuple[str, ...]:
    entries = [reduce_q(x) for x in vector]
    pivot = next((x for x in entries if x != 0), None)
    if pivot is None:
        raise ValueError("zero projected vector")
    if signed:
        # Evaluate the algebraic sign in the distinguished positive embedding.
        phi = (1 + sp.sqrt(5)) / 2
        real_pivot = float(sp.N(pivot.subs(TAU, phi)))
        if real_pivot == 0:
            raise ArithmeticError("failed to choose a projective pivot")
        scale = -pivot if real_pivot < 0 else pivot
        return tuple(str(reduce_q(x / scale)) for x in entries)
    return tuple(str(reduce_q(x / pivot)) for x in entries)


def exact_q6_utau_projection() -> dict[str, Any]:
    """Return exact Q(tau) projection data and 64 normalized S2 rays."""
    U, T, inclusion = _exact_matrices()
    S = e10_gram()
    D = d6_root_basis()
    Dinv = D.inv()
    G = (U.T * S * U).applyfunc(reduce_q)
    Ginv = G.inv().applyfunc(reduce_q)

    corners = list(product((-1, 1), repeat=6))
    exact_coords: list[sp.Matrix] = []
    for corner in corners:
        v = sp.Matrix(corner)
        d6_coeff = Dinv * v
        x = inclusion * T * d6_coeff
        c = (Ginv * U.T * S * x).applyfunc(reduce_q)
        exact_coords.append(c)

    positive_groups: dict[tuple[str, ...], list[int]] = defaultdict(list)
    projective_groups: dict[tuple[str, ...], list[int]] = defaultdict(list)
    for i, c in enumerate(exact_coords):
        positive_groups[_key(c, signed=True)].append(i)
        projective_groups[_key(c, signed=False)].append(i)

    if len(positive_groups) != 32 or sorted(map(len, positive_groups.values())) != [2] * 32:
        raise AssertionError("expected 32 positive rays with exactly two Q6 preimages")
    if len(projective_groups) != 16 or sorted(map(len, projective_groups.values())) != [4] * 16:
        raise AssertionError("expected 16 projective lines with four Q6 preimages")

    # Cholesky maps the exact U_tau Gram metric to ordinary Euclidean R^3.
    phi = (1 + sp.sqrt(5)) / 2
    Gnum = np.array(G.subs(TAU, phi).evalf(30).tolist(), dtype=float)
    C = np.linalg.cholesky(Gnum).T
    directions = np.empty((64, 3), dtype=float)
    for i, c in enumerate(exact_coords):
        raw = C @ np.array(c.subs(TAU, phi).evalf(30), dtype=float).reshape(3)
        directions[i] = raw / np.linalg.norm(raw)

    fiber_labels = np.zeros(64, dtype=int)
    pair_records = []
    for group in positive_groups.values():
        a, b = sorted(group)
        fiber_labels[b] = 1
        pair_records.append((a, b, sum(x != y for x, y in zip(corners[a], corners[b]))))
    pair_records.sort()

    hamming_counts: dict[int, int] = defaultdict(int)
    for _, _, distance in pair_records:
        hamming_counts[distance] += 1
    if dict(hamming_counts) != {1: 12, 3: 20}:
        raise AssertionError(f"unexpected collision-pair Hamming spectrum: {dict(hamming_counts)}")

    return {
        "directions": directions,
        "fiber_labels": fiber_labels,
        "corners": corners,
        "exact_projection_coordinates": exact_coords,
        "positive_ray_pairs": pair_records,
        "positive_ray_count": len(positive_groups),
        "projective_line_count": len(projective_groups),
        "projective_fiber_multiplicities": sorted(map(len, projective_groups.values())),
        "pair_hamming_counts": dict(hamming_counts),
        "U_tau_gram": G,
    }

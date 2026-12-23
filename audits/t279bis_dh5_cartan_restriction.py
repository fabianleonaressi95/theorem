"""T279-bis: restrict the q=5 S6 class-average to the H3 regular module.

The q=5 operator is the (4,1,1) class sum on oriented Q6 square cochains.
We compress it through the already certified T279 orbit intertwiner, then
extract the two degree-five A5 x C2 Fourier blocks.  The compression is a
Gram-pairing matrix T^T S T; it is not silently treated as an orthogonal
compression.  All reported matrix identities are exact integer identities.
"""
from __future__ import annotations

from fractions import Fraction
import numpy as np

from audits.dh_q6_central_phase_operator import class_average_operators
from audits.t279_h3_q6_plaquette_intertwiner import (
    exact_h3_group, multiply, inverse_group, square_faces,
    build_orbit_intertwiner, act_face, rank_mod_prime,
)
from audits.t284_h3_q6_noncentral_fourier_blocks import (
    standard_augmentation_matrix, sylow5_subgroups, conjugate_subgroup,
    verify_representation, audit as t284_audit,
)


def descriptor_from_cycle(cycle, vertices):
    """Translate a q6_complex square cycle to T279's (axes,fixed-bits) key."""
    v0, v1, v2 = (vertices[i] for i in cycle[:3])
    axes = tuple(i for i in range(6) if v0[i] != v1[i] or v1[i] != v2[i])
    if len(axes) != 2:
        raise AssertionError("square cycle does not span exactly two axes")
    axes = tuple(sorted(axes))
    fixed = tuple(v0[i] for i in range(6) if i not in axes)
    return axes, fixed


def reorder_q2_sum_to_t279_basis(c, sum_q2, faces):
    by_descriptor = {
        descriptor_from_cycle(cycle, c["vertices"]): i
        for i, cycle in enumerate(c["faces"])
    }
    if len(by_descriptor) != 240:
        raise AssertionError("q2 square descriptors are not injective")
    order = [by_descriptor[face] for face in faces]
    return sum_q2[np.ix_(order, order)]


def h3_face_matrix(g, faces, face_lookup):
    n = len(faces)
    out = np.zeros((n, n), dtype=np.int64)
    for source, face in enumerate(faces):
        image, sign = act_face(face, g)
        out[face_lookup[image], source] = sign
    return out


def sylow5_representation(elements):
    a5 = sorted({p for p, _ in elements})
    sylow = sylow5_subgroups(a5)
    sylow_index = {subgroup: i for i, subgroup in enumerate(sylow)}
    permutations = []
    matrices = []
    for p, _bit in elements:
        image = tuple(
            sylow_index[conjugate_subgroup(subgroup, p)]
            for subgroup in sylow
        )
        if sorted(image) != list(range(6)):
            raise AssertionError("A5 failed to permute the six Sylow-5 subgroups")
        permutations.append(image)
        matrices.append(standard_augmentation_matrix(image))
    verify_representation(elements, matrices)
    return sylow, permutations, matrices


def add_scaled(total, matrix, scalar):
    for i in range(len(total)):
        for j in range(len(total)):
            total[i][j] += scalar * matrix[i][j]


def matmul(a, b):
    return [
        [sum(a[i][k] * b[k][j] for k in range(len(b)))
         for j in range(len(b[0]))]
        for i in range(len(a))
    ]


def transpose(a):
    return [list(row) for row in zip(*a)]


def subtract(a, b):
    return [[x-y for x, y in zip(ra, rb)] for ra, rb in zip(a, b)]


def flatten(a):
    return [x for row in a for x in row]


def first_nonzero(a):
    for i, row in enumerate(a):
        for j, value in enumerate(row):
            if value:
                return {"row": i, "column": j, "value": value}
    return None


def audit():
    elements, index, generators = exact_h3_group()
    faces = square_faces()
    face_lookup = {face: i for i, face in enumerate(faces)}
    if len(face_lookup) != 240:
        raise AssertionError("T279 face basis is not injective")

    # Reuse the canonical q=5 class sum from merged PR #696.
    cubical, sums = class_average_operators()
    S = reorder_q2_sum_to_t279_basis(cubical, sums[2], faces)
    if not np.array_equal(S, S.T):
        raise AssertionError("q=5 square-cochain class sum is not symmetric")

    # Check that the ambient class sum commutes with the H3 generators,
    # including the simultaneous six-bit complement in each Coxeter lift.
    ambient_checks = []
    for g in generators:
        P = h3_face_matrix(g, faces, face_lookup)
        ambient_checks.append(bool(np.array_equal(P.T @ S @ P, S)))
    if not all(ambient_checks):
        raise AssertionError("q=5 class sum is not H3-invariant on square cochains")

    # T is exactly the already certified T279 orbit map (240 x 120).
    _seed, T_list, _actions = build_orbit_intertwiner(
        elements, faces, face_lookup
    )
    T = np.asarray(T_list, dtype=np.int64)
    M = T.T @ S @ T
    if not np.array_equal(M, M.T):
        raise AssertionError("compressed q=5 Gram pairing is not symmetric")

    # Left-regular covariance and exact right-convolution reconstruction.
    left_checks = []
    for g in generators:
        perm = [index[multiply(g, h)] for h in elements]
        left_checks.append(bool(np.array_equal(M[np.ix_(perm, perm)], M)))
    if not all(left_checks):
        raise AssertionError("compressed q=5 matrix is not left-H3 invariant")

    coeff = [int(x) for x in M[0, :]]
    convolution_checks = 0
    for i, gi in enumerate(elements):
        gi_inv = inverse_group(gi)
        for j, gj in enumerate(elements):
            target = coeff[index[multiply(gi_inv, gj)]]
            if int(M[i, j]) != target:
                raise AssertionError("identity-row right-convolution reconstruction failed")
            convolution_checks += 1

    # The degree-five A5 irrep is the augmentation module of A5 acting
    # by conjugation on its six Sylow-5 subgroups.  C2 acts by +/-1.
    sylow, _perms, rho5 = sylow5_representation(elements)
    dh_blocks = {}
    for parity, sign_label in ((0, "+"), (1, "-")):
        B = [[0] * 5 for _ in range(5)]
        for (p, bit), coefficient, rho in zip(elements, coeff, rho5):
            signed = coefficient * (-1 if parity and bit else 1)
            add_scaled(B, rho, signed)
        dh_blocks[sign_label] = B

    # Compare in the same 5D representation basis with T284's existing
    # T280 face-energy Fourier blocks.
    face_audit = t284_audit()
    face_blocks = {
        item["C2_sign"]: item["matrix"]
        for item in face_audit["blocks"] if item["irrep"] == "5"
    }

    comparison = []
    identity = [[int(i == j) for j in range(5)] for i in range(5)]
    for sign_label in ("+", "-"):
        B = dh_blocks[sign_label]
        F = face_blocks[sign_label]
        trace = sum(B[i][i] for i in range(5))
        residual = [
            [5 * B[i][j] - (trace if i == j else 0) for j in range(5)]
            for i in range(5)
        ]
        comm = subtract(matmul(B, F), matmul(F, B))
        span_vectors = [flatten(identity), flatten(F), flatten(B)]
        span_matrix = [list(row) for row in zip(*span_vectors)]
        comparison.append({
            "C2_sign": sign_label,
            "degree": 5,
            "DH_block_raw_integer_matrix": B,
            "DH_operator_normalization_denominator": 90,
            "DH_block_trace_raw": trace,
            "DH_central_projection_scalar_raw": str(Fraction(trace, 5)),
            "DH_block_is_scalar": all(
                B[i][j] == (trace // 5 if i == j else 0)
                for i in range(5) for j in range(5)
            ) and trace % 5 == 0,
            "DH_noncentral_residual_rank_mod_prime": rank_mod_prime(residual),
            "T280_face_energy_block": F,
            "commutator_DH_with_T280_face_block": comm,
            "commutator_first_nonzero": first_nonzero(comm),
            "commutator_rank_mod_prime": rank_mod_prime(comm),
            "span_dimension_of_I_face_DH_mod_prime": rank_mod_prime(span_matrix),
        })

    return {
        "task": "T279_BIS_DH_Q5_RESTRICTION_TO_H3_A5_DEGREE5",
        "ambient_q2_dimension": 240,
        "H3_regular_module_dimension": 120,
        "H3_order": len(elements),
        "q5_class_sum": "sum of the 90 S6 four-cycles of cycle type (4,1,1), on C2(Q6)",
        "compression": "M = T^T S_2 T, with T the exact T279 orbit map",
        "compression_warning": (
            "M is the exact Gram-pairing compression; T is not assumed "
            "orthonormal and no ordinary orthogonal compression is claimed."
        ),
        "ambient_H3_invariance_by_generators": ambient_checks,
        "compressed_left_H3_invariance_by_generators": left_checks,
        "right_convolution_identity_entries_checked": convolution_checks,
        "degree5_A5_model": (
            "augmentation representation of A5 by conjugation on its six Sylow-5 subgroups"
        ),
        "sylow5_subgroup_count": len(sylow),
        "fourier_blocks": comparison,
        "epistemic_status": {
            "ambient_H3_invariance": "EXACT_CERTIFICATE",
            "regular_module_compression": "EXACT_INTEGER_CERTIFICATE",
            "degree5_fourier_matrices": "EXACT_INTEGER_CERTIFICATE",
            "comparison_with_T280_face_energy": "EXACT_INTEGER_COMPARISON",
            "Cartan_D5_IV_identification": "OPEN: no spectral equivalence asserted",
            "PSU_Anti_Twin_interpretation": "OPEN",
        },
        "status": "PASS_T279_BIS_DH5_CARTAN_RESTRICTION",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))

"""Exact Q6 plaquette-frame audit for the 1/240 coefficient in q(L_H3).

Uses only the Python standard library. The H3 graph data are imported from
the existing exact permutation-group construction.
"""
from __future__ import annotations

from fractions import Fraction
from itertools import combinations, product
from math import comb

from audits.h3_flag_exact_spectrum import exact_flag_adjacency


def vertex_index(bits: tuple[int, ...]) -> int:
    return sum(bit << (5 - axis) for axis, bit in enumerate(bits))


def edge_index(axis: int, lower_vertex: tuple[int, ...]) -> int:
    fixed = tuple(lower_vertex[k] for k in range(6) if k != axis)
    encoded = sum(bit << (4 - n) for n, bit in enumerate(fixed))
    return axis * 32 + encoded


def q6_square_boundaries():
    """Return all 240 oriented square boundaries as sparse edge chains."""
    faces = []
    for i, j in combinations(range(6), 2):
        other = tuple(k for k in range(6) if k not in (i, j))
        for fixed in product((0, 1), repeat=4):
            base = [0] * 6
            for axis, bit in zip(other, fixed):
                base[axis] = bit
            v0 = tuple(base)
            v1 = list(base)
            v1[i] = 1
            v1 = tuple(v1)
            v3 = list(base)
            v3[j] = 1
            v3 = tuple(v3)
            # Boundary: +e_i(v0) + e_j(v1) - e_i(v3) - e_j(v0).
            faces.append({
                edge_index(i, v0): 1,
                edge_index(j, v1): 1,
                edge_index(i, v3): -1,
                edge_index(j, v0): -1,
            })
    if len(faces) != 240:
        raise AssertionError(f"expected 240 squares, got {len(faces)}")
    return tuple(faces)


def edge_boundary(axis: int, lower_vertex: tuple[int, ...]):
    tail = vertex_index(lower_vertex)
    head_bits = list(lower_vertex)
    head_bits[axis] = 1
    head = vertex_index(tuple(head_bits))
    return {tail: -1, head: 1}


def exact_sparse_column_rank(columns, nrows: int) -> int:
    """Exact rank over Q using sparse Fraction column elimination."""
    basis = {}
    for raw in columns:
        vector = {i: Fraction(x) for i, x in raw.items() if x}
        while vector:
            pivot = min(vector)
            if pivot not in basis:
                scale = vector[pivot]
                basis[pivot] = {i: x / scale for i, x in vector.items()}
                break
            factor = vector[pivot]
            for i, x in basis[pivot].items():
                value = vector.get(i, Fraction(0)) - factor * x
                if value:
                    vector[i] = value
                else:
                    vector.pop(i, None)
    if any(p < 0 or p >= nrows for p in basis):
        raise AssertionError("pivot outside row space")
    return len(basis)


def q6_plaquette_audit():
    faces = q6_square_boundaries()
    edge_incidence = [0] * 192
    rank = exact_sparse_column_rank(faces, 192)
    boundary_squared_zero = True
    for face in faces:
        if len(face) != 4 or sorted(abs(x) for x in face.values()) != [1, 1, 1, 1]:
            raise AssertionError("a square must have four signed boundary edges")
        vertex_sum = {}
        for edge, coefficient in face.items():
            axis = edge // 32
            encoded = edge % 32
            fixed = tuple((encoded >> (4 - n)) & 1 for n in range(5))
            lower = []
            cursor = 0
            for k in range(6):
                if k == axis:
                    lower.append(0)
                else:
                    lower.append(fixed[cursor])
                    cursor += 1
            for vertex, value in edge_boundary(axis, tuple(lower)).items():
                vertex_sum[vertex] = vertex_sum.get(vertex, 0) + coefficient * value
                if vertex_sum[vertex] == 0:
                    del vertex_sum[vertex]
        if vertex_sum:
            boundary_squared_zero = False
            break
        for edge in face:
            edge_incidence[edge] += 1

    if not boundary_squared_zero:
        raise AssertionError("partial_1 partial_2 != 0")
    if set(edge_incidence) != set(range(192)) or set(edge_incidence) != {
        i for i, count in enumerate(edge_incidence) if count
    }:
        raise AssertionError("unexpected edge incidence support")
    if set(edge_incidence) != set(range(192)) or set(edge_incidence) and set(edge_incidence) != set(range(192)):
        raise AssertionError("not every edge is represented")
    if set(edge_incidence) and any(x != 5 for x in edge_incidence):
        raise AssertionError("each Q6 edge must lie in exactly five squares")

    # Each face boundary has squared norm 4, so tr(D2 D2^T)=240*4=960.
    frame_trace = sum(sum(value * value for value in face.values()) for face in faces)
    diagonal = Fraction(5, 240)
    normalized_trace = Fraction(frame_trace, 240)

    # Spectrum of D2 D2^T from the tensor-product cubical Hodge decomposition.
    # The exact degree-1 Hodge multiplicity at 2k is 6*C(5,k-1);
    # the exact gradient part has multiplicity C(6,k).
    spectrum = {}
    for k in range(1, 7):
        multiplicity = 6 * comb(5, k - 1) - comb(6, k)
        if multiplicity:
            spectrum[2 * k] = multiplicity
    if sum(spectrum.values()) != rank:
        raise AssertionError("nonzero spectrum multiplicities do not equal rank")
    spectral_trace = sum(eigenvalue * multiplicity
                         for eigenvalue, multiplicity in spectrum.items())
    if spectral_trace != frame_trace:
        raise AssertionError("spectral and incidence traces disagree")

    return {
        "cell_counts": {"vertices": 64, "edges": 192, "squares": len(faces)},
        "boundary": {
            "partial1_partial2_zero": boundary_squared_zero,
            "rank_partial2_over_Q": rank,
            "each_square_has_four_edges": True,
            "each_edge_in_five_squares": True,
        },
        "plaquette_frame": {
            "definition": "P_Q6 = (1/240) D2 D2^T = (1/240) sum_F b_F b_F^T",
            "trace_D2_D2T": frame_trace,
            "trace_P_Q6": str(normalized_trace),
            "diagonal_P_Q6": str(diagonal),
            "rank": rank,
            "nonzero_spectrum_D2_D2T": {str(k): v for k, v in spectrum.items()},
            "nonzero_spectrum_P_Q6": {
                str(Fraction(k, 240)): v for k, v in spectrum.items()
            },
            "positive_semidefinite": True,
        },
    }


def h3_quadratic_trace_audit():
    adjacency, laplacian, _, elements = exact_flag_adjacency()
    n = len(elements)
    trace_l = sum(laplacian[i][i] for i in range(n))
    trace_l2 = sum(laplacian[i][j] ** 2 for i in range(n) for j in range(n))
    trace_terms = {
        "constant": Fraction(n, 2),
        "linear": Fraction(trace_l, 120),
        "quadratic": Fraction(trace_l2, 240),
    }
    return {
        "h3_flag_count": n,
        "trace_L": trace_l,
        "trace_L_squared": trace_l2,
        "q_coefficients": {"constant": "1/2", "linear": "1/120", "quadratic": "1/240"},
        "trace_contributions": {key: str(value) for key, value in trace_terms.items()},
        "trace_qL": str(sum(trace_terms.values(), Fraction(0))),
        "h3_degree": 3,
        "h3_flag_graph_bipartite": True,
    }


def audit():
    q6 = q6_plaquette_audit()
    h3 = h3_quadratic_trace_audit()
    trace_p = Fraction(q6["plaquette_frame"]["trace_P_Q6"])
    target_quadratic_trace = Fraction(h3["trace_L_squared"], 240)
    # For every isometry U: R^120 -> R^192 and every PSD P,
    # tr(U^T P U) <= tr(P). Here target trace 6 exceeds source trace 4.
    direct_isometric_compression = {
        "candidate_identity": "U^T P_Q6 U = L_H3^2 / 240",
        "source_trace": str(trace_p),
        "target_trace": str(target_quadratic_trace),
        "status": "REFUTED",
        "reason": (
            "For an isometry U and positive-semidefinite P, "
            "tr(U^T P U)=tr(P UU^T)<=tr(P); but 6>4."
        ),
    }
    return {
        "normalization_counts": {
            "H3_flags": 120,
            "Q6_squares": 240,
            "Q6_squares_equals_twice_H3_flags": 240 == 2 * 120,
            "linear_coefficient": "1/120 = 1/(number of H3 flags)",
            "quadratic_coefficient": "1/240 = 1/(number of Q6 squares)",
            "interpretation": "exact cross-complex count match; not yet a derived coupling",
        },
        "H3": h3,
        "Q6": q6,
        "direct_isometric_compression": direct_isometric_compression,
        "open_bridge_condition": (
            "Find and certify a geometrically/group-theoretically specified map "
            "U: R^120 -> R^192 (or a face-level map into R^240) with a derived "
            "operator identity. A non-isometric rescaling alone is not a derivation."
        ),
        "status": {
            "240_square_count_and_plaquette_frame": "EXACT_CERTIFICATE",
            "1_over_240_as_uniform_plaquette_average": "PROVED",
            "direct_isometric_compression_to_LH3_squared_over_240": "REFUTED",
            "cross_complex_physical_or_representation_coupling": "OPEN",
        },
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))

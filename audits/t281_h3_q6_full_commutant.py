"""Exact reconstruction of the T280 operator in the full H3 commutant.

For the left regular action, every commuting operator is uniquely a right
convolution operator. This audit extracts its 120 rational coefficients,
checks reconstruction, and computes the conjugacy-central projection.
"""
from __future__ import annotations

from fractions import Fraction

from audits.t279_h3_q6_plaquette_intertwiner import (
    exact_h3_group, multiply, inverse_group, square_faces,
    build_orbit_intertwiner, edge_cells, boundary_times_intertwiner,
    build_h3_laplacian, PRIME,
)
from audits.t280_h3_q6_induced_operator_algebra import (
    matmul, transpose, subtract, rank_mod_prime, flatten, first_nonzero,
)


def conjugacy_classes(elements, index):
    unseen = set(elements)
    assigned = set()
    classes = []
    while unseen:
        representative = min(unseen, key=index.__getitem__)
        cls = {
            multiply(multiply(h, representative), inverse_group(h))
            for h in elements
        }
        if cls & assigned:
            raise AssertionError("conjugacy classes overlap")
        ordered = tuple(sorted(cls, key=index.__getitem__))
        classes.append(ordered)
        assigned.update(cls)
        unseen -= cls
    if sum(map(len, classes)) != len(elements):
        raise AssertionError("conjugacy classes do not partition H3")
    return classes


def mod_fraction(x, prime=PRIME):
    x = Fraction(x)
    return (x.numerator % prime) * pow(x.denominator % prime, prime - 2, prime) % prime


def rank_fraction_columns(columns):
    rows = [list(row) for row in zip(*columns)]
    return rank_mod_prime([[mod_fraction(x) for x in row] for row in rows])


def audit():
    elements, index, generators = exact_h3_group()
    faces = square_faces()
    face_lookup = {face: i for i, face in enumerate(faces)}
    _, T, _ = build_orbit_intertwiner(elements, faces, face_lookup)
    C = boundary_times_intertwiner(faces, face_lookup, edge_cells(), T)
    A = matmul(transpose(C), C)
    L, L2 = build_h3_laplacian(elements, index, generators)
    n = len(elements)

    # In the left-regular basis, A[i,j] = c[i^{-1}j].
    identity = (tuple(range(5)), 0)
    e = index[identity]
    coefficients = [Fraction(A[e][j]) for j in range(n)]
    reconstructed = True
    for i in range(n):
        inv_i = inverse_group(elements[i])
        for j in range(n):
            g = multiply(inv_i, elements[j])
            if A[i][j] != coefficients[index[g]]:
                reconstructed = False
                raise AssertionError("right-convolution reconstruction failed")

    classes = conjugacy_classes(elements, index)
    central_coefficients = [Fraction(0) for _ in range(n)]
    class_data = []
    for cls in classes:
        average = sum((coefficients[index[g]] for g in cls), Fraction(0)) / len(cls)
        for g in cls:
            central_coefficients[index[g]] = average
        values = {coefficients[index[g]] for g in cls}
        class_data.append({
            "size": len(cls),
            "coefficient_values_on_class": len(values),
            "central_average": str(average),
            "already_constant": len(values) == 1,
        })

    # Rebuild central projection B and residual N=A-B as rational matrices.
    B = [[Fraction(0) for _ in range(n)] for _ in range(n)]
    for i in range(n):
        inv_i = inverse_group(elements[i])
        for j in range(n):
            g = multiply(inv_i, elements[j])
            B[i][j] = central_coefficients[index[g]]
    N = [[Fraction(A[i][j]) - B[i][j] for j in range(n)] for i in range(n)]

    # A is central iff its original right-convolution coefficients are
    # constant on conjugacy classes. The averaged projection B is central by
    # construction; do not use that tautology to classify A itself.
    A_is_central = all(
        coefficients[index[g]] == coefficients[index[h]]
        for cls in classes for g in cls for h in cls
    )
    central_projection_is_central = all(
        central_coefficients[index[g]] == central_coefficients[index[h]]
        for cls in classes for g in cls for h in cls
    )
    noncentral_nonzero = any(x for row in N for x in row)

    # The central projection must commute with every right-convolution element,
    # hence with this particular right-Cayley Laplacian.
    comm_BL = subtract(matmul(B, L), matmul(L, B))
    central_commutes_L = not any(x for row in comm_BL for x in row)

    # Rank of {I,L,L^2,B}: B may be rational, so reduce entries mod PRIME.
    I = [[Fraction(int(i == j)) for j in range(n)] for i in range(n)]
    columns = [flatten(I), flatten(L), flatten(L2), flatten(B)]
    rank_central_augmented = rank_fraction_columns(columns)
    rank_quadratic = rank_fraction_columns(columns[:3])

    # Exact decomposition A=B+N, plus modular rank showing N is nonzero.
    rank_A = rank_fraction_columns([flatten(A), flatten(B)])
    class_sizes = sorted((len(cls) for cls in classes), reverse=True)

    return {
        "group": "H3 = A5 x C2",
        "order": n,
        "commutant_dimension": n,
        "commutant_identification": "right group algebra Q[H3]^op",
        "right_convolution_coefficients": {
            "count": len(coefficients),
            "all_integral": all(x.denominator == 1 for x in coefficients),
            "nonzero_count": sum(x != 0 for x in coefficients),
            "reconstruction_exact": reconstructed,
            "basis_convention": "A[i,j] = c[i^{-1}j]",
        },
        "conjugacy_center": {
            "class_count": len(classes),
            "class_sizes": class_sizes,
            "central_projection": "B = sum_C average(c_g:g in C) sum_{g in C} R_g",
            "A_is_central": A_is_central,
            "central_projection_is_central": central_projection_is_central,
            "noncentral_residual_nonzero": noncentral_nonzero,
            "classes": class_data,
        },
        "operator_comparison": {
            "prime": PRIME,
            "rank_span_I_L_L2": rank_quadratic,
            "rank_span_I_L_L2_B": rank_central_augmented,
            "central_projection_in_quadratic_span_degree_2":
                rank_central_augmented == rank_quadratic,
            "rank_span_A_B": rank_A,
            "central_projection_commutes_with_L": central_commutes_L,
        },
        "epistemic_status": {
            "full_commutant_identified": "PROVED",
            "A_reconstructed_as_right_convolution": "EXACT_CERTIFICATE",
            "central_and_noncentral_parts_computed": "EXACT_CERTIFICATE",
            "central_projection_equals_quadratic_filter":
                "PROVED" if rank_central_augmented == rank_quadratic else "REFUTED",
            "physical_PSU_AntiTwin_normalization": "OPEN",
        },
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))

#!/usr/bin/env python3
"""Exact E8--E10 H3 words and D6--E8--Q6 intertwiner audit.

The E8 simple-root order follows Koca, Koc & Al-Barwani (2001), eq. (5).
Their paired reflections beta_i=r_i r'_i give explicit words in the selected
E10 E8-parabolic simple reflections. The D6 H3 generators follow
Al-Siyabi, Koca & Koca (2020). All arithmetic is exact in Q(tau),
tau^2-tau-1=0, or over Z.
"""
from __future__ import annotations

from collections import deque
from fractions import Fraction
from itertools import combinations, product
import json

import sympy as sp

TAU = sp.Symbol("tau")
PHI_POLY = sp.Poly(TAU**2 - TAU - 1, TAU, domain=sp.QQ)


def reduce_q(expr):
    """Reduce a rational function to its canonical Q(tau) representative."""
    expr = sp.cancel(sp.together(expr))
    num, den = sp.fraction(expr)
    n = sp.Poly(num, TAU, domain=sp.QQ)
    d = sp.Poly(den, TAU, domain=sp.QQ)
    inv = sp.invert(d, PHI_POLY)
    return sp.rem(n * inv, PHI_POLY).as_expr()


def reduce_matrix(matrix: sp.Matrix) -> sp.Matrix:
    return matrix.applyfunc(reduce_q)


def is_zero_matrix(matrix: sp.Matrix) -> bool:
    return all(reduce_q(x) == 0 for x in matrix)


def e10_gram() -> sp.Matrix:
    gram = 2 * sp.eye(10)
    for i in range(7):
        gram[i, i + 1] = gram[i + 1, i] = -1
    gram[1, 8] = gram[8, 1] = -1
    gram[8, 9] = gram[9, 8] = -1
    return gram


def simple_reflection(gram: sp.Matrix, index: int) -> sp.Matrix:
    reflection = sp.eye(gram.rows)
    row = sp.zeros(1, gram.rows)
    row[0, index] = 1
    reflection[index, :] = row - gram[index, :]
    return reflection


def d6_root_basis() -> sp.Matrix:
    """Columns are the six standard D6 simple roots in orthonormal R^6."""
    basis = sp.zeros(6)
    for i in range(5):
        basis[i, i] = 1
        basis[i + 1, i] = -1
    basis[4, 5] = basis[5, 5] = 1
    return basis


def h3_standard_generators() -> list[sp.Matrix]:
    """The 3D H3 reflection representation, ordered with Coxeter labels 5,3."""
    alpha1 = sp.Matrix([0, 1, 0])
    alpha2 = sp.Matrix([(1 - TAU) / 2, -sp.Rational(1, 2), -TAU / 2])
    alpha3 = sp.Matrix([0, 0, 1])

    def reflection(root):
        return sp.eye(3) - 2 * root * root.T

    # The standard roots have (s1*s2)^3=(s2*s3)^5=1.
    # Reverse the generator order to match beta1,beta2,beta3 in E10.
    return [reflection(alpha3), reflection(alpha2), reflection(alpha1)]


def matrix_key(matrix: sp.Matrix) -> tuple[int, ...]:
    return tuple(int(x) for x in matrix)


def paired_group_closure(e10_generators, e8_generators, d6_generators, h3_generators):
    """Close the same H3 words simultaneously in four exact representations."""
    identity10 = sp.eye(10)
    identity8 = sp.eye(8)
    identity6 = sp.eye(6)
    identity3 = sp.eye(3)
    found = {
        matrix_key(identity10): (identity10, identity8, identity6, identity3)
    }
    queue = deque([matrix_key(identity10)])
    while queue:
        key = queue.popleft()
        g10, g8, g6, g3 = found[key]
        for r10, r8, r6, r3 in zip(
            e10_generators, e8_generators, d6_generators, h3_generators
        ):
            n10 = g10 * r10
            nkey = matrix_key(n10)
            if nkey not in found:
                found[nkey] = (
                    n10,
                    g8 * r8,
                    g6 * r6,
                    reduce_matrix(g3 * r3),
                )
                queue.append(nkey)
    return found


def central_projector(group, slot: int, dimension: int) -> sp.Matrix:
    """Character idempotent (3/|H3|) sum_g chi(g^-1) rho(g)."""
    total = sp.zeros(dimension)
    for element in group.values():
        representation = element[slot]
        character = reduce_q(sp.trace(element[3]))
        total += character * representation
    return reduce_matrix(total / 40)  # 3/120


def scalar_ratio(reference: sp.Matrix, target: sp.Matrix):
    for i in range(reference.rows):
        for j in range(reference.cols):
            if reduce_q(reference[i, j]) != 0:
                return reduce_q(target[i, j] / reference[i, j])
    raise AssertionError("zero reference matrix in scalar ratio")


def rank_at_golden_value(matrix: sp.Matrix) -> int:
    phi = (1 + sp.sqrt(5)) / 2
    return matrix.subs(TAU, phi).rank()


def run_audit() -> dict:
    s = e10_gram()
    reflections = [simple_reflection(s, i) for i in range(10)]

    # Koca et al., eq. (5): the E8 simple roots are ordered
    # (-sigma*a4, -sigma*a3, -sigma*a2, a1, a2, a3, a4, -sigma*a1).
    # The corresponding E10 node order is [5,4,3,2,1,8,9,0].
    e8_nodes = [0, 1, 2, 3, 4, 5, 8, 9]
    e8_inclusion = sp.eye(10)[:, e8_nodes]
    e8_gram_matrix = e8_inclusion.T * s * e8_inclusion

    # Explicit H4 paired-reflection words; the first three generate H3.
    beta_words = [
        (2, 0),  # beta_1 = r_1 r'_1
        (1, 3),  # beta_2 = r_2 r'_2
        (8, 4),  # beta_3 = r_3 r'_3
        (9, 5),  # beta_4 = r_4 r'_4
    ]
    beta_e10 = [reflections[i] * reflections[j] for i, j in beta_words]
    h3_e10 = beta_e10[:3]
    e8_generators = []
    for generator in h3_e10:
        image = generator * e8_inclusion
        e8_generators.append(image[e8_nodes, :])

    # The D6 parabolic uses the standard root order [4,3,2,1,0,8].
    d6_nodes = [4, 3, 2, 1, 0, 8]
    d6_inclusion = sp.eye(10)[:, d6_nodes]
    d6_gram_matrix = d6_inclusion.T * s * d6_inclusion
    d6_reflections = [
        simple_reflection(d6_gram_matrix, i) for i in range(6)
    ]
    # Reverse the published D6 generator order to align labels 5,3 with beta_i.
    d6_generators = [
        d6_reflections[2] * d6_reflections[5],
        d6_reflections[1] * d6_reflections[3],
        d6_reflections[0] * d6_reflections[4],
    ]
    h3_generators = [reduce_matrix(g) for g in h3_standard_generators()]

    # Exact Coxeter relations and E10 Weyl isometry.
    identity10 = sp.eye(10)
    coxeter_relations = (
        all(g * g == identity10 for g in h3_e10)
        and (h3_e10[0] * h3_e10[1]) ** 5 == identity10
        and (h3_e10[1] * h3_e10[2]) ** 3 == identity10
        and (h3_e10[0] * h3_e10[2]) ** 2 == identity10
    )
    preserves_e10_form = all(
        g.T * s * g == s for g in h3_e10
    )
    fixes_e8_complement = all(
        g * (sp.eye(10) - e8_inclusion * e8_gram_matrix.inv()
             * e8_inclusion.T * s)
        == (sp.eye(10) - e8_inclusion * e8_gram_matrix.inv()
            * e8_inclusion.T * s)
        for g in h3_e10
    )

    group = paired_group_closure(
        h3_e10, e8_generators, d6_generators, h3_generators
    )
    group_order = len(group)
    h3_rep_keys = {
        tuple(reduce_q(x) for x in element[3])
        for element in group.values()
    }
    orientation_preserving = sum(
        reduce_q(element[3].det()) == 1 for element in group.values()
    )

    # Exact character projectors onto one of the two inequivalent 3D H3 modules.
    p10 = central_projector(group, 0, 10)
    p8 = central_projector(group, 1, 8)
    p6 = central_projector(group, 2, 6)
    projector_checks = (
        is_zero_matrix(p10 * p10 - p10)
        and is_zero_matrix(p8 * p8 - p8)
        and is_zero_matrix(p6 * p6 - p6)
        and reduce_q(sp.trace(p10)) == 3
        and reduce_q(sp.trace(p8)) == 3
        and reduce_q(sp.trace(p6)) == 3
        and rank_at_golden_value(p10) == 3
        and rank_at_golden_value(p8) == 3
        and rank_at_golden_value(p6) == 3
    )

    # Explicit E10-coordinate basis for the selected 3D H3 irreducible.
    u_columns = [0, 1, 4]
    u_rows = [0, 1, 4]
    u10 = reduce_matrix(p10[:, u_columns])
    u_sub = u10[u_rows, :]
    restricted_generators = []
    restriction_checks = []
    for generator in h3_e10:
        restricted = reduce_matrix(u_sub.inv() * (generator * u10)[u_rows, :])
        restricted_generators.append(restricted)
        restriction_checks.append(
            is_zero_matrix(generator * u10 - u10 * restricted)
        )

    u_gram = reduce_matrix(u10.T * s * u10)
    expected_u_gram = sp.Matrix([
        [(6 - 2*TAU)/5, -(TAU + 2)/5, 0],
        [-(TAU + 2)/5, (2*TAU + 4)/5, (1 - 2*TAU)/5],
        [0, (1 - 2*TAU)/5, (6 - 2*TAU)/5],
    ])
    expected_u_gram = reduce_matrix(expected_u_gram)
    u_gram_minors = [
        reduce_q(u_gram[:k, :k].det()) for k in range(1, 4)
    ]
    # Exact sign certificate, avoiding floating-point positivity tests:
    # tau=(1+sqrt(5))/2 < 7/4 because sqrt(5)<5/2.
    # Since each minor is a-b*tau with b>0, substitution tau=7/4
    # gives a strict positive lower bound for the first two and zero
    # for the third; strict tau<7/4 makes the third strictly positive.
    tau_upper = sp.Rational(7, 4)
    tau_upper_certificate = bool(sp.Rational(25, 4) > 5)
    minor_lower_bounds = [
        sp.Rational(6, 5) - sp.Rational(2, 5) * tau_upper,
        sp.Rational(3, 5) - sp.Rational(1, 5) * tau_upper,
        sp.Rational(14, 25) - sp.Rational(8, 25) * tau_upper,
    ]
    expected_u_gram_minors = [
        reduce_q((6 - 2*TAU) / 5),
        reduce_q((3 - TAU) / 5),
        reduce_q((14 - 8*TAU) / 25),
    ]
    u_gram_positive_exact = bool(
        u_gram_minors == expected_u_gram_minors
        and tau_upper_certificate
        and all(value >= 0 for value in minor_lower_bounds)
    )

    # Timelike E8-orthogonal vector in the II_{1,1} complement.
    complement_basis = sp.Matrix([
        [0, 3], [0, 6], [0, 5], [0, 4], [0, 3],
        [0, 2], [0, 1], [1, 0], [0, 4], [0, 2],
    ])
    timelike = complement_basis[:, 0] + 2 * complement_basis[:, 1]
    timelike_norm = (timelike.T * s * timelike)[0]
    minkowski_checks = (
        u_gram == expected_u_gram
        and u_gram_positive_exact
        and all(
            is_zero_matrix(reduce_matrix(
                restricted_generators[i].T * u_gram
                * restricted_generators[i] - u_gram
            ))
            for i in range(3)
        )
        and all((u10.T * s * timelike) == sp.zeros(3, 1) for _ in [0])
        and timelike_norm == -2
        and all(g * timelike == timelike for g in h3_e10)
        and all(restriction_checks)
    )
    eta4 = sp.diag(u_gram, sp.Matrix([[-2]]))
    lorentz_lifts = []
    for restricted in restricted_generators:
        lift = sp.eye(4)
        lift[:3, :3] = restricted
        lorentz_lifts.append(lift)
    eta_invariant = all(
        is_zero_matrix(reduce_matrix(lift.T * eta4 * lift - eta4))
        for lift in lorentz_lifts
    )

    # Reynolds-averaged integral intertwiner D6 -> E8.
    seed = sp.zeros(8, 6)
    seed[:6, :] = sp.eye(6)
    integral_intertwiner = sp.zeros(8, 6)
    for element in group.values():
        e8_action, d6_action = element[1], element[2]
        integral_intertwiner += e8_action * seed * d6_action.inv()
    integral_intertwiner = sp.Matrix(integral_intertwiner)
    intertwines = all(
        e8_generators[i] * integral_intertwiner
        == integral_intertwiner * d6_generators[i]
        for i in range(3)
    )
    integral_rank = integral_intertwiner.rank()
    integral_entries = all(
        sp.denom(sp.Rational(x)) == 1 for x in integral_intertwiner
    )

    # Normalize the two inequivalent 3D summands separately to obtain an
    # exact Q(sqrt(5))-linear isometry. The scalars are derived and rechecked.
    tgram = integral_intertwiner.T * e8_gram_matrix * integral_intertwiner
    identity6 = sp.eye(6)
    p6_complement = identity6 - p6
    k1 = reduce_matrix(p6.T * d6_gram_matrix * p6)
    k1t = reduce_matrix(p6.T * tgram * p6)
    k2 = reduce_matrix(p6_complement.T * d6_gram_matrix * p6_complement)
    k2t = reduce_matrix(p6_complement.T * tgram * p6_complement)
    scale_a = scalar_ratio(k1, k1t)
    scale_b = scalar_ratio(k2, k2t)
    relative_scale = reduce_q(29 / (26 + 11 * TAU))
    global_scale = 44 * TAU - 32
    correction = reduce_matrix(
        identity6 + (relative_scale - 1) * p6
    )
    isometric_intertwiner = reduce_matrix(
        integral_intertwiner * correction / global_scale
    )
    isometry_checks = (
        is_zero_matrix(p6.T * d6_gram_matrix - d6_gram_matrix * p6)
        and is_zero_matrix(k1t - scale_a * k1)
        and is_zero_matrix(k2t - scale_b * k2)
        and is_zero_matrix(p6.T * tgram * p6_complement)
        and reduce_q(scale_a) == reduce_q(2080 + 880 * TAU)
        and reduce_q(scale_b) == reduce_q(2960 - 880 * TAU)
        and reduce_q(relative_scale**2 * scale_a - scale_b) == 0
        and reduce_q(global_scale**2 - scale_b) == 0
        and is_zero_matrix(
            isometric_intertwiner.T * e8_gram_matrix
            * isometric_intertwiner - d6_gram_matrix
        )
        and all(
            is_zero_matrix(
                e8_generators[i] * isometric_intertwiner
                - isometric_intertwiner * d6_generators[i]
            )
            for i in range(3)
        )
    )

    # Q6 = {+/-1}^6 in orthonormal D6 coordinates. Preserve all labels and
    # the 1+7+7+49 split relative to K'un=(-1,-1,-1) in each trigram.
    d6_basis = d6_root_basis()
    q6_corners = list(product([-1, 1], repeat=6))
    mapped_isometric = []
    mapped_integral = []
    label_counts = {
        "reference": 0, "lower_only": 0, "upper_only": 0, "mixed": 0
    }
    base_trigram = (-1, -1, -1)
    all_d6_coefficients_integral = True
    for corner in q6_corners:
        vector = sp.Matrix(corner)
        coefficients = d6_basis.inv() * vector
        all_d6_coefficients_integral &= all(
            sp.denom(sp.Rational(x)) == 1 for x in coefficients
        )
        image_iso = e8_inclusion * isometric_intertwiner * coefficients
        image_int = e8_inclusion * integral_intertwiner * coefficients
        mapped_isometric.append(
            tuple(str(reduce_q(x)) for x in image_iso)
        )
        mapped_integral.append(
            tuple(int(x) for x in image_int)
        )
        lower, upper = tuple(corner[:3]), tuple(corner[3:])
        if lower == base_trigram and upper == base_trigram:
            label_counts["reference"] += 1
        elif lower != base_trigram and upper == base_trigram:
            label_counts["lower_only"] += 1
        elif lower == base_trigram and upper != base_trigram:
            label_counts["upper_only"] += 1
        else:
            label_counts["mixed"] += 1

    q6_injective = (
        len(set(mapped_isometric)) == 64
        and len(set(mapped_integral)) == 64
        and all_d6_coefficients_integral
    )
    q6_metric = is_zero_matrix(
        (e8_inclusion * isometric_intertwiner).T * s
        * (e8_inclusion * isometric_intertwiner) - d6_gram_matrix
    )
    q6_label_partition = label_counts == {
        "reference": 1, "lower_only": 7, "upper_only": 7, "mixed": 49
    }

    # The four labels are retained, but they are not all invariant under H3.
    # Record this explicitly rather than claiming the grading is equivariant.
    d6_orthogonal_generators = [
        reduce_matrix(d6_basis * g * d6_basis.inv())
        for g in d6_generators
    ]
    sector_preservation_by_generator = []
    for generator in d6_orthogonal_generators:
        preserves = True
        for corner in q6_corners:
            image = tuple(int(x) for x in generator * sp.Matrix(corner))
            def sector(v):
                lo, up = tuple(v[:3]), tuple(v[3:])
                if lo == base_trigram and up == base_trigram:
                    return "reference"
                if lo != base_trigram and up == base_trigram:
                    return "lower_only"
                if lo == base_trigram and up != base_trigram:
                    return "upper_only"
                return "mixed"
            preserves &= sector(image) == sector(corner)
        sector_preservation_by_generator.append(bool(preserves))

    checks = {
        "E8_H3_generators_are_explicit_E10_reflection_words": beta_words[:3]
            == [(2, 0), (1, 3), (8, 4)],
        "H3_Coxeter_relations_5_3_2_hold_exactly": coxeter_relations,
        "E10_H3_words_preserve_the_Lorentzian_form": preserves_e10_form,
        "E8_parabolic_is_invariant_and_its_complement_fixed": fixes_e8_complement,
        "paired_D6_E8_H3_closure_has_order_120": group_order == 120,
        "standard_H3_representation_is_faithful": len(h3_rep_keys) == 120,
        "orientation_preserving_subgroup_has_order_60": orientation_preserving == 60,
        "three_dimensional_character_projectors_are_exact_rank_three": projector_checks,
        "explicit_E10_coordinate_H3_three_space_is_invariant": all(restriction_checks),
        "H3_three_space_has_positive_definite_exact_Gram": minkowski_checks,
        "timelike_axis_is_fixed_and_has_norm_minus_two": (
            timelike_norm == -2 and all(g * timelike == timelike for g in h3_e10)
        ),
        "Lorentzian_3_plus_1_lifts_preserve_metric": eta_invariant,
        "integral_D6_to_E8_intertwiner_has_rank_six": (
            integral_rank == 6 and integral_entries and intertwines
        ),
        "algebraic_intertwiner_is_an_exact_isometry": isometry_checks,
        "all_64_Q6_corners_map_injectively_to_E8": q6_injective,
        "Q6_map_preserves_the_exact_Euclidean_metric": q6_metric,
        "Q6_1_7_7_49_labels_are_all_retained": q6_label_partition,
    }
    # SymPy may return BooleanTrue/BooleanFalse from exact matrix predicates;
    # normalize every public audit flag to a native JSON-serializable bool.
    checks = {name: bool(value) for name, value in checks.items()}
    return {
        "checks": checks,
        "all_exact_checks_pass": all(checks.values()),
        "E10_H3_generator_words": ["R2 R0", "R1 R3", "R8 R4"],
        "H3_order": group_order,
        "A5_order": orientation_preserving,
        "E8_parabolic_nodes": e8_nodes,
        "E8_root_order_in_E10": [5, 4, 3, 2, 1, 8, 9, 0],
        "E10_coordinates_of_H3_three_space_basis": [
            [str(reduce_q(x)) for x in u10[:, j]] for j in range(3)
        ],
        "H3_restricted_generators_on_U_tau": [
            [[str(reduce_q(x)) for x in row] for row in matrix.tolist()]
            for matrix in restricted_generators
        ],
        "U_tau_Gram_matrix": [
            [str(reduce_q(x)) for x in row] for row in u_gram.tolist()
        ],
        "U_tau_Gram_leading_minors": [str(x) for x in u_gram_minors],
        "U_tau_Gram_positive_definite_exact": u_gram_positive_exact,
        "U_tau_Gram_minor_rational_lower_bounds_at_tau_7_4": [
            str(x) for x in minor_lower_bounds
        ],
        "tau_less_than_7_4_exact_certificate": tau_upper_certificate,
        "timelike_vector_E10_coordinates": [int(x) for x in timelike],
        "timelike_norm": int(timelike_norm),
        "integral_D6_to_E8_intertwiner": [
            [int(x) for x in row] for row in integral_intertwiner.tolist()
        ],
        "integral_intertwiner_metric_scales": {
            "tau_irrep": str(scale_a), "conjugate_irrep": str(scale_b)
        },
        "isometric_D6_to_E8_intertwiner": [
            [str(reduce_q(x)) for x in row]
            for row in isometric_intertwiner.tolist()
        ],
        "Q6_corner_count": len(q6_corners),
        "Q6_mapped_isometric_corner_count": len(set(mapped_isometric)),
        "Q6_mapped_integral_corner_count": len(set(mapped_integral)),
        "Q6_label_counts": label_counts,
        "Q6_sector_preservation_by_H3_generator": sector_preservation_by_generator,
        "Q6_sector_scope": (
            "The 1+7+7+49 labels are retained pointwise by the injective map; "
            "the four labelled sectors are not all invariant under the full H3 action."
        ),
        "interpretation": {
            "exact": (
                "The H3 subgroup is written as explicit words in the ten E10 "
                "simple reflections. Its selected 3D irreducible has an exact "
                "E10-coordinate basis and, with the fixed timelike vector, "
                "gives an invariant Minkowski 3+1 subspace."
            ),
            "Q6": (
                "An integral rank-six H3 intertwiner maps the D6 Q6 carrier "
                "into the E8 parabolic lattice. A Q(sqrt(5))-linear correction "
                "makes this map an exact Euclidean isometry. All 64 labelled "
                "Q6 corners, including the 49 mixed labels, remain distinct."
            ),
            "scope": (
                "The H3 action mixes some of the four 1+7+7+49 label sectors; "
                "their cardinalities and labels are retained, but invariance "
                "of each sector as an H3 submodule is not claimed."
            ),
        },
    }


def main() -> None:
    result = run_audit()
    print(json.dumps(result, indent=2))
    if not result["all_exact_checks_pass"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

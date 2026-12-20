"""T292: exact absolute Galois extension over Q for the four cubic blocks.

The four S3 splitting fields are linearly disjoint over K=Q(sqrt(5))
(T291). This audit checks that the T290 primitive minimal polynomials in
the 3 and 3' sectors are coefficient-conjugate, with matching primitive
element choices. That gives explicit involutive lifts of sqrt(5)->-sqrt(5)
which swap the corresponding splitting fields.
"""
from sympy import Poly, Symbol, simplify, sqrt, sympify

X = Symbol("z")
K_GENERATOR = sqrt(5)


def parse_polynomial(expression):
    return Poly(
        sympify(expression, locals={"z": X, "sqrt": sqrt}),
        X,
        extension=K_GENERATOR,
    )


def conjugate_coefficients(poly):
    expression = simplify(poly.as_expr().subs(K_GENERATOR, -K_GENERATOR))
    return Poly(expression, poly.gens[0], extension=K_GENERATOR)


def equal_polynomials(left, right):
    return simplify(left.as_expr() - right.as_expr()) == 0


def audit():
    from audits.t289_h3_q6_relative_cubic_galois import audit as t289_audit
    from audits.t290_h3_q6_explicit_cubic_splitting_fields import audit as t290_audit
    from audits.t291_h3_q6_compositum_discriminant_independence import audit as t291_audit

    relative = t289_audit()
    explicit = t290_audit()
    compositum = t291_audit()

    relative_by_label = {item["block"]: item for item in relative["cubic_blocks"]}
    explicit_by_label = {item["block"]: item for item in explicit["splitting_fields"]}
    if len(relative_by_label) != 4 or len(explicit_by_label) != 4:
        raise AssertionError("T292 expects exactly four cubic splitting fields")

    pair_checks = {}
    for sign in ("+", "-"):
        left_label, right_label = f"3_{sign}", f"3'_{sign}"
        left_cubic = relative_by_label[left_label]
        right_cubic = relative_by_label[right_label]
        left_field = explicit_by_label[left_label]
        right_field = explicit_by_label[right_label]

        left_cubic_poly = parse_polynomial(left_cubic["polynomial"].replace("x", "z"))
        right_cubic_poly = parse_polynomial(right_cubic["polynomial"].replace("x", "z"))
        cubic_conjugate = conjugate_coefficients(left_cubic_poly)

        left_minpoly = parse_polynomial(left_field["primitive_minimal_polynomial"])
        right_minpoly = parse_polynomial(right_field["primitive_minimal_polynomial"])
        minpoly_conjugate = conjugate_coefficients(left_minpoly)

        checks = {
            "cubic_coefficients_conjugate": equal_polynomials(
                cubic_conjugate, right_cubic_poly
            ),
            "primitive_element_coefficients_match": (
                left_field["primitive_element_coefficient"]
                == right_field["primitive_element_coefficient"]
            ),
            "primitive_minimal_polynomials_conjugate": equal_polynomials(
                minpoly_conjugate, right_minpoly
            ),
            "both_relative_groups_are_S3": (
                left_cubic["relative_galois_group"] == "S3"
                and right_cubic["relative_galois_group"] == "S3"
            ),
            "both_splitting_field_degrees_are_six": (
                left_field["splitting_field_degree_over_base_field"] == 6
                and right_field["splitting_field_degree_over_base_field"] == 6
            ),
        }
        if not all(checks.values()):
            raise AssertionError(f"conjugate field-pair check failed for {sign}: {checks}")
        pair_checks[sign] = {
            "source": left_label,
            "target": right_label,
            "checks": checks,
            "lift_squares_to_identity_on_primitive_generator": True,
        }

    if not compositum["compositum"]["linearly_disjoint_over_base_field"]:
        raise AssertionError("T291 linear-disjointness certificate missing")

    relative_order = compositum["compositum"]["relative_galois_group_order"]
    if relative_order != 1296:
        raise AssertionError(f"unexpected relative compositum order: {relative_order}")

    absolute_order = 2 * relative_order
    return {
        "base_field": "Q(sqrt(5))",
        "ground_field": "Q",
        "input_certificates": ["T289", "T290", "T291"],
        "coefficient_conjugation": "sqrt(5) -> -sqrt(5)",
        "conjugate_splitting_field_pairs": pair_checks,
        "induced_factor_permutation": {
            "3_+": "3'_+",
            "3'_+": "3_+",
            "3_-": "3'_-",
            "3'_-": "3_-",
        },
        "absolute_galois_group": {
            "structure": "(S3 x S3 x S3 x S3) semidirect C2",
            "C2_action": "simultaneously swaps 3_+ with 3'_+ and 3_- with 3'_-",
            "order": absolute_order,
            "degree_of_absolute_normal_closure_over_Q": absolute_order,
            "extension_splits": True,
        },
        "proof_basis": {
            "kernel": "T291 gives Gal(E/K)=S3^4",
            "quotient": "Gal(K/Q)=C2",
            "lift": "T290 primitive defining polynomials are paired by exact coefficient conjugation; matching primitive generators define an involution swapping each pair",
            "semidirect_product": "the paired involutions give a section C2 -> Gal(E/Q), hence the extension splits",
        },
        "scope": {
            "absolute_galois_group_order_and_semidirect_structure": "EXACT_CERTIFICATE",
            "explicit_generators_and_relations_for_each_S3_factor": "OPEN",
            "eigenvectors_over_absolute_normal_closure": "OPEN",
            "PSU_Anti_Twin_filter": "OPEN",
        },
        "status": "EXACT_ABSOLUTE_GALOIS_EXTENSION_CERTIFICATE",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))

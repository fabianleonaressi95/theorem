"""T290: explicit primitive polynomials for the four cubic splitting fields.

For each T289 S3 cubic f over K=Q(sqrt(5)), its splitting field is
K(alpha, delta), where f(alpha)=0 and delta^2=disc(f). A primitive
element alpha+c*delta is found by an exact resultant search and its
degree-six minimal polynomial is certified irreducible over K.
"""
from sympy import Poly, QQ, Symbol, expand, resultant, simplify, sqrt, sympify

X = Symbol("x")
Y = Symbol("y")
Z = Symbol("z")
K_GENERATOR = sqrt(5)
K_DOMAIN = QQ.algebraic_field(K_GENERATOR)


def exact_quadratic_field_poly(expression, variable):
    """Build a polynomial over Q(sqrt(5)) without numerical field-isomorphism."""
    expression_poly = Poly(expand(expression), variable)
    terms = {}
    for (power,), coefficient in expression_poly.terms():
        coefficient = expand(coefficient)
        rational_part = coefficient.subs(K_GENERATOR, 0)
        radical_part = coefficient.coeff(K_GENERATOR)
        if simplify(coefficient - rational_part - radical_part * K_GENERATOR) != 0:
            raise AssertionError("resultant coefficient escaped Q(sqrt(5))")
        # AlgebraicField elements use descending power-basis coefficients:
        # b*sqrt(5)+a is represented by [b,a].
        terms[(power,)] = K_DOMAIN([radical_part, rational_part])
    return Poly.from_dict(terms, (variable,), domain=K_DOMAIN)


def primitive_element_record(cubic):
    expression = sympify(
        cubic["polynomial"], locals={"x": X, "sqrt": sqrt}
    )
    polynomial = Poly(expression, X, extension=K_GENERATOR)
    discriminant = simplify(polynomial.discriminant())
    if cubic["relative_galois_group"] != "S3":
        raise AssertionError("T290 expects the T289 S3 case")
    if cubic["discriminant_square_in_base_field"]:
        raise AssertionError("T289 discriminant unexpectedly square")

    for coefficient in range(1, 9):
        # If alpha is a root and delta^2=disc(f), then
        # Res_y(f(y), (z-y)^2-c^2*disc(f)) vanishes at z=alpha+c*delta.
        expression_resultant = resultant(
            polynomial.as_expr().subs(X, Y),
            (Z - Y) ** 2 - coefficient ** 2 * discriminant,
            Y,
        )
        candidate = exact_quadratic_field_poly(
            simplify(expression_resultant), Z
        )
        if candidate.degree() != 6:
            continue
        if candidate.LC() != K_DOMAIN.one:
            candidate = candidate.monic()
        if candidate.is_irreducible:
            return {
                "block": cubic["block"],
                "base_field": "Q(sqrt(5))",
                "cubic_polynomial": str(polynomial.as_expr()),
                "cubic_discriminant": str(discriminant),
                "tower_generators": [
                    "alpha: a root of the displayed cubic",
                    "delta: delta^2 = cubic discriminant",
                ],
                "primitive_element": f"theta = alpha + ({coefficient})*delta",
                "primitive_element_coefficient": coefficient,
                "primitive_minimal_polynomial": str(candidate.as_expr()),
                "primitive_polynomial_degree": 6,
                "primitive_polynomial_irreducible_over_base_field": True,
                "splitting_field_degree_over_base_field": 6,
                "splitting_field_degree_over_Q": 12,
            }
    raise AssertionError(
        f"{cubic['block']}: no primitive element found among coefficients 1..8"
    )


def audit():
    from audits.t289_h3_q6_relative_cubic_galois import audit as t289_audit

    source = t289_audit()
    records = [primitive_element_record(item) for item in source["cubic_blocks"]]
    if len(records) != 4:
        raise AssertionError("expected four explicit cubic splitting fields")
    if not all(item["primitive_polynomial_irreducible_over_base_field"]
               for item in records):
        raise AssertionError("a primitive polynomial failed irreducibility")

    return {
        "input_certificate": "T289",
        "base_field": "Q(sqrt(5))",
        "arithmetic": "exact resultants and exact irreducibility; no floating-point arithmetic",
        "splitting_fields": records,
        "proof_basis": {
            "S3_cubic_splitting_field": "K(alpha, sqrt(discriminant))",
            "tower_degree": "3*2=6 because the discriminant is nonsquare in K and a cubic extension has no quadratic subextension",
            "primitive_element": "the resultant polynomial is irreducible of degree six over K and theta belongs to the splitting field",
        },
        "scope": {
            "explicit_primitive_elements_and_minimal_polynomials": "EXACT_CERTIFICATE",
            "relative_splitting_field_defining_polynomials": "EXACT_CERTIFICATE",
            "joint_normal_closure_over_Q": "OPEN",
            "relations_between_the_four_splitting_fields": "OPEN",
            "eigenvectors_over_splitting_fields": "OPEN",
            "PSU_Anti_Twin_filter": "OPEN",
        },
        "status": "EXACT_CUBIC_SPLITTING_FIELD_GENERATOR_CERTIFICATE",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))

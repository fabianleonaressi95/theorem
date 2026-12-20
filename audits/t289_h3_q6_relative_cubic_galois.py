"""T289: exact relative Galois groups of the golden-field cubic blocks.

For an irreducible separable cubic over K=Q(sqrt(5)), the relative
Galois group is C3 exactly when its discriminant is a square in K, and
otherwise S3. All arithmetic and square tests are exact.
"""
from math import isqrt

from sympy import Poly, Rational, Symbol, simplify, sqrt, sympify, to_number_field

X = Symbol("x")
K_GENERATOR = sqrt(5)


def rational_square_root(value):
    """Return the nonnegative rational square root, or None."""
    value = Rational(value)
    if value < 0:
        return None
    numerator = isqrt(int(value.p))
    denominator = isqrt(int(value.q))
    if numerator * numerator != int(value.p):
        return None
    if denominator * denominator != int(value.q):
        return None
    return Rational(numerator, denominator)


def quadratic_field_coordinates(value):
    """Return (a,b) with value=a+b*sqrt(5), exactly."""
    algebraic = to_number_field(value, K_GENERATOR)
    coefficients = [Rational(c) for c in algebraic.native_coeffs()]
    if len(coefficients) == 1:
        return coefficients[0], Rational(0)
    if len(coefficients) == 2:
        return coefficients[1], coefficients[0]
    raise AssertionError("element is not represented in Q(sqrt(5))")


def is_square_in_qsqrt5(value):
    """Decide exactly whether a+b*sqrt(5) is a square in Q(sqrt(5))."""
    a, b = quadratic_field_coordinates(value)
    norm = a * a - 5 * b * b
    norm_root = rational_square_root(norm)
    if norm_root is None:
        return False
    # If (u+v*sqrt(5))^2=a+b*sqrt(5), then
    # u^2=(a+r)/2 and v^2=(a-r)/10 for r=u^2-5v^2.
    for r in (norm_root, -norm_root):
        u_squared = (a + r) / 2
        v_squared = (a - r) / 10
        if (rational_square_root(u_squared) is not None
                and rational_square_root(v_squared) is not None):
            return True
    return False


def exact_cubic_record(label, factor_record):
    expression = sympify(
        factor_record["polynomial"], locals={"x": X, "sqrt": sqrt}
    )
    polynomial = Poly(expression, X, extension=K_GENERATOR)
    if polynomial.degree() != 3:
        raise AssertionError(f"{label}: expected a cubic")
    if not polynomial.is_irreducible:
        raise AssertionError(f"{label}: cubic is reducible over Q(sqrt(5))")
    discriminant = simplify(polynomial.discriminant())
    if discriminant == 0:
        raise AssertionError(f"{label}: cubic is inseparable")
    square = is_square_in_qsqrt5(discriminant)
    group = "C3" if square else "S3"
    relative_order = 3 if square else 6
    return {
        "block": label,
        "polynomial": str(polynomial.as_expr()),
        "degree": 3,
        "coefficient_field": "Q(sqrt(5))",
        "irreducible_over_base_field": True,
        "discriminant_in_base_field": str(discriminant),
        "discriminant_square_in_base_field": square,
        "relative_galois_group": group,
        "relative_galois_group_order": relative_order,
        "splitting_field_degree_over_base_field": relative_order,
        "splitting_field_degree_over_Q": 2 * relative_order,
    }


def audit():
    from audits.t286_h3_q6_exact_spectral_decomposition import audit as t286_audit
    from audits.t287_h3_q6_sturm_galois_audit import audit as t287_audit

    spectral = t286_audit()
    sturm = t287_audit()
    sturm_by_label = {item["label"]: item for item in sturm["blocks"]}
    records = []
    for block in spectral["blocks"]:
        if block["dimension"] != 3:
            continue
        sturm_record = sturm_by_label[block["label"]]
        if not sturm_record["squarefree_over_base_field"]:
            raise AssertionError(
                f"{block['label']}: T287 did not certify separability"
            )
        cubic_factors = [
            factor for factor in block["factorization"]["factors"]
            if factor["degree"] == 3
        ]
        if len(cubic_factors) != 1:
            raise AssertionError(
                f"{block['label']}: expected one cubic factor, got {len(cubic_factors)}"
            )
        records.append(exact_cubic_record(block["label"], cubic_factors[0]))

    if len(records) != 4:
        raise AssertionError(f"expected four golden-field cubics, got {len(records)}")

    by_label = {item["block"]: item for item in records}
    conjugacy_checks = {}
    for sign in ("+", "-"):
        left = by_label[f"3_{sign}"]
        right = by_label[f"3'_{sign}"]
        left_poly = Poly(
            sympify(left["polynomial"], locals={"x": X, "sqrt": sqrt}),
            X, extension=K_GENERATOR,
        )
        right_poly = Poly(
            sympify(right["polynomial"], locals={"x": X, "sqrt": sqrt}),
            X, extension=K_GENERATOR,
        )
        conjugate = Poly(
            left_poly.as_expr().subs(K_GENERATOR, -K_GENERATOR),
            X, extension=K_GENERATOR,
        )
        conjugacy_checks[sign] = simplify(
            conjugate.as_expr() - right_poly.as_expr()
        ) == 0
    if not all(conjugacy_checks.values()):
        raise AssertionError(f"3/3' cubic Galois conjugacy failed: {conjugacy_checks}")

    return {
        "input_certificates": ["T286", "T287"],
        "base_field": "Q(sqrt(5))",
        "arithmetic": "exact in Q(sqrt(5)); no floating-point arithmetic",
        "cubic_blocks": records,
        "galois_conjugacy_checks": conjugacy_checks,
        "scope": {
            "cubic_irreducibility_over_Qsqrt5": "EXACT_CERTIFICATE",
            "relative_permutation_galois_groups": "EXACT_CERTIFICATE",
            "relative_splitting_field_degrees": "EXACT_CERTIFICATE",
            "explicit_relative_splitting_field_generators": "OPEN",
            "eigenvectors_over_splitting_fields": "OPEN",
            "joint_normal_closure_over_Q": "OPEN",
            "PSU_Anti_Twin_filter": "OPEN",
        },
        "status": "EXACT_RELATIVE_CUBIC_GALOIS_CERTIFICATE",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))

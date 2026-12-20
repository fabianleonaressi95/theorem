"""T291: exact independence of the four cubic discriminant classes.

For four S3 splitting fields over K=Q(sqrt(5)), independence of their
discriminant classes in K*/K*^2 implies their compositum has Galois group
S3^4 over K. The proof uses all 15 nonempty subset products and exact
quadratic-field square tests.
"""
from itertools import combinations
from math import isqrt

from sympy import Rational, expand, simplify, sqrt, sympify

K_GENERATOR = sqrt(5)


def rational_square_root(value):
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


def qsqrt5_pair(expression):
    """Represent an exact element as (a,b) for a+b*sqrt(5)."""
    expression = expand(expression)
    a = Rational(expression.subs(K_GENERATOR, 0))
    b = Rational(expression.coeff(K_GENERATOR))
    if simplify(expression - a - b * K_GENERATOR) != 0:
        raise AssertionError("expression is not in Q(sqrt(5))")
    return a, b


def pair_multiply(left, right):
    a, b = left
    c, d = right
    return a * c + 5 * b * d, a * d + b * c


def pair_power_product(pairs):
    result = (Rational(1), Rational(0))
    for pair in pairs:
        result = pair_multiply(result, pair)
    return result


def is_square_pair(pair):
    """Exact square test in the real quadratic field Q(sqrt(5))."""
    a, b = pair
    norm = a * a - 5 * b * b
    norm_root = rational_square_root(norm)
    if norm_root is None:
        return False
    for root_norm in (norm_root, -norm_root):
        u_squared = (a + root_norm) / 2
        v_squared = (a - root_norm) / 10
        if (rational_square_root(u_squared) is not None
                and rational_square_root(v_squared) is not None):
            return True
    return False


def audit():
    from audits.t289_h3_q6_relative_cubic_galois import audit as t289_audit

    source = t289_audit()
    records = source["cubic_blocks"]
    if len(records) != 4 or any(
        item["relative_galois_group"] != "S3" for item in records
    ):
        raise AssertionError("T291 requires four T289 S3 splitting fields")

    labels = [item["block"] for item in records]
    discriminants = {
        item["block"]: qsqrt5_pair(sympify(
            item["discriminant_in_base_field"],
            locals={"sqrt": sqrt},
        ))
        for item in records
    }

    subset_checks = []
    for size in range(1, len(labels) + 1):
        for subset in combinations(labels, size):
            product = pair_power_product([discriminants[label] for label in subset])
            square = is_square_pair(product)
            subset_checks.append({
                "subset": list(subset),
                "product_is_square_in_Qsqrt5": square,
                "result": "DEPENDENCE" if square else "NONTRIVIAL_CLASS",
            })

    if len(subset_checks) != 15:
        raise AssertionError("expected all 15 nonempty subset products")
    dependencies = [
        item["subset"] for item in subset_checks
        if item["product_is_square_in_Qsqrt5"]
    ]
    if dependencies:
        raise AssertionError(
            f"discriminant square classes are dependent: {dependencies}"
        )

    conjugate_discriminants = {}
    for sign in ("+", "-"):
        left = discriminants[f"3_{sign}"]
        right = discriminants[f"3'_{sign}"]
        conjugate_discriminants[sign] = (
            left[0] == right[0] and left[1] == -right[1]
        )
    if not all(conjugate_discriminants.values()):
        raise AssertionError("discriminants are not paired by Q(sqrt(5))/Q conjugation")

    relative_order = 6 ** 4
    return {
        "base_field": "Q(sqrt(5))",
        "input_certificate": "T289",
        "arithmetic": "exact rational arithmetic in Q(sqrt(5)); no floating-point arithmetic",
        "discriminant_square_class_rank": 4,
        "number_of_nonempty_subset_products_checked": len(subset_checks),
        "subset_square_class_checks": subset_checks,
        "nontrivial_dependencies": [],
        "galois_conjugate_discriminant_checks": conjugate_discriminants,
        "compositum": {
            "number_of_S3_splitting_fields": 4,
            "relative_galois_group": "S3 x S3 x S3 x S3",
            "relative_galois_group_order": relative_order,
            "compositum_degree_over_Qsqrt5": relative_order,
            "compositum_degree_over_Q": 2 * relative_order,
            "linearly_disjoint_over_base_field": True,
        },
        "proof_basis": {
            "normal_subgroups_of_S3": "1, A3, S3",
            "unique_quadratic_subfield": "each S3 splitting field has K(sqrt(discriminant)) as its unique quadratic subfield",
            "induction": "a nontrivial intersection with the previous compositum would force one discriminant class into the span of previous classes",
            "square_class_independence": "all 15 nonempty subset products are nonsquares in K",
        },
        "scope": {
            "relative_compositum_degree_and_group": "EXACT_CERTIFICATE",
            "absolute_Galois_group_extension_structure_over_Q": "OPEN",
            "explicit_absolute_normal_closure_generator": "OPEN",
            "eigenvectors_over_compositum": "OPEN",
            "PSU_Anti_Twin_filter": "OPEN",
        },
        "status": "EXACT_S3_COMPOSITUM_LINEAR_DISJOINTNESS_CERTIFICATE",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))

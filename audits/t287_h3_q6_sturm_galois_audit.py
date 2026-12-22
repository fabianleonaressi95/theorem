"""T287: exact discriminants, square-freeness and Sturm isolation for T286.

All polynomial arithmetic is exact. For Q(sqrt(5)) blocks, the rational norm
polynomial p(x)*sigma(p)(x) is used for real-root isolation; its roots are the
union of roots of the block and its Galois conjugate. T287 deliberately does
not assign a norm root to one of the two conjugate blocks.
"""
from sympy import (
    Poly, Rational, Symbol, sqrt, sympify, conjugate, simplify,
    discriminant, gcd,
)
from sympy.polys.polytools import intervals

X = Symbol("x")


def parse_polynomial(value):
    return Poly(sympify(value, locals={"x": X, "sqrt": sqrt}), X, extension=sqrt(5))


def rational_polynomial(value):
    return Poly(sympify(value, locals={"x": X}), X, domain="QQ")


def exact_real_intervals(poly, eps=Rational(1, 10**8)):
    """Return exact rational isolating intervals for all real roots."""
    result = []
    for interval, multiplicity in poly.intervals(eps=eps):
        left, right = interval
        result.append({
            "left": str(left),
            "right": str(right),
            "multiplicity": int(multiplicity),
        })
    return result


def audit():
    from audits.t286_h3_q6_exact_spectral_decomposition import audit as t286_audit

    source = t286_audit()
    records = []
    for block in source["blocks"]:
        label = block["label"]
        p = parse_polynomial(block["characteristic_polynomial"])
        derivative = p.diff()
        squarefree_gcd = gcd(p, derivative)
        disc = simplify(discriminant(p.as_expr(), X))

        if block["dimension"] in (4, 5):
            qpoly = rational_polynomial(block["characteristic_polynomial"])
            intervals_data = exact_real_intervals(qpoly)
            records.append({
                "label": label,
                "coefficient_field": "Q",
                "characteristic_polynomial": str(qpoly.as_expr()),
                "degree": qpoly.degree(),
                "discriminant": str(discriminant(qpoly.as_expr(), X)),
                "squarefree": qpoly.gcd(qpoly.diff()).degree() == 0,
                "real_root_count": sum(item["multiplicity"] for item in intervals_data),
                "real_root_isolating_intervals": intervals_data,
            })
        else:
            conjugate_expr = p.as_expr().subs(sqrt(5), -sqrt(5))
            norm_expr = simplify(p.as_expr() * conjugate_expr).expand()
            norm_poly = Poly(norm_expr, X, domain="QQ")
            intervals_data = exact_real_intervals(norm_poly)
            records.append({
                "label": label,
                "coefficient_field": "Q(sqrt(5))",
                "characteristic_polynomial": str(p.as_expr()),
                "degree": p.degree(),
                "discriminant_in_base_field": str(disc),
                "squarefree_over_base_field": squarefree_gcd.degree() == 0,
                "rational_norm_polynomial": str(norm_poly.as_expr()),
                "norm_degree": norm_poly.degree(),
                "norm_discriminant": str(discriminant(norm_poly.as_expr(), X)),
                "norm_squarefree": norm_poly.gcd(norm_poly.diff()).degree() == 0,
                "norm_real_root_count": sum(item["multiplicity"] for item in intervals_data),
                "norm_real_root_isolating_intervals": intervals_data,
                "root_assignment_between_galois_conjugates": "OPEN",
            })

    # The T286 rational 5D blocks have a simple zero eigenvalue.
    zero_checks = {}
    for block in source["blocks"]:
        if block["label"] in ("5_+", "5_-"):
            p = rational_polynomial(block["characteristic_polynomial"])
            zero_checks[block["label"]] = p.eval(0) == 0 and p.diff().eval(0) != 0
    if zero_checks != {"5_+": True, "5_-": True}:
        raise AssertionError(f"simple zero eigenvalue check failed: {zero_checks}")

    if not all(
        item.get("squarefree", item.get("squarefree_over_base_field", False))
        for item in records
    ):
        raise AssertionError("a characteristic polynomial is not square-free")
    if not all(
        item.get("norm_squarefree", True) for item in records
    ):
        raise AssertionError("a golden-field norm polynomial is not square-free")

    return {
        "input": "T286 exact characteristic polynomials",
        "arithmetic": "exact rational/algebraic; no floating-point root approximation",
        "blocks": records,
        "simple_zero_eigenvalues_in_degree5": zero_checks,
        "scope": {
            "discriminants_and_squarefreeness": "EXACT_CERTIFICATE",
            "real_root_isolating_intervals": "EXACT_CERTIFICATE",
            "golden_norm_root_union": "EXACT_CERTIFICATE",
            "assignment_of_norm_roots_to_3_or_3prime": "OPEN",
            "splitting_fields_and_eigenvectors_over_them": "OPEN",
            "PSU_Anti_Twin_filter": "OPEN",
        },
        "status": "EXACT_STURM_ISOLATION_CERTIFICATE",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))

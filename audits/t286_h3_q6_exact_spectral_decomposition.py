"""T286: exact characteristic polynomials and eigenspaces of H3-Q6 Fourier blocks.

Uses the exact matrices certified by T284 and T285. SymPy is used only as an
exact algebra system: all entries lie in Q or Q(sqrt(5)); no floating point
arithmetic is used. Roots not contained in the coefficient field are retained
as irreducible polynomial factors rather than approximated.
"""
from sympy import Matrix, Rational, Symbol, sqrt, factor_list, simplify


X = Symbol("x")


def rational_matrix(block):
    return Matrix([[Rational(value) for value in row] for row in block["matrix"]])


def golden_matrix(block):
    def decode(entry):
        return Rational(entry["rational"]) + Rational(entry["sqrt5"]) * sqrt(5)
    return Matrix([[decode(value) for value in row] for row in block["matrix"]])


def serialize_factorization(poly, extension=None):
    coeff, factors = factor_list(poly.as_expr(), X, extension=extension)
    return {
        "unit": str(coeff),
        "factors": [
            {"polynomial": str(factor), "degree": int(factor.as_poly(X).degree()),
             "multiplicity": int(multiplicity)}
            for factor, multiplicity in factors
        ],
    }


def spectral_record(label, matrix, extension=None):
    n = matrix.rows
    if matrix.cols != n:
        raise AssertionError("Fourier block is not square")
    poly = matrix.charpoly(X).as_expr().expand()
    poly_obj = poly.as_poly(X)
    if poly_obj.degree() != n:
        raise AssertionError("characteristic polynomial has incorrect degree")
    trace = simplify(sum(matrix[i, i] for i in range(n)))
    if simplify(poly_obj.all_coeffs()[1] + trace) != 0:
        raise AssertionError("characteristic-polynomial trace coefficient mismatch")
    factorization = serialize_factorization(poly_obj, extension=extension)

    eigenspaces = []
    unresolved = []
    for item in factorization["factors"]:
        factor = item["polynomial"]
        factor_expr = __import__("sympy").sympify(factor)
        factor_poly = factor_expr.as_poly(X)
        if factor_poly.degree() == 1:
            coeffs = factor_poly.all_coeffs()
            eigenvalue = simplify(-coeffs[1] / coeffs[0])
            kernel = (matrix - eigenvalue * Matrix.eye(n)).nullspace()
            eigenspaces.append({
                "eigenvalue": str(eigenvalue),
                "algebraic_multiplicity": item["multiplicity"],
                "geometric_multiplicity": len(kernel),
                "basis": [[str(simplify(v)) for v in vector] for vector in kernel],
            })
        else:
            unresolved.append({
                "minimal_factor": factor,
                "degree": item["degree"],
                "algebraic_multiplicity": item["multiplicity"],
                "splitting_field": "not computed; root retained exactly by its factor",
            })

    return {
        "label": label,
        "dimension": n,
        "trace": str(trace),
        "characteristic_polynomial": str(poly_obj.as_expr()),
        "factorization": factorization,
        "eigenspaces_over_base_field": eigenspaces,
        "unresolved_root_factors": unresolved,
    }


def galois_conjugate_expression(expression):
    return simplify(expression.subs(sqrt(5), -sqrt(5)))


def audit():
    from audits.t284_h3_q6_noncentral_fourier_blocks import audit as audit284
    from audits.t285_h3_q6_golden_fourier_blocks import audit as audit285

    rational = audit284()["blocks"]
    golden = audit285()["blocks"]
    if len(rational) != 4 or len(golden) != 4:
        raise AssertionError("expected four rational and four golden-field blocks")

    records = []
    for block in rational:
        records.append(spectral_record(
            f"{block['irrep']}_{block['C2_sign']}", rational_matrix(block)
        ))
    for block in golden:
        records.append(spectral_record(
            f"{block['irrep']}_{block['C2_sign']}", golden_matrix(block),
            extension=sqrt(5),
        ))

    # The two A5 3-dimensional representations are Galois conjugate.
    golden_by_label = {r["label"]: r for r in records if r["dimension"] == 3}
    galois_checks = {}
    for sign in ("+", "-"):
        left = golden_by_label[f"3_{sign}"]["characteristic_polynomial"]
        right = golden_by_label[f"3'_{sign}"]["characteristic_polynomial"]
        left_expr = __import__("sympy").sympify(left)
        right_expr = __import__("sympy").sympify(right)
        galois_checks[sign] = simplify(
            galois_conjugate_expression(left_expr) - right_expr
        ) == 0
    if not all(galois_checks.values()):
        raise AssertionError(f"Galois-conjugate characteristic polynomials disagree: {galois_checks}")

    return {
        "group": "H3 = A5 x C2",
        "input_certificates": ["T284", "T285"],
        "arithmetic": "exact over Q and Q(sqrt(5)); no floating-point arithmetic",
        "blocks": records,
        "galois_conjugate_3d_characteristic_polynomials": galois_checks,
        "scope": {
            "characteristic_polynomials": "EXACT_CERTIFICATE",
            "factorization_over_Q_or_Qsqrt5": "EXACT_CERTIFICATE",
            "eigenspaces_for_linear_factors_over_base_field": "EXACT_CERTIFICATE",
            "splitting_fields_for_higher_degree_factors": "OPEN",
            "eigenspaces_over_splitting_fields": "OPEN",
            "PSU_Anti_Twin_filter": "OPEN",
        },
        "status": "EXACT_BASE_FIELD_SPECTRAL_CERTIFICATE",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))

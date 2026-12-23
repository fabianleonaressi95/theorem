"""T288: exact Galois groups of the rational quartic spectral factors.

The input is T286's exact factorization of the four rational Fourier blocks.
Every degree-four factor is irreducible over Q and separable (T287). SymPy's
exact number-field routine computes its permutation Galois group over Q.
For an irreducible separable polynomial, the order of this group is the
degree of its splitting field over Q.

This task does not compute splitting fields of the Q(sqrt(5)) cubic blocks,
nor eigenvectors over any splitting field.
"""
from sympy import Poly, Symbol, sympify
from sympy.polys.numberfields import galois_group

X = Symbol("x")


def exact_rational_quartic_record(label, factor_record):
    expr = sympify(factor_record["polynomial"], locals={"x": X})
    poly = Poly(expr, X, domain="QQ")
    if poly.degree() != 4:
        raise AssertionError(f"{label}: expected a quartic factor")
    if not poly.is_irreducible:
        raise AssertionError(f"{label}: quartic factor is reducible over Q")

    group, alternate = galois_group(poly)
    if not group.is_transitive():
        raise AssertionError(f"{label}: irreducible quartic has non-transitive Galois action")
    order = int(group.order())
    if order not in (4, 8, 12, 24):
        raise AssertionError(f"{label}: unexpected transitive quartic Galois-group order {order}")

    return {
        "block": label,
        "polynomial": str(poly.as_expr()),
        "degree": 4,
        "coefficient_field": "Q",
        "irreducible_over_Q": True,
        "galois_group_order": order,
        "galois_group_generators": [str(generator) for generator in group.generators],
        "galois_group_abelian": bool(group.is_abelian),
        "galois_group_solvable": bool(group.is_solvable),
        "transitive_action": True,
        "splitting_field_degree_over_Q": order,
        "alternate_group_flag": bool(alternate),
    }


def audit():
    from audits.t286_h3_q6_exact_spectral_decomposition import audit as t286_audit
    from audits.t287_h3_q6_sturm_galois_audit import audit as t287_audit

    spectral = t286_audit()
    sturm = t287_audit()
    sturm_by_label = {item["label"]: item for item in sturm["blocks"]}

    records = []
    for block in spectral["blocks"]:
        # T286 labels coefficient fields implicitly by construction: its
        # four rational blocks have dimensions 4 and 5, while the four
        # Q(sqrt(5)) blocks have dimension 3. Do not expect a field key
        # that T286 does not serialize.
        if block["dimension"] == 3:
            continue
        if block["dimension"] not in (4, 5):
            raise AssertionError(f"unexpected T286 block dimension: {block['dimension']}")
        sturm_record = sturm_by_label[block["label"]]
        if not sturm_record["squarefree"]:
            raise AssertionError(f"{block['label']}: T287 did not certify square-freeness")
        for factor in block["factorization"]["factors"]:
            if factor["degree"] == 4:
                records.append(exact_rational_quartic_record(block["label"], factor))

    if len(records) != 4:
        raise AssertionError(f"expected four rational quartic factors, got {len(records)}")

    return {
        "input_certificates": ["T286", "T287"],
        "arithmetic": "exact over Q; no floating-point arithmetic",
        "quartic_factors": records,
        "scope": {
            "irreducibility_over_Q": "EXACT_CERTIFICATE",
            "permutation_galois_groups_over_Q": "EXACT_CERTIFICATE",
            "splitting_field_degrees_over_Q": "EXACT_CERTIFICATE",
            "explicit_splitting_field_generators": "OPEN",
            "Qsqrt5_cubic_splitting_fields": "OPEN",
            "eigenvectors_over_splitting_fields": "OPEN",
            "PSU_Anti_Twin_filter": "OPEN",
        },
        "status": "EXACT_RATIONAL_QUARTIC_GALOIS_CERTIFICATE",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))

"""T291: exact characteristic polynomials of the two T279-bis DH degree-five blocks.

The matrices are integer-coordinate matrices in the A5 augmentation basis
(e_i-e_6). Their invariant Gram matrix is G=I+11^T. We verify G B is
symmetric exactly, then compute det(xI-B) over Z, its factorization,
discriminant, and exact rational isolating intervals for all real roots.
"""
from __future__ import annotations

import json
import sympy as sp

from audits.t279bis_dh5_cartan_restriction import audit as t279bis_audit


def gram_matrix(n=5):
    return sp.eye(n) + sp.ones(n, n)


def serialize_rational(value):
    value = sp.Rational(value)
    return f"{value.p}/{value.q}"


def root_intervals(poly, eps):
    intervals = sp.polys.polytools.intervals(poly, eps=eps)
    return [
        {
            "lower": serialize_rational(interval[0][0]),
            "upper": serialize_rational(interval[0][1]),
            "multiplicity": int(interval[1]),
        }
        for interval in intervals
    ]


def block_certificate(raw_matrix, sign):
    x = sp.Symbol("x")
    B = sp.Matrix(raw_matrix)
    G = gram_matrix(5)
    GB = G * B

    if B.shape != (5, 5):
        raise AssertionError(f"C2={sign}: expected a 5x5 matrix")
    if any(not entry.is_Integer for entry in B):
        raise AssertionError(f"C2={sign}: matrix entries are not integers")
    if GB != GB.T:
        raise AssertionError(f"C2={sign}: exact G-self-adjointness failed")
    if G.det() != 6:
        raise AssertionError("Unexpected augmentation Gram determinant")

    p = B.charpoly(x).as_poly()
    if not all(c.is_Integer for c in p.all_coeffs()):
        raise AssertionError(f"C2={sign}: characteristic polynomial not integral")

    factor_coeff, factors = sp.factor_list(p.as_expr(), x)
    factorization = {
        "unit": str(factor_coeff),
        "factors": [
            {"polynomial": str(factor), "exponent": int(power)}
            for factor, power in factors
        ],
    }
    disc = sp.discriminant(p.as_expr(), x)

    # The normalized class-average block is B/90. Its characteristic
    # polynomial is det(xI-B/90)=det(90xI-B)/90^5, exactly over Q.
    p_avg_expr = sp.cancel(p.as_expr().subs(x, 90*x) / sp.Integer(90)**5)
    p_avg = sp.Poly(p_avg_expr, x, domain=sp.QQ)

    intervals = root_intervals(p, sp.Rational(1, 10**12))
    if sum(row["multiplicity"] for row in intervals) != 5:
        raise AssertionError(f"C2={sign}: exact real-root isolation did not find five roots")

    numeric_roots = [
        {"real": float(sp.re(root)), "imag": float(sp.im(root))}
        for root in sp.nroots(p, n=40, maxsteps=200)
    ]
    normalized_numeric_roots = [
        {"real": float(sp.re(root) / 90), "imag": float(sp.im(root) / 90)}
        for root in sp.nroots(p, n=40, maxsteps=200)
    ]
    exact_rank = int(B.rank())
    exact_nullity = 5 - exact_rank
    inertia = {"negative": 0, "zero": 0, "positive": 0}
    for interval in intervals:
        lo = sp.Rational(interval["lower"])
        hi = sp.Rational(interval["upper"])
        multiplicity = interval["multiplicity"]
        if lo == hi == 0:
            inertia["zero"] += multiplicity
        elif hi < 0:
            inertia["negative"] += multiplicity
        elif lo > 0:
            inertia["positive"] += multiplicity
        else:
            raise AssertionError(f"C2={sign}: root interval crosses zero")
    if inertia["zero"] != exact_nullity:
        raise AssertionError(f"C2={sign}: spectral zero multiplicity disagrees with exact nullity")
    return {
        "C2_sign": sign,
        "matrix": [[int(B[i, j]) for j in range(5)] for i in range(5)],
        "gram_matrix": [[int(G[i, j]) for j in range(5)] for i in range(5)],
        "gram_determinant": int(G.det()),
        "self_adjointness": "EXACT: G B = (G B)^T",
        "raw_characteristic_polynomial": str(p.as_expr()),
        "raw_coefficients_descending": [int(c) for c in p.all_coeffs()],
        "factorization_over_Q": factorization,
        "discriminant": str(disc),
        "square_free": bool(sp.gcd(p, p.diff()).degree() == 0),
        "normalized_class_average_characteristic_polynomial": str(p_avg.as_expr()),
        "normalized_coefficients_descending": [serialize_rational(c) for c in p_avg.all_coeffs()],
        "exact_real_root_isolating_intervals": intervals,
        "numerical_roots_for_display_only": numeric_roots,
        "trace": int(sp.trace(B)),
        "determinant": int(B.det()),
        "exact_rank": exact_rank,
        "exact_nullity": exact_nullity,
        "inertia": inertia,
        "normalized_class_average_numerical_roots_for_display_only": normalized_numeric_roots,
        "status": "EXACT_CHARACTERISTIC_POLYNOMIAL_AND_STURM_ISOLATION",
    }


def audit():
    result = t279bis_audit()
    blocks = {
        row["C2_sign"]: row["DH_block_raw_integer_matrix"]
        for row in result["fourier_blocks"]
    }
    certificates = [
        block_certificate(blocks[sign], sign) for sign in ("+", "-")
    ]
    return {
        "task": "T291_EXACT_DH5_CHARACTERISTIC_POLYNOMIALS",
        "source": "T279-bis exact integer degree-five Fourier blocks",
        "operator_normalization": "The original class average is B/90; both raw and normalized characteristic polynomials are given exactly.",
        "basis_metric": "G=I_5+11^T for augmentation basis e_i-e_6",
        "blocks": certificates,
        "interpretation": [
            "The characteristic polynomials and rational root isolating intervals are exact.",
            "The decimal roots are display approximations only.",
            "The two C2 sectors remain distinct.",
            "This does not identify either finite spectrum with the D5-IV radial spectrum: the latter is a numerical FEM spectrum with its own operator and scale.",
            "No D5-Q6 intertwiner, spectral identity, physical coupling, or alpha_em derivation is claimed.",
        ],
        "epistemic_status": {
            "integer_matrices": "EXACT_CERTIFICATE inherited from T279-bis",
            "characteristic_polynomials": "EXACT_CERTIFICATE over Z",
            "factorization_and_discriminants": "EXACT_CERTIFICATE over Q",
            "root_isolating_intervals": "EXACT_CERTIFICATE via rational Sturm isolation",
            "decimal_roots": "NUMERIC",
            "D5_IV_comparison": "OPEN beyond the affine-normalized partial heat-trace comparison T290",
        },
        "status": "PASS_T291_EXACT_DH5_CHARACTERISTIC_POLYNOMIALS",
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))

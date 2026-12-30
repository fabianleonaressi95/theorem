#!/usr/bin/env python3
"""Exact Q6 endpoint inertia from integer characteristic polynomials.

For a rational symmetric matrix M, clear denominators by a positive integer d
and set B=d*M.  FLINT computes chi_{-B}(x)=det(xI+B) exactly over Z.
Because B is real symmetric, every root is real.  Descartes' rule is exact
for real-rooted polynomials: sign variations of chi_{-B} count its positive
roots with multiplicity, hence the negative eigenvalues of B and M.
The multiplicity of the zero root is the nullity.  This avoids rational
Schur-complement coefficient explosion while remaining an exact certificate.
"""
from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path

import sympy as sp
from flint import fmpz_mat

import q6_freudenthal_ab_exact_audit as geometry
import q6_freudenthal_ab_exact_inertia as endpoint

EPS = endpoint.EPS
MU = endpoint.MU
EXPECTED_NEGATIVE = {
    ("A", 0): 7,
    ("A", 1): 6,
    ("B", 0): 6,
    ("B", 1): 7,
}


def degree_one_coordinate_split(vectors):
    edges = geometry.SIMPLICES[1]
    bases = [geometry.local_basis(vectors, geometry.support(edge))
             for edge in edges]
    scalar, directional = [], []
    offset = 0
    e0 = sp.Matrix([1, 0, 0, 0])
    for basis in bases:
        assert basis[:, 0] == e0
        assert all(basis[0, j] == 0 for j in range(1, basis.cols))
        scalar.append(offset)
        directional.extend(range(offset + 1, offset + basis.cols))
        offset += basis.cols
    return scalar, directional, offset


def sign_variations(coefficients):
    """Count sign changes, ignoring zero coefficients."""
    signs = [1 if c > 0 else -1 for c in coefficients if c]
    return sum(a != b for a, b in zip(signs, signs[1:]))


def exact_characteristic_inertia(matrix, label):
    matrix = sp.SparseMatrix(matrix)
    n, m = matrix.shape
    if n != m:
        raise ValueError(f"{label}: matrix is not square")
    if (matrix - matrix.T).nnz() != 0:
        raise ValueError(f"{label}: matrix is not exactly symmetric")

    entries = matrix.todok()
    denominator = 1
    rational_entries = {}
    for (i, j), value in entries.items():
        q = sp.Rational(value)
        if q:
            rational_entries[(i, j)] = q
            denominator = math.lcm(denominator, int(q.q))

    # Positive scaling preserves inertia.  Construct the exact integer matrix.
    flat = [0] * (n * n)
    for (i, j), q in rational_entries.items():
        flat[i * n + j] = int(q.p) * (denominator // int(q.q))
    integer_matrix = fmpz_mat(n, n, flat)

    # chi_{-B}(x) = det(x I + B); its positive roots correspond to
    # negative eigenvalues of B.  B is exactly symmetric by construction.
    characteristic = (-integer_matrix).charpoly()
    coefficients = [int(c) for c in characteristic.coeffs()]
    if len(coefficients) != n + 1 or coefficients[-1] != 1:
        raise ArithmeticError(f"{label}: invalid monic characteristic polynomial")

    zero = 0
    while zero < len(coefficients) and coefficients[zero] == 0:
        zero += 1
    if zero > n:
        raise ArithmeticError(f"{label}: zero characteristic polynomial")
    negative = sign_variations(coefficients[zero:])
    positive = n - negative - zero
    if min(positive, negative, zero) < 0 or positive + negative + zero != n:
        raise ArithmeticError(f"{label}: invalid inertia count")

    coeff_text = ",".join(str(c) for c in coefficients)
    return {
        "label": label,
        "dimension": n,
        "rational_denominator_cleared_by_positive_scale": str(denominator),
        "integer_matrix_exactly_symmetric": True,
        "characteristic_polynomial": "det(x I + d M), computed exactly by FLINT",
        "characteristic_polynomial_degree": int(characteristic.degree()),
        "characteristic_polynomial_coefficients_low_to_high": [str(c) for c in coefficients],
        "characteristic_polynomial_coefficients_sha256": hashlib.sha256(
            coeff_text.encode("ascii")).hexdigest(),
        "coefficient_sign_variations": negative,
        "zero_root_multiplicity": zero,
        "positive": int(positive),
        "negative": int(negative),
        "zero": int(zero),
        "method": "exact integer characteristic polynomial + Descartes exactness for real-rooted polynomials",
        "exactness_basis": (
            "B=dM is symmetric over Z; all roots of det(xI+B) are real. "
            "For a real-rooted polynomial, Descartes sign variations equal "
            "the number of positive roots with multiplicity."
        ),
    }


def main():
    report = {
        "status": "RUNNING",
        "method": "exact characteristic-polynomial inertia over Z using FLINT",
        "coefficient_field": "Q",
        "matrix": "K=G1*D0*G0^{-1}*D0.T*G1 + D1.T*G2*D1; M=K-mu*G1",
        "parameters": {
            "epsilon": [str(x) for x in EPS],
            "mu": [str(x) for x in MU],
        },
        "structural_split": {
            "scalar_channel_dimension": 592,
            "directional_channel_dimensions": {"A": 1128, "B": 1120},
            "cross_blocks_checked_exactly_zero": True,
        },
        "cases": {},
        "scalar_cache": {},
    }
    scalar_cache = {}

    for label, vectors in (("A", geometry.A), ("B", geometry.B)):
        report["cases"][label] = []
        scalar_indices, directional_indices, dimension = degree_one_coordinate_split(vectors)
        expected_dimension = 1720 if label == "A" else 1712
        assert dimension == expected_dimension
        assert len(scalar_indices) == 592
        assert len(directional_indices) == expected_dimension - 592

        for endpoint_index, (eps, mu) in enumerate(zip(EPS, MU)):
            print(f"ASSEMBLE {label} endpoint={endpoint_index} eps={eps} mu={mu}", flush=True)
            full, n = endpoint.build_pencil(vectors, eps, mu)
            assert n == dimension
            full = sp.SparseMatrix(full)
            scalar = full.extract(scalar_indices, scalar_indices)
            directional = full.extract(directional_indices, directional_indices)
            cross_sd = full.extract(scalar_indices, directional_indices)
            cross_ds = full.extract(directional_indices, scalar_indices)
            assert cross_sd.nnz() == 0 and cross_ds.nnz() == 0

            normalized_scalar = scalar.applyfunc(lambda x: sp.Rational(x) / (1 + eps))
            scalar_key = str(mu)
            if scalar_key not in scalar_cache:
                print(f"CHARPOLY scalar mu={mu} dimension=592", flush=True)
                scalar_cache[scalar_key] = exact_characteristic_inertia(
                    normalized_scalar, f"universal_scalar_mu_{scalar_key}")
            else:
                # The scalar block is independent of epsilon and configuration.
                assert normalized_scalar == scalar_cache[scalar_key]["_matrix"]
            if "_matrix" not in scalar_cache[scalar_key]:
                scalar_cache[scalar_key]["_matrix"] = normalized_scalar

            print(f"CHARPOLY directional {label} endpoint={endpoint_index} dimension={directional.rows}", flush=True)
            directional_result = exact_characteristic_inertia(
                directional, f"{label}_directional_endpoint_{endpoint_index}")

            scalar_result = scalar_cache[scalar_key]
            negative = scalar_result["negative"] + directional_result["negative"]
            positive = scalar_result["positive"] + directional_result["positive"]
            zero = scalar_result["zero"] + directional_result["zero"]
            assert zero == 0
            assert negative == EXPECTED_NEGATIVE[(label, endpoint_index)], (
                label, endpoint_index, negative, EXPECTED_NEGATIVE[(label, endpoint_index)])

            report["cases"][label].append({
                "epsilon": str(eps),
                "mu": str(mu),
                "dimension": n,
                "component_dimensions": {
                    "universal_scalar": len(scalar_indices),
                    "configuration_directional": len(directional_indices),
                },
                "cross_block_nnz": 0,
                "scalar_characteristic_inertia": {
                    k: v for k, v in scalar_result.items() if k != "_matrix"
                },
                "directional_characteristic_inertia": directional_result,
                "total_inertia": {
                    "positive": positive,
                    "negative": negative,
                    "zero": zero,
                },
                "expected_negative_count_verified": True,
            })
            print(f"PASS {label} endpoint={endpoint_index} inertia=({positive},{negative},{zero})", flush=True)

    report["scalar_cache"] = {
        key: {k: v for k, v in value.items() if k != "_matrix"}
        for key, value in scalar_cache.items()
    }
    report["status"] = "EXACT_CERTIFICATE"
    report["crossing_existence"] = (
        "EXACT_BY_CONTINUITY: endpoint inertias give opposite first-positive "
        "eigenvalue ordering for A and B; H is positive definite since epsilon<1"
    )
    report["uniqueness"] = "OPEN: endpoint inertia alone does not prove a unique crossing"
    out = Path("audits/Q6_FREUDENTHAL_AB_CHARPOLY_INERTIA.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in report.items() if k not in ("cases", "scalar_cache")}, indent=2), flush=True)


if __name__ == "__main__":
    main()

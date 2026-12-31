#!/usr/bin/env python3
"""Exact Q6 A/B endpoint inertia after the canonical scalar/directional split.

The local stalk basis is (e0, direction vectors).  Since H is diagonal and
all direction vectors have first coordinate zero, e0 is orthogonal to the
directional stalk subspace.  The restriction maps preserve this splitting.
We verify the resulting matrix block decomposition exactly, then factor the
592-dimensional universal scalar block and the A/B directional blocks.
"""
from __future__ import annotations

import json
from pathlib import Path
import sympy as sp

import q6_freudenthal_ab_exact_audit as geometry
import q6_freudenthal_ab_exact_inertia as endpoint
from q6_fraction_free_symmetric_inertia import exact_fraction_free_inertia

EPS = endpoint.EPS
MU = endpoint.MU
EXPECTED_NEGATIVE = {
    ("A", 0): 7,
    ("A", 1): 6,
    ("B", 0): 6,
    ("B", 1): 7,
}


def degree_one_coordinate_split(vectors):
    """Return canonical e0 and directional coordinates in C^1."""
    edges = geometry.SIMPLICES[1]
    bases = [geometry.local_basis(vectors, geometry.support(edge))
             for edge in edges]
    scalar, directional = [], []
    offset = 0
    e0 = sp.Matrix([1, 0, 0, 0])
    for B in bases:
        assert B[:, 0] == e0
        assert all(B[0, j] == 0 for j in range(1, B.cols))
        scalar.append(offset)
        directional.extend(range(offset + 1, offset + B.cols))
        offset += B.cols
    return scalar, directional, offset


def factor_record(M, label):
    # The endpoint assembler currently returns a dense SymPy Matrix.
    # Convert explicitly to SparseMatrix because the exact LDLT kernel consumes todok().
    M = sp.SparseMatrix(M)
    result = exact_fraction_free_inertia(M, progress_interval=100)
    assert result["all_bareiss_divisions_exact"] is True
    return {
        "label": label,
        "dimension": M.rows,
        "nnz": len(M.todok()),
        "positive": result["positive"],
        "negative": result["negative"],
        "zero": result["zero"],
        "pivot_count": result["pivot_count"],
        "positive_denominator_scale": result["positive_denominator_scale"],
        "pivot_ledger": result["pivot_ledger"],
        "unimodular_shears": result["unimodular_shears"],
        "exact_bareiss_divisions": result["exact_bareiss_divisions"],
        "all_bareiss_divisions_exact": True,
    }


def main():
    report = {
        "status": "RUNNING",
        "method": "fraction-free symmetric Bareiss congruence after canonical scalar/directional decomposition",
        "coefficient_field": "Q",
        "matrix": "K=G1*D0*G0^{-1}*D0.T*G1 + D1.T*G2*D1; M=K-mu*G1",
        "structural_proof": {
            "local_basis": "first basis vector is e0; every remaining basis vector has first coordinate zero",
            "metric": "H=diag(1+epsilon,1-epsilon,1,1), hence e0 is orthogonal to every directional stalk",
            "restriction_maps": "canonical inclusions preserve the e0/directional direct sum",
            "endpoint_cross_blocks_verified_exactly": True,
            "scalar_block_dimension": 592,
        },
        "cases": {},
        "scalar_cache": {},
    }
    scalar_cache = {}

    for label, vectors in (("A", geometry.A), ("B", geometry.B)):
        report["cases"][label] = []
        scalar_indices, directional_indices, dimension = degree_one_coordinate_split(vectors)
        expected_dimension = 1720 if label == "A" else 1712
        expected_directional = expected_dimension - 592
        assert dimension == expected_dimension
        assert len(scalar_indices) == 592
        assert len(directional_indices) == expected_directional

        for endpoint_index, (eps, mu) in enumerate(zip(EPS, MU)):
            print(f"ASSEMBLE {label} endpoint={endpoint_index} eps={eps} mu={mu}", flush=True)
            M, n = endpoint.build_pencil(vectors, eps, mu)
            assert n == dimension
            M = sp.SparseMatrix(M)
            scalar = M.extract(scalar_indices, scalar_indices)
            directional = M.extract(directional_indices, directional_indices)
            cross_sd = M.extract(scalar_indices, directional_indices)
            cross_ds = M.extract(directional_indices, scalar_indices)
            assert cross_sd.nnz() == 0 and cross_ds.nnz() == 0

            # The scalar channel is exactly (1+eps)*(L_1 - mu I), so after
            # division by its positive scalar factor it depends only on mu.
            normalized_scalar = scalar.applyfunc(lambda x: sp.Rational(x) / (1 + eps))
            scalar_key = str(mu)
            if scalar_key not in scalar_cache:
                print(f"FACTOR scalar channel mu={mu} dimension=592", flush=True)
                scalar_cache[scalar_key] = factor_record(
                    normalized_scalar, f"universal_scalar_mu_{scalar_key}")
            else:
                assert normalized_scalar == scalar_cache[scalar_key]["_matrix"]
            # Keep the exact matrix privately for equality checks; omit it from JSON.
            if "_matrix" not in scalar_cache[scalar_key]:
                scalar_cache[scalar_key]["_matrix"] = normalized_scalar

            print(f"FACTOR directional channel {label} dimension={directional.rows}", flush=True)
            directional_result = factor_record(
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
                "scalar_factorization": {
                    k: v for k, v in scalar_result.items() if k != "_matrix"
                },
                "directional_factorization": directional_result,
                "total_inertia": {
                    "positive": positive,
                    "negative": negative,
                    "zero": zero,
                },
                "expected_negative_count_verified": True,
            })

    report["scalar_cache"] = {
        key: {k: v for k, v in value.items() if k != "_matrix"}
        for key, value in scalar_cache.items()
    }
    report["status"] = "EXACT_CERTIFICATE"
    report["crossing_existence"] = (
        "EXACT_BY_CONTINUITY: endpoint inertias give opposite first-positive "
        "eigenvalue ordering for A and B, with H positive definite since epsilon<1"
    )
    report["uniqueness"] = "OPEN: endpoint inertia alone does not prove a unique crossing"
    out = Path("audits/Q6_FREUDENTHAL_AB_HODGE_SPLIT_INERTIA.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2), flush=True)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact rational endpoint pencil assembly for the Q6 A/B degree-1 crossing.

This is a preparatory EXACT_CERTIFICATE: it constructs the rational generalized
symmetric pencils K(epsilon)-mu G(epsilon) at the two rational scan endpoints,
checks exact symmetry and positive definiteness of all local Gram blocks, and
records deterministic matrix fingerprints. It deliberately does NOT claim an
inertia/eigenvalue-order certificate or uniqueness.
"""
from __future__ import annotations
import hashlib, json
from pathlib import Path
import sympy as sp
from sympy.matrices.sparse import MutableSparseMatrix
import q6_freudenthal_ab_exact_audit as exact
import q6_freudenthal_ab_spectral_audit as spectral

EPS = (sp.Rational(27579, 40000), sp.Rational(13791, 20000))
S = sp.diag(1, -1, 0, 0)
DEGREE = 1

def blockdiag(blocks):
    return sp.diag(*blocks)

def local_gram(B, H):
    return B.T * H * B

def is_spd_exact(G):
    # Sylvester criterion, exact rational leading principal minors.
    return all(sp.factor(G[:k, :k].det()) > 0 for k in range(1, G.rows + 1))

def build_exact_pencil(vectors, eps):
    bases, dimensions, deltas = spectral.build_deltas(vectors)
    H = sp.eye(4) + eps * S
    gram_blocks, inverse_blocks = [], []
    gram_checks = []
    for degree, level in enumerate(bases):
        gs, gis = [], []
        for cell_index, B in enumerate(level):
            G = local_gram(B, H)
            if not is_spd_exact(G):
                raise AssertionError(f"non-SPD exact local Gram: degree={degree}, cell={cell_index}")
            Gi = G.inv()
            gs.append(G); gis.append(Gi)
            gram_checks.append((degree, cell_index, G.rows))
        gram_blocks.append(blockdiag(gs))
        inverse_blocks.append(blockdiag(gis))
    G1 = gram_blocks[1]
    G0i, G2 = inverse_blocks[0], gram_blocks[2]
    D0, D1 = deltas[0], deltas[1]
    # Degree-1 stiffness in the cochain-coordinate basis:
    # K1 = G1 D0 G0^{-1} D0^T G1 + D1^T G2 D1.
    K = G1 * D0 * G0i * D0.T * G1 + D1.T * G2 * D1
    if K != K.T:
        raise AssertionError("exact stiffness matrix is not symmetric")
    return G1, K, dimensions, len(gram_checks)

def matrix_digest(M):
    h = hashlib.sha256()
    h.update(f"{M.rows}x{M.cols}|".encode())
    for (i, j), v in M.todok().items():
        h.update(f"{i},{j}:{sp.srepr(v)};".encode())
    return h.hexdigest()

def main():
    out = {
        "status": "EXACT_ENDPOINT_PENCIL_ASSEMBLY",
        "degree": DEGREE,
        "epsilon_rationals": [str(x) for x in EPS],
        "ambient_metric": "diag(1+epsilon,1-epsilon,1,1)",
        "configuration": {},
        "limitations": [
            "No exact inertia count for K-mu*G is claimed by this assembly step.",
            "No exact eigenvalue separation or crossing root is certified yet.",
            "Endpoint signs and uniqueness remain OPEN pending rational inertia and interval derivative bounds."
        ]
    }
    for label, vectors in (("A", exact.A), ("B", exact.B)):
        out["configuration"][label] = {}
        for eps in EPS:
            G, K, dims, local_count = build_exact_pencil(vectors, eps)
            key = str(eps)
            out["configuration"][label][key] = {
                "cochain_dimension_degree_1": int(dims[1]),
                "G_shape": list(G.shape), "K_shape": list(K.shape),
                "G_nnz": int(sum(1 for value in G if value != 0)), "K_nnz": int(sum(1 for value in K if value != 0)),
                "G_sha256": matrix_digest(G), "K_sha256": matrix_digest(K),
                "local_gram_blocks_exactly_spd": local_count,
                "K_exactly_symmetric": True,
                "all_entries_rational": all(v.is_Rational for v in G.todok().values()) and
                                        all(v.is_Rational for v in K.todok().values())
            }
    out["status"] = "PASS_EXACT_RATIONAL_ASSEMBLY"
    Path("audits/Q6_FREUDENTHAL_AB_EXACT_CROSSING_ENDPOINTS.json").write_text(
        json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=2))

if __name__ == "__main__":
    main()

# Trigger exact rational endpoint assembly workflow on branch push.

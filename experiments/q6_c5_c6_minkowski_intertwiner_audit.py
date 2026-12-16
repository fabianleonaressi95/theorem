#!/usr/bin/env python3
"""Exact cyclotomic C5 x C6 action and Minkowski intertwining audit.

The cyclotomic module Z[zeta_30] has rank phi(30)=8. This is deliberately
kept distinct from the separate 6D -> 3D+3D golden projection of Q6.
"""
from __future__ import annotations

import json
import math
import numpy as np

# Phi_30(x) = x^8 + x^7 - x^5 - x^4 - x^3 + x + 1.
# Columns encode multiplication by x in the power basis 1,x,...,x^7.
C = np.zeros((8, 8), dtype=np.int64)
for j in range(7):
    C[j + 1, j] = 1
C[:, 7] = np.array([-1, -1, 0, 1, 1, 1, 0, -1], dtype=np.int64)
I8 = np.eye(8, dtype=np.int64)

def ipow(M: np.ndarray, n: int) -> np.ndarray:
    out = I8.copy()
    base = M.copy()
    while n:
        if n & 1:
            out = out @ base
        base = base @ base
        n >>= 1
    return out

def minkowski_matrix() -> np.ndarray:
    # One representative from each conjugate pair in (Z/30Z)^*.
    embeddings = (1, 7, 11, 13)
    B = np.zeros((8, 8), dtype=float)
    for j, a in enumerate(embeddings):
        for k in range(8):
            theta = 2.0 * math.pi * a * k / 30.0
            B[2*j, k] = math.cos(theta)
            B[2*j+1, k] = math.sin(theta)
    return B

def block_rotation(m: int) -> np.ndarray:
    D = np.zeros((8, 8), dtype=float)
    for j, a in enumerate((1, 7, 11, 13)):
        theta = 2.0 * math.pi * a * m / 30.0
        c, s = math.cos(theta), math.sin(theta)
        D[2*j:2*j+2, 2*j:2*j+2] = ((c, -s), (s, c))
    return D

def main() -> None:
    # zeta_5 = zeta_30^6; zeta_6 = zeta_30^5.
    G5 = ipow(C, 6)
    G6 = ipow(C, 5)
    B = minkowski_matrix()
    D5, D6 = block_rotation(6), block_rotation(5)
    product = G5 @ G6

    checks = {
        "cyclotomic_polynomial_relation": np.array_equal(ipow(C, 8) + ipow(C, 7) - ipow(C, 5) - ipow(C, 4) - ipow(C, 3) + C + I8, np.zeros((8, 8), dtype=np.int64)),
        "zeta30_order_30": np.array_equal(ipow(C, 30), I8),
        "C5_generator_order_5": np.array_equal(ipow(G5, 5), I8) and all(not np.array_equal(ipow(G5, k), I8) for k in range(1, 5)),
        "C6_generator_order_6": np.array_equal(ipow(G6, 6), I8) and all(not np.array_equal(ipow(G6, k), I8) for k in range(1, 6)),
        "C5_C6_commute_exactly": np.array_equal(G5 @ G6, G6 @ G5),
        "product_order_30": np.array_equal(ipow(product, 30), I8) and all(not np.array_equal(ipow(product, k), I8) for k in (1, 2, 3, 5, 6, 10, 15)),
        "C5_minkowski_intertwining": np.linalg.norm(B @ G5 - D5 @ B, ord=np.inf) < 2e-13,
        "C6_minkowski_intertwining": np.linalg.norm(B @ G6 - D6 @ B, ord=np.inf) < 2e-13,
        "minkowski_embedding_full_rank": np.linalg.matrix_rank(B) == 8,
        "physical_internal_split_preserved": np.linalg.norm(D5[:2, 2:]) + np.linalg.norm(D5[2:, :2]) + np.linalg.norm(D6[:2, 2:]) + np.linalg.norm(D6[2:, :2]) < 1e-14,
    }
    checks = {k: bool(v) for k, v in checks.items()}
    result = {
        "status": "PASS" if all(checks.values()) else "FAIL",
        "checks": checks,
        "field": "Q(zeta_30) = Q(zeta_15)",
        "degree": 8,
        "integer_module": "Z[zeta_30], power basis 1,zeta,...,zeta^7",
        "actions": {
            "C5_generator": "multiplication by zeta_30^6 = zeta_5",
            "C6_generator": "multiplication by zeta_30^5 = zeta_6",
            "joint_group": "C5 x C6 ~= C30",
        },
        "Minkowski_split": "R^8 = R^2_physical + R^6_internal (first conjugate pair vs remaining three)",
        "scope_limit": "Does not construct an action on the rank-6 Q6 Boolean module or an intertwiner to the separate 6D -> 3D+3D projection; does not identify the 49 modes with internal coordinates.",
        "max_intertwining_residual": {
            "C5": float(np.linalg.norm(B @ G5 - D5 @ B, ord=np.inf)),
            "C6": float(np.linalg.norm(B @ G6 - D6 @ B, ord=np.inf)),
        },
    }
    print(json.dumps(result, indent=2))
    if not all(checks.values()):
        raise SystemExit(1)

if __name__ == "__main__":
    main()

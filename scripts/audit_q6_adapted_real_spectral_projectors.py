#!/usr/bin/env python3
"""Exact factor-level audit of real-split spectral projectors for K tensor K.

The projectors are R-linear after K tensor_Q R ~= R^8. They are not claimed
to be Q-rational endomorphisms of the original coefficient lattice.
"""
import json
from pathlib import Path
import sympy as sp

PRIMES = (2, 3, 5)
N = 8
I = sp.eye(N)

# Subset-mask basis: 1, sqrt2, sqrt3, sqrt6, sqrt5, sqrt10, sqrt15, sqrt30.
d = [
    sp.prod(PRIMES[j] for j in range(3) if (mask >> j) & 1)
    for mask in range(N)
]
basis = ["1"] + [
    "sqrt(" + str(d[mask]) + ")" for mask in range(1, N)
]
E = sp.Matrix([
    [(-1) ** ((g & mask).bit_count()) * sp.sqrt(d[mask])
     for mask in range(N)]
    for g in range(N)
])
E_inv = sp.diag(*[sp.Rational(1, 8) / d[mask]
                  for mask in range(N)]) * E.T

def multiplication_by_sqrt(bit):
    M = sp.zeros(N)
    for mask in range(N):
        M[mask ^ (1 << bit), mask] = (
            PRIMES[bit] if (mask >> bit) & 1 else 1
        )
    return M

ops = {
    "sqrt2": multiplication_by_sqrt(0),
    "sqrt3": multiplication_by_sqrt(1),
    "sqrt5": multiplication_by_sqrt(2),
}
ops["phi"] = (I + ops["sqrt5"]) / 2

# The embedding matrix is exactly invertible; each field multiplication
# operator is diagonal in the eight real embeddings.
checks = {
    "E_Einv_identity": sp.simplify(E * E_inv) == I,
    "Einv_E_identity": sp.simplify(E_inv * E) == I,
}
diagonal_data = {}
for name, L in ops.items():
    conjugate = sp.simplify(E * L * E_inv)
    diagonal_data[name] = {
        "is_diagonal": bool(conjugate.is_diagonal()),
        "diagonal_entries": [str(sp.simplify(conjugate[i, i]))
                             for i in range(N)],
    }
    checks[name + "_diagonalized"] = bool(conjugate.is_diagonal())

# Select one reference real embedding and its seven-element complement.
D0 = sp.diag(1, 0, 0, 0, 0, 0, 0, 0)
D1 = I - D0
A0 = sp.simplify(E_inv * D0 * E)
A1 = sp.simplify(E_inv * D1 * E)
checks.update({
    "A0_idempotent": sp.simplify(A0 * A0 - A0) == sp.zeros(N),
    "A1_idempotent": sp.simplify(A1 * A1 - A1) == sp.zeros(N),
    "A0A1_zero": sp.simplify(A0 * A1) == sp.zeros(N),
    "A0_plus_A1_identity": sp.simplify(A0 + A1) == I,
    "rank_A0_one": A0.rank() == 1,
    "rank_A1_seven": A1.rank() == 7,
})
# Tensor products of these factor projectors have product ranks.
ranks = {
    "P0": A0.rank() * A0.rank(),
    "PL": A1.rank() * A0.rank(),
    "PR": A0.rank() * A1.rank(),
    "PM": A1.rank() * A1.rank(),
}
checks["tensor_ranks_1_7_7_49"] = ranks == {
    "P0": 1, "PL": 7, "PR": 7, "PM": 49
}

result = {
    "title": "Q6 adapted real-spectral projectors for the multiquadratic tensor algebra",
    "field": "K=Q(sqrt(2),sqrt(3),sqrt(5))",
    "basis_subset_mask_order": basis,
    "embedding_matrix": "E[g,S]=(-1)^popcount(g&S)*sqrt(d_S)",
    "embedding_inverse": "E^(-1)=diag(1/(8*d_S))*E^T",
    "factor_projectors": {
        "A0": "E^(-1) diag(1,0,0,0,0,0,0,0) E",
        "A1": "I-A0"
    },
    "tensor_projectors": {
        "P0": "A0 tensor A0",
        "PL": "A1 tensor A0",
        "PR": "A0 tensor A1",
        "PM": "A1 tensor A1"
    },
    "ranks": ranks,
    "diagonalization": diagonal_data,
    "checks": checks,
    "all_checks_pass": all(checks.values()),
    "commutation_certificate": (
        "After real scalar extension, E tensor E simultaneously diagonalizes "
        "all L_a tensor I and I tensor L_b (a,b in K). The four projectors "
        "are pullbacks of diagonal coordinate selectors, hence commute with "
        "the full multiplication algebra."
    ),
    "metric": (
        "Orthogonality is for the pullback of the standard Euclidean metric "
        "on real embedding coordinates, not the old coefficient-space "
        "Euclidean metric."
    ),
    "noncanonical_choice": (
        "One real embedding is distinguished in each factor. Changing it "
        "permutes the 1+7+7+49 blocks."
    ),
    "status": {
        "real_split_invariance": "EXACT_CERTIFICATE",
        "Q_rational_projectors_on_original_lattice": "OPEN",
        "canonical_identification_with_uniform_J_projectors": "FALSE",
        "physical_or_optical_interpretation": "OPEN"
    }
}
Path("audits").mkdir(exist_ok=True)
Path("audits/Q6_ADAPTED_REAL_SPECTRAL_PROJECTORS.json").write_text(
    json.dumps(result, indent=2, sort_keys=True) + "\\n",
    encoding="utf-8"
)
print(json.dumps(result, indent=2, sort_keys=True))
raise SystemExit(0 if result["all_checks_pass"] else 1)

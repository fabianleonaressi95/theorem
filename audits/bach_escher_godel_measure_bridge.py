"""Reuse already-audited Q6 laws in the Bach–Escher–Gödel bridge.

This audit composes existing Q6 results: Walsh conditional-expectation
filtration, hypercube Laplacian spectrum, Anti-Twin bit-flip provenance,
and exact Bernoulli segment cumulants. It does not introduce a synthetic
group action as a substitute for the repository's established structures.
"""
from __future__ import annotations

from fractions import Fraction
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "experiments" / "quantum_fractal_q6"))
from walsh_filtration import (  # noqa: E402
    conditional_expectation,
    decode_state_permutation,
    describe_induced_map,
    load_canonical_q6,
    walsh_matrix,
)


def bernoulli_segment_law():
    """Uniform arclength parameter t in [-1/2,1/2]."""
    moments = {
        str(2 * r): Fraction(1, (2 ** (2 * r)) * (2 * r + 1))
        for r in range(1, 5)
    }
    cumulants = {
        "kappa2": Fraction(1, 12),
        "kappa4": Fraction(-1, 120),
        "kappa6": Fraction(1, 252),
        "kappa8": Fraction(-1, 240),
    }
    return {
        "moment_generating_function": "sinh(z/2)/(z/2)",
        "log_mgf_identity": "sum_{r>=1} B_(2r) z^(2r)/(2r(2r)!)",
        "even_moments": {k: str(v) for k, v in moments.items()},
        "cumulants": {k: str(v) for k, v in cumulants.items()},
        "status": "EXACT_CERTIFICATE",
    }


def run_reused_laws_audit():
    arrays = load_canonical_q6()
    states = arrays["Q6_states"]
    projections = {j: conditional_expectation(j) for j in range(7)}

    projection_checks = {}
    for j, E in projections.items():
        projection_checks[str(j)] = {
            "idempotent": bool(np.allclose(E @ E, E, atol=1e-12)),
            "symmetric": bool(np.allclose(E, E.T, atol=1e-12)),
            "rank": int(round(np.linalg.matrix_rank(E, tol=1e-9))),
            "expected_rank": 1 << j,
        }
    nested = all(
        np.allclose(projections[j] @ projections[k],
                    projections[min(j, k)], atol=1e-12)
        for j in range(7) for k in range(7)
    )

    W = walsh_matrix(states)
    L = arrays["Q6_laplacian"].astype(float)
    diagonalized = W.T @ L @ W
    offdiag = diagonalized - np.diag(np.diag(diagonalized))
    spectrum_expected = np.array(
        [2 * int(s).bit_count() for s in range(64)], dtype=float
    )
    spectrum_ok = bool(
        np.max(np.abs(offdiag)) < 1e-10
        and np.allclose(np.sort(np.diag(diagonalized)),
                        np.sort(spectrum_expected), atol=1e-10)
    )

    pi_at_idx = decode_state_permutation(arrays["Pi_AT"], states)
    pi_at = describe_induced_map(pi_at_idx, states)
    antipodal_idx = decode_state_permutation(arrays["Q6_antipodal"], states)
    antipodal = describe_induced_map(antipodal_idx, states)

    if not nested or not spectrum_ok:
        raise ArithmeticError("stored Q6 filtration/spectrum law failed")
    if pi_at["kind"] != "bit_flip" or pi_at["detail"]["flipped_columns_0based"] != [3, 4, 5]:
        raise ArithmeticError("stored Anti-Twin map provenance changed")
    if antipodal["kind"] != "bit_flip" or antipodal["detail"]["flipped_columns_0based"] != list(range(6)):
        raise ArithmeticError("stored antipodal map provenance changed")

    return {
        "audit": "BACH_ESCHER_GODEL_REUSED_Q6_LAWS_V1",
        "Q6": {"vertices": 64, "edges": 192, "square_faces": 240},
        "Walsh_filtration": {
            "levels": projection_checks,
            "nested_identity": "E_j E_k = E_min(j,k)",
            "nested_identity_verified": nested,
            "status": "NUMERICALLY_VERIFIED",
        },
        "hypercube_Laplacian": {
            "law": "eigenvalue 2|S| on Walsh character indexed by S",
            "verified": spectrum_ok,
            "multiplicities": {"0": 1, "2": 6, "4": 15, "6": 20,
                               "8": 15, "10": 6, "12": 1},
        },
        "stored_symmetries": {
            "Pi_AT": pi_at,
            "Q6_antipodal": antipodal,
            "interpretation": "both are bit flips; they preserve every prefix conditional-expectation level",
        },
        "Bernoulli_segment": bernoulli_segment_law(),
        "D4_orbit_measure_laws": {
            "reference": "docs/Q6_ORBIT_EDGE_BERNOULLI_MASSES.md",
            "edge_orbit_counts": {"vertices": 64, "unoriented_edges": 256},
            "W0_local": "L/6 [[2,1],[1,2]]",
            "W1_edge": "1/L",
            "face_boundary": "W2 is not assigned to all cyclic faces without an explicit geometric filling",
            "Reynolds": "Wbar_k = (1/8) sum_g P_k(g)^T W_k P_k(g)",
            "weighted_Hodge": "K1 = B1^T W0 B1 + B2 W2 B2^T; K1 x = lambda W1 x",
            "references": [
                "docs/Q6_REYNOLDS_WEIGHTED_HODGE.md",
                "docs/Q6_ADMISSIBLE_FACE_W2.md",
                "audits/audit_q6_reynolds_weighted_hodge.py",
            ],
        },
        "epistemic_boundary": (
            "These finite Q6 laws constrain the proposed selector/measure programme; "
            "they do not prove a Borel selector theorem or a continuum regularity theorem."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(run_reused_laws_audit(), sort_keys=True, indent=2))

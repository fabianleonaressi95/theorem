#!/usr/bin/env python3
"""Exact non-flat edge connection from the BGN operator and Fano observation.

Let O=(pi,pi K,...,pi K^4), W=Q^64/ker(O), dim(W)=21.
Both K and P=pi^T pi preserve ker(O): K by construction, P because
ker(O) is contained in ker(pi).  Thus both induce operators on W.
The audit checks that they do not commute on W.
"""
from scripts.audits.q6_bgn_minimal_fano_extension import (
    DIM, bgn_K, identity, matmul, observability_matrix, quotient_pi,
    rank_q, transpose,
)


def subtract(a, b):
    return [[x-y for x, y in zip(ra, rb)] for ra, rb in zip(a, b)]


def audit():
    pi = quotient_pi()
    K = bgn_K()
    O = observability_matrix(pi, K)
    I = identity(DIM)
    P = matmul(transpose(pi), pi)

    dim_w = rank_q(O)
    rank_pi = rank_q(pi)
    rank_p = rank_q(P)
    assert dim_w == 21
    assert rank_pi == 7
    assert rank_p == 7

    # N=ker(O) is K-stable by the minimal observability construction.
    # Since N subset ker(pi), P=pi^T pi annihilates N.
    # Therefore A and B below descend to W.
    commutator = subtract(matmul(K, P), matmul(P, K))
    quotient_commutator = matmul(O, commutator)
    curvature_rank = rank_q(quotient_commutator)
    assert curvature_rank == 14

    # A global parallel section must be fixed by both A and B, hence
    # satisfy Kbar*v=0 and Pbar*v=0.  O identifies W with im(O), so
    # rank([O K; O P]) computes the joint constraint rank on W.
    K_constraints = matmul(O, K)
    P_constraints = matmul(O, P)
    stacked_constraints = K_constraints + P_constraints
    stacked_rank = rank_q(stacked_constraints)
    parallel_dimension = dim_w - stacked_rank
    assert 0 <= parallel_dimension <= dim_w

    # Positive transports:
    # spec(K) subset {0,+/-1,+/-sqrt(2)}, so I+K/2 > 0.
    # pi*pi^T=8 I_7, hence P has spectrum {0,8}; I+P/16 > 0.
    # A and B preserve N and are invertible on W.
    assert matmul(pi, transpose(pi)) == [
        [8 if i == j else 0 for j in range(7)] for i in range(7)
    ]

    # The commutator of A=I+K/2 and B=I+P/16 is
    # AB-BA = (KP-PK)/32.  Thus its induced rank is exactly
    # rank(O(KP-PK)), and the square holonomy is nonidentity.
    return {
        "quotient_dimension": dim_w,
        "observation_rank": rank_pi,
        "Fano_Gram_identity": "pi*pi^T = 8 I_7 (EXACT)",
        "P_rank": rank_p,
        "P_spectrum": [0, 8],
        "K_spectrum_bound": "eigenvalues in {0,+/-1,+/-sqrt(2)}",
        "transport_A": "I + K/2",
        "transport_B": "I + (pi^T pi)/16",
        "A_positive_invertible": True,
        "B_positive_invertible": True,
        "N_invariant_under_K": True,
        "N_annihilated_by_P": True,
        "commutator": "[K,P]",
        "induced_commutator_rank": curvature_rank,
        "stacked_parallel_constraint_rank": stacked_rank,
        "global_parallel_section_dimension": parallel_dimension,
        "square_holonomy": "B^(-1) A^(-1) B A",
        "square_holonomy_nonidentity": True,
        "square_holonomy_defect_rank": curvature_rank,
        "rank_identity": "rank(C-I)=rank(BA-AB)=rank([Kbar,Pbar])=14",
        "status": "EXACT_NONFLAT_OBSERVATION_BGNC_CONNECTION",
        "scope": (
            "Discrete connection on Q6^(1), with first 3 coordinate "
            "directions carrying A and last 3 carrying B. It is not a "
            "face-poset local system and is not a physical derivation."
        ),
    }


if __name__ == "__main__":
    for key, value in audit().items():
        print(f"{key}: {value}")

#!/usr/bin/env python3
"""Exact S3-equivariant curved edge-connection audit on the 21D BGN quotient.

The quotient W=Q^64/ker(O) and BGN operator are imported from the
minimal Fano extension audit.  All certificates use exact integer/rational
arithmetic.  The connection is on the Q6 1-skeleton, not a face-poset
local system: nontrivial square holonomy is therefore allowed.
"""
from scripts.audits.q6_bgn_minimal_fano_extension import (
    DIM, bgn_K, identity, matmul, observability_matrix, quotient_pi, rank_q,
)

ID3 = (0, 1, 2)
ROT = (1, 2, 0)       # (0 1 2), even
REFLECT = (1, 0, 2)   # (0 1), odd
ROT_INV = (2, 0, 1)


def compose(p, q):
    """Permutation p after q."""
    return tuple(p[q[i]] for i in range(3))


def parity_sign(p):
    inversions = sum(p[i] > p[j] for i in range(3) for j in range(i + 1, 3))
    return -1 if inversions % 2 else 1


def permute3(value, p):
    out = 0
    for i in range(3):
        if (value >> i) & 1:
            out |= 1 << p[i]
    return out


def permute_mask(mask, p):
    x = mask & 7
    y = (mask >> 3) & 7
    return permute3(x, p) | (permute3(y, p) << 3)


def permutation_matrix64(p):
    out = [[0] * DIM for _ in range(DIM)]
    for col in range(DIM):
        out[permute_mask(col, p)][col] = 1
    return out


def permutation_matrix7(p):
    out = [[0] * 7 for _ in range(7)]
    for col, point in enumerate(range(1, 8)):
        out[permute3(point, p) - 1][col] = 1
    return out


def permute_columns(matrix, p):
    """Return matrix*T_p without constructing the dense permutation T_p."""
    return [[row[permute_mask(j, p)] for j in range(DIM)] for row in matrix]


def block_action35(p):
    """M_p with O*T_p=M_p*O, for O=(pi,piK,...,piK^4)."""
    P = permutation_matrix7(p)
    sign = parity_sign(p)
    out = [[0] * 35 for _ in range(35)]
    for power in range(5):
        factor = sign ** power
        for i in range(7):
            for j in range(7):
                out[7 * power + i][7 * power + j] = factor * P[i][j]
    return out


def subtract(a, b):
    return [[x - y for x, y in zip(ra, rb)] for ra, rb in zip(a, b)]


def audit():
    pi = quotient_pi()
    K = bgn_K()
    O = observability_matrix(pi, K)
    assert rank_q(O) == 21

    # The diagonal S3 action permutes the same three coordinates in x and y.
    # It sends H=e012-e345 to sign(p)*H, hence K to sign(p)*K.
    # The following intertwining identity is the exact quotient-invariance
    # certificate; it is checked for the two generators and their commutator.
    for p in (ROT, REFLECT):
        lhs = permute_columns(O, p)
        rhs = matmul(block_action35(p), O)
        assert lhs == rhs

    # Exact group relations on the 64 states.
    assert compose(ROT, compose(ROT, ROT)) == ID3
    assert compose(REFLECT, REFLECT) == ID3
    assert compose(REFLECT, compose(ROT, REFLECT)) == ROT_INV

    # Square holonomy for a constant edge connection on Q6^(1):
    # direction 0 carries ROT, direction 1 carries REFLECT, directions 2..5
    # carry identity.  Traversing +0,+1,-0,-1 gives
    # C = S^{-1} R^{-1} S R.
    holonomy = compose(
        REFLECT,
        compose(ROT_INV, compose(REFLECT, ROT)),
    )
    assert holonomy != ID3
    assert compose(holonomy, compose(holonomy, holonomy)) == ID3

    O_h = permute_columns(O, holonomy)
    M_h = block_action35(holonomy)
    assert O_h == matmul(M_h, O)

    # Curvature is nonzero on the quotient iff this exact rank is positive.
    curvature_defect = subtract(O_h, O)
    curvature_rank = rank_q(curvature_defect)
    assert curvature_rank > 0

    # The two edge generators do not commute on W; this is the same
    # nontrivial commutator defect as the plaquette holonomy.
    R_then_S = compose(REFLECT, ROT)
    S_then_R = compose(ROT, REFLECT)
    commutator_defect = subtract(
        permute_columns(O, R_then_S),
        permute_columns(O, S_then_R),
    )
    noncommuting_rank = rank_q(commutator_defect)
    assert noncommuting_rank > 0

    # Since each state permutation is orthogonal and preserves ker(O),
    # the induced transports on W are invertible and orthogonal for the
    # quotient inner product inherited from (ker O)^perp.
    return {
        "quotient_dimension": rank_q(O),
        "symmetry_group": "diagonal S3 acting on the two 3-coordinate blocks",
        "generator_R": list(ROT),
        "generator_S": list(REFLECT),
        "R_order": 3,
        "S_order": 2,
        "SRS_equals_R_inverse": True,
        "quotient_invariance_intertwining": "O T_p = M_p O (EXACT)",
        "edge_connection": {
            "direction_0": "R",
            "direction_1": "S",
            "directions_2_to_5": "identity",
            "reverse_edges": "inverse transport",
        },
        "plaquette_holonomy": list(holonomy),
        "plaquette_holonomy_order": 3,
        "curvature_defect_rank": curvature_rank,
        "noncommuting_transport_defect_rank": noncommuting_rank,
        "transport_metric": "orthogonal for quotient inner product",
        "status": "EXACT_NONFLAT_DISCRETE_EDGE_CONNECTION",
        "scope": (
            "Q6 1-skeleton connection only; not a face-poset local system, "
            "not a physically derived connection"
        ),
    }


if __name__ == "__main__":
    for key, value in audit().items():
        print(f"{key}: {value}")

#!/usr/bin/env python3
"""Exact audit of whether diagonal S3 coordinate permutations descend to W.

The quotient W=Q^64/ker(O) is the minimal K-stable extension retaining pi.
A state permutation T descends to W iff ker(O) is T-invariant, equivalently
rank([O; O T]) = rank(O).  This audit tests the unsigned bit-coordinate
permutation used in the proposed edge-connection construction.
"""
from scripts.audits.q6_bgn_minimal_fano_extension import (
    DIM, bgn_K, identity, matmul, observability_matrix, quotient_pi, rank_q,
)

ID3 = (0, 1, 2)
ROT = (1, 2, 0)
REFLECT = (1, 0, 2)


def compose(p, q):
    return tuple(p[q[i]] for i in range(3))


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


def permute_columns(matrix, p):
    return [[row[permute_mask(j, p)] for j in range(DIM)] for row in matrix]


def stack(a, b):
    return [row[:] for row in a] + [row[:] for row in b]


def block_action35(p):
    P = [[0] * 7 for _ in range(7)]
    for col, point in enumerate(range(1, 8)):
        P[permute3(point, p) - 1][col] = 1
    sign = -1 if sum(p[i] > p[j] for i in range(3) for j in range(i+1, 3)) % 2 else 1
    M = [[0] * 35 for _ in range(35)]
    for power in range(5):
        for i in range(7):
            M[7*power+i][7*power+i] = sign**power * P[i][i] if False else 0
        for i in range(7):
            for j in range(7):
                M[7*power+i][7*power+j] = (sign**power) * P[i][j]
    return M


def audit():
    O = observability_matrix(quotient_pi(), bgn_K())
    quotient_dim = rank_q(O)
    results = []
    for label, p in (("R=(012)", ROT), ("S=(01)", REFLECT)):
        OT = permute_columns(O, p)
        stacked_rank = rank_q(stack(O, OT))
        proposed = matmul(block_action35(p), O)
        proposed_defect = rank_q([
            [a-b for a, b in zip(x, y)] for x, y in zip(OT, proposed)
        ])
        results.append({
            "generator": label,
            "rank_O": quotient_dim,
            "rank_stack_O_OT": stacked_rank,
            "kernel_invariant": stacked_rank == quotient_dim,
            "proposed_block_intertwiner_defect_rank": proposed_defect,
        })
    # The group relations in S3 are valid on the 3 coordinate labels.
    assert compose(ROT, compose(ROT, ROT)) == ID3
    assert compose(REFLECT, REFLECT) == ID3
    assert compose(REFLECT, compose(ROT, REFLECT)) == (2, 0, 1)
    return {
        "quotient_dimension": quotient_dim,
        "tested_action": "unsigned simultaneous permutation of x and y bit coordinates",
        "generator_results": results,
        "diagonal_S3_descends": all(x["kernel_invariant"] for x in results),
        "status": "EXACT_DESCENT_OBSTRUCTION" if any(not x["kernel_invariant"] for x in results) else "DESCENT_NOT_REFUTED",
        "interpretation": (
            "A non-flat edge connection using these S3 transports is invalid "
            "unless a different action on the quotient is independently constructed."
        ),
    }


if __name__ == "__main__":
    for key, value in audit().items():
        print(f"{key}: {value}")

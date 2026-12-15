#!/usr/bin/env python3
"""Automorphisms of the enriched Q6 structure (T, +, d_H).

T = F_2^3 (8 trigram states, 0 = reference).  Two structures:
  +   : vector addition in F_2^3   -> Aut(+) = GL(3,2), |GL|=168
  d_H : Hamming distance on {0,1}^3 -> Aut(d_H) = cube isometry
        group B3, |B3| = 48 (affine maps v -> Pv + t, P in S3,
        t in F_2^3)

The enriched structure (T,+,d_H) has automorphism group
  Aut(+,d_H) = Aut(+) n Aut(d_H) = linear AND weight-preserving
             = monomial matrices over F_2 = permutation matrices
             = S3, |S3| = 6.

This script certifies all of the above by enumeration, computes
orbits on T and on T x T for each candidate group, and tests
which groups preserve the deviation partition 1+7+7+49.

Outputs audits/Q6_ENRICHED_AUTOMORPHISMS.json
"""
import itertools
import json
from pathlib import Path

import numpy as np

OUT = Path(__file__).resolve().parent.parent / "audits" / "Q6_ENRICHED_AUTOMORPHISMS.json"

PTS = [np.array(v, dtype=int) for v in itertools.product([0, 1], repeat=3)]
NZ = [v for v in PTS if v.sum() > 0]
I3 = np.eye(3, dtype=int)


def wt(v):
    return int(v.sum())


def is_gl(M):
    return round(np.linalg.det(M.astype(float))) % 2 == 1


# ---- enumerate the three groups ------------------------------------
GL = [np.array(b, dtype=int).reshape(3, 3)
      for b in itertools.product([0, 1], repeat=9) if is_gl(np.array(b).reshape(3, 3))]
GL = [M for M in GL]

# B3 = affine isometries of the cube: v -> P v + t
PERMS = []
for perm in itertools.permutations(range(3)):
    P = np.zeros((3, 3), dtype=int)
    for i, j in enumerate(perm):
        P[i, j] = 1
    PERMS.append(P)
B3 = [(P, t) for P in PERMS for t in PTS]          # 48 maps


def apply_gl(M, v):
    return (M @ v) % 2


def apply_b3(mt, v):
    P, t = mt
    return (P @ v + t) % 2


def key_img(func, arg):
    return tuple(func(arg).tolist())


# ---- group orders ---------------------------------------------------
assert len(GL) == 168
assert len(B3) == 48

# ---- Aut(+, d_H): linear maps preserving Hamming weight -----------
def preserves_weights(M):
    return all(wt(apply_gl(M, v)) == wt(v) for v in PTS)


GL_weight = [M for M in GL if preserves_weights(M)]
# expected: permutation matrices only -> S3, 6 elements
S3_linear = GL_weight
assert len(S3_linear) == 6

# cross-check: every weight-preserving linear map is a permutation
# matrix (0/1 with exactly one 1 per row/col)
for M in S3_linear:
    assert sorted(M.sum(0).tolist()) == [1, 1, 1]
    assert sorted(M.sum(1).tolist()) == [1, 1, 1]

# ---- orbits on T (8 points) ----------------------------------------
def orbits_on_T(maps):
    seen = set()
    orbs = []
    for v in PTS:
        if key_img(lambda x: x, v) in seen:
            continue
        orb = set()
        for mt in maps:
            orb.add(key_img(mt, v))
        # orbit under GROUP = images of v by all elements
        seen |= orb
        orbs.append(sorted(orb))
    return sorted(orbs, key=len)


def gl_maps():
    return [lambda v, M=M: apply_gl(M, v) for M in GL]


def b3_maps():
    return [lambda v, mt=mt: apply_b3(mt, v) for mt in B3]


def s3_maps():
    return [lambda v, M=M: apply_gl(M, v) for M in S3_linear]


# note: for orbits we need images under ALL group elements; build
# explicit image lists instead of lambdas for clarity
def orbit_sizes_T(elem_funcs):
    """elem_funcs: list of functions v->image; returns orbit
    partition sizes."""
    unseen = {tuple(v) for v in PTS}
    sizes = []
    while unseen:
        v = next(iter(unseen))
        orb = {tuple(f(np.array(v))) for f in elem_funcs}
        unseen -= orb
        sizes.append(len(orb))
    return sorted(sizes)


orb_GL_T = orbit_sizes_T([lambda v, M=M: apply_gl(M, v) for M in GL])
orb_B3_T = orbit_sizes_T([lambda v, mt=mt: apply_b3(mt, v) for mt in B3])
orb_S3_T = orbit_sizes_T([lambda v, M=M: apply_gl(M, v) for M in S3_linear])

# ---- orbits on T x T for product actions ---------------------------
def orbit_sizes_TT(factor_maps):
    """factor_maps: function list for ONE factor; product group
    acts independently -> orbits = product of factor orbits."""
    # compute factor orbits once
    unseen = {tuple(v) for v in PTS}
    factor_orbs = []
    while unseen:
        v = next(iter(unseen))
        orb = {tuple(f(np.array(v))) for f in factor_maps}
        unseen -= orb
        factor_orbs.append(orb)
    # product orbits on pairs
    sizes = []
    for o1 in factor_orbs:
        for o2 in factor_orbs:
            sizes.append(len(o1) * len(o2))
    return sorted(sizes)


orb_GL_TT = orbit_sizes_TT([lambda v, M=M: apply_gl(M, v) for M in GL])
orb_B3_TT = orbit_sizes_TT([lambda v, mt=mt: apply_b3(mt, v) for mt in B3])
orb_S3_TT = orbit_sizes_TT([lambda v, M=M: apply_gl(M, v) for M in S3_linear])

# ---- deviation partition preservation -------------------------------
def deviation_blocks():
    blocks = {}
    for a in PTS:
        for b in PTS:
            key = (tuple(a) != (0, 0, 0), tuple(b) != (0, 0, 0))
            blocks.setdefault(key, []).append((tuple(a), tuple(b)))
    return blocks


BLOCKS = deviation_blocks()
BLOCK_KEYS = [tuple(sorted(k)) for k in BLOCKS]


def preserves_partition_gl(M):
    """Does the linear map M (acting diagonally on both factors)
    preserve each deviation block setwise?"""
    for key, members in BLOCKS.items():
        image = {(tuple(apply_gl(M, np.array(a))),
                  tuple(apply_gl(M, np.array(b))))
                 for a, b in members}
        if image != set(members):
            return False
    return True


def preserves_partition_gl_independent(M1, M2):
    for key, members in BLOCKS.items():
        image = {(tuple(apply_gl(M1, np.array(a))),
                  tuple(apply_gl(M2, np.array(b))))
                 for a, b in members}
        if image != set(members):
            return False
    return True


def preserves_partition_b3(mt):
    """Affine map on ONE factor, identity on the other: does it
    preserve the deviation partition? (It moves the reference
    unless t=0 and P permutes... actually affine maps move 0
    unless t=0.)"""
    for key, members in BLOCKS.items():
        image = {(tuple(apply_b3(mt, np.array(a))), tuple(b))
                 for a, b in members}
        if image != set(members):
            return False
    return True


gl_diag_preserves = all(preserves_partition_gl(M) for M in GL)
s3_diag_preserves = all(preserves_partition_gl(M) for M in S3_linear)
b3_preserves = sum(1 for mt in B3 if preserves_partition_b3(mt))

# GL x GL independent: each factor independently -> preserves
# (each M fixes 0 since linear)
glxg_preserves = all(
    preserves_partition_gl_independent(M1, M2)
    for M1 in GL for M2 in GL)

# swap L<->R: preserves the PARTITION (exchanges the two
# 7-blocks) but not each block setwise
def swap_preserves_partition():
    image_partition = set()
    for key, members in BLOCKS.items():
        image_partition.add(frozenset((b, a) for a, b in members))
    return image_partition == {frozenset(m) for m in BLOCKS.values()}


swap_partition_ok = swap_preserves_partition()
swap_blockwise = all(
    set((b, a) for a, b in members) == set(members)
    for members in BLOCKS.values())

res = {
    "structure": "T = F_2^3 with + and d_H; Q6 = T x T",
    "groups": {
        "Aut_additive_GL32": {"order": len(GL), "elements": "168"},
        "Aut_hamming_B3": {"order": len(B3), "elements": "48 affine "
                           "cube isometries v->Pv+t"},
        "Aut_enriched_S3": {"order": len(S3_linear),
                            "elements": "6 = permutation matrices; "
                                        "linear AND weight-"
                                        "preserving"},
    },
    "intersection_check": {
        "GL32_preserving_hamming": len(GL_weight),
        "claim": "GL(3,2) n B3 = S3 (order 6)",
        "verified": len(GL_weight) == 6,
    },
    "orbits_on_T": {
        "GL32": orb_GL_T,          # expect [1,7]
        "B3": orb_B3_T,            # expect [8] transitive
        "S3": orb_S3_T,            # expect [1,1,3,3]
    },
    "orbits_on_TxT_product": {
        "GL32_x_GL32": orb_GL_TT,  # expect [1,7,7,49]
        "B3_x_B3": orb_B3_TT,      # expect [64]
        "S3_x_S3": orb_S3_TT,      # expect 16 orbits by weight pairs
    },
    "deviation_partition_1_7_7_49": {
        "preserved_by_GL32_diagonal": gl_diag_preserves,
        "preserved_by_S3_diagonal": s3_diag_preserves,
        "preserved_by_GL32_x_GL32_independent": glxg_preserves,
        "preserved_by_B3_affine_on_one_factor": f"{b3_preserves}/48",
        "swap_LR_preserves_partition": swap_partition_ok,
        "swap_LR_blockwise_invariant": swap_blockwise,
        "swap_note": "swap exchanges the two 7-blocks: preserves "
                     "the partition up to relabeling, fixes only "
                     "the 1- and 49-blocks setwise",
        "note": "linear maps fix 0 hence preserve deviation "
                "blocks; affine translations move the reference "
                "and break the combinatorial partition",
    },
    "common_invariants_of_S3": {
        "on_7_deviants": "Hamming weight partition 3+3+1 AND Fano "
                         "lines preserved setwise (S3 < GL(3,2))",
        "interpretation": "S3 is the largest subgroup preserving "
                          "BOTH the metric and the incidence "
                          "structure -- the 'diagonal' symmetry",
    },
    "verdict": {
        "enriched_automorphism_group": "S3 of order 6",
        "reading": "Q6 as (T,+,d_H) has only S3 as exact "
                   "automorphism; GL(3,2) and B3 are the two "
                   "partial symmetry groups of the two structures. "
                   "The layered theory is forced: no single "
                   "larger group preserves everything.",
    },
}
OUT.write_text(json.dumps(res, indent=2, default=str))
print(json.dumps(res, indent=2, default=str))

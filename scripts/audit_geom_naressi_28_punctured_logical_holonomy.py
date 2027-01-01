#!/usr/bin/env python3
"""Exact F2 puncture and symmetry audit for the logical Q3 spectator cubes.

Each logical basis state (active occupations 010 and 001) carries a
spectator Q3. The audit removes either one corresponding square face
(x3=0) or the full S3 orbit of faces (xi=0, i=1,2,3).
"""
from itertools import combinations, permutations, product
import json


VERTICES = list(product((0, 1), repeat=3))
V_INDEX = {v: i for i, v in enumerate(VERTICES)}
EDGES = []
EDGE_INDEX = {}
for v in VERTICES:
    for axis in range(3):
        if v[axis] == 0:
            w = list(v)
            w[axis] = 1
            w = tuple(w)
            EDGE_INDEX[(v, axis)] = len(EDGES)
            EDGES.append((v, w, axis))

FACES = []
for a, b in combinations(range(3), 2):
    fixed = next(k for k in range(3) if k not in (a, b))
    for bit in (0, 1):
        v = [0, 0, 0]
        v[fixed] = bit
        v = tuple(v)
        va, vb = list(v), list(v)
        va[a], vb[b] = 1, 1
        va, vb = tuple(va), tuple(vb)
        boundary = (
            EDGE_INDEX[(v, a)], EDGE_INDEX[(v, b)],
            EDGE_INDEX[(vb, a)], EDGE_INDEX[(va, b)],
        )
        FACES.append({"fixed_axis": fixed, "fixed_bit": bit,
                      "boundary": boundary})


def xor_rank(vectors):
    pivots = {}
    for value in vectors:
        x = value
        while x:
            p = x.bit_length() - 1
            if p in pivots:
                x ^= pivots[p]
            else:
                pivots[p] = x
                break
    return len(pivots)


def face_mask(face):
    out = 0
    for edge in face["boundary"]:
        out ^= 1 << edge
    return out


FACE_MASKS = [face_mask(face) for face in FACES]


def boundary_rank(face_indices):
    return xor_rank([FACE_MASKS[i] for i in face_indices])


def cycle_masks():
    result = []
    for mask in range(1 << len(EDGES)):
        degree = [0] * len(VERTICES)
        for e, (v, w, _) in enumerate(EDGES):
            if (mask >> e) & 1:
                degree[V_INDEX[v]] ^= 1
                degree[V_INDEX[w]] ^= 1
        if not any(degree):
            result.append(mask)
    return result


CYCLES = cycle_masks()


def edge_permutation_mask(mask, perm):
    out = 0
    for e, (v, w, _) in enumerate(EDGES):
        if (mask >> e) & 1:
            # permute the three spectator coordinates
            vv = tuple(v[perm[j]] for j in range(3))
            ww = tuple(w[perm[j]] for j in range(3))
            if vv > ww:
                vv, ww = ww, vv
            target = next(k for k, (a, b, _) in enumerate(EDGES)
                          if a == vv and b == ww)
            out ^= 1 << target
    return out


def coboundary_masks():
    result = []
    for potential in range(1 << len(VERTICES)):
        mask = 0
        for e, (v, w, _) in enumerate(EDGES):
            if ((potential >> V_INDEX[v]) ^ (potential >> V_INDEX[w])) & 1:
                mask |= 1 << e
        result.append(mask)
    return set(result)


COBOUNDARIES = coboundary_masks()


def find_puncture_cocycle(removed_face_index):
    retained = [i for i in range(len(FACES)) if i != removed_face_index]
    # alpha evaluates to 0 on every retained square and 1 on the puncture.
    for alpha in range(1 << len(EDGES)):
        if all((alpha & FACE_MASKS[i]).bit_count() % 2 == 0
               for i in retained):
            if (alpha & FACE_MASKS[removed_face_index]).bit_count() % 2 == 1:
                return alpha
    raise AssertionError("No cocycle found for punctured face")


def one_face_puncture():
    puncture = next(i for i, f in enumerate(FACES)
                    if f["fixed_axis"] == 2 and f["fixed_bit"] == 0)
    retained = [i for i in range(len(FACES)) if i != puncture]
    cycle_rank = len(EDGES) - len(VERTICES) + 1
    d2_rank = boundary_rank(retained)
    alpha = find_puncture_cocycle(puncture)
    assert cycle_rank == 5 and d2_rank == 4
    assert (alpha & FACE_MASKS[puncture]).bit_count() % 2 == 1

    # The stabilizer swapping axes 0 and 1 preserves the puncture face.
    swap01 = (1, 0, 2)
    delta = edge_permutation_mask(alpha, swap01) ^ alpha
    assert delta in COBOUNDARIES
    return {
        "puncture": "x3=0 square",
        "vertices": 8, "edges": 12, "retained_squares": 5,
        "graph_cycle_rank": cycle_rank, "rank_d2": d2_rank,
        "dim_H1_F2": cycle_rank - d2_rank,
        "puncture_wilson_exponent": 1,
        "stabilizer": "S2 swapping x1 and x2",
        "cohomology_class_invariant_under_stabilizer": True,
        "logical_two_copy_holonomy": "diag(-1,-1) = -I2",
    }


def full_S3_orbit_punctures():
    # Remove all three faces xi=0; retain the three faces xi=1.
    removed = [i for i, f in enumerate(FACES) if f["fixed_bit"] == 0]
    retained = [i for i, f in enumerate(FACES) if f["fixed_bit"] == 1]
    cycle_rank = len(EDGES) - len(VERTICES) + 1
    d2_rank = boundary_rank(retained)
    assert len(removed) == len(retained) == 3
    assert cycle_rank == 5 and d2_rank == 3
    quotient_dimension = cycle_rank - d2_rank
    boundaries = {0}
    for subset in range(1 << len(retained)):
        x = 0
        for j, i in enumerate(retained):
            if (subset >> j) & 1:
                x ^= FACE_MASKS[i]
        boundaries.add(x)

    invariant_classes = set()
    for cycle in CYCLES:
        if all((edge_permutation_mask(cycle, p) ^ cycle) in boundaries
               for p in permutations(range(3))):
            invariant_classes.add(min(cycle ^ b for b in boundaries))
    assert quotient_dimension == 2
    assert invariant_classes == {0}
    return {
        "punctures": ["x1=0 square", "x2=0 square", "x3=0 square"],
        "vertices": 8, "edges": 12, "retained_squares": 3,
        "graph_cycle_rank": cycle_rank, "rank_d2": d2_rank,
        "dim_H1_F2": quotient_dimension,
        "S3_invariant_H1_classes": 1,
        "S3_invariant_nonzero_classes": 0,
        "conclusion": "no nonzero S3-invariant scalar Z2 character",
    }


def audit():
    single = one_face_puncture()
    full_orbit = full_S3_orbit_punctures()
    return {
        "logical_active_states": ["010", "001"],
        "same_puncture_in_both_copies": single,
        "full_S3_orbit": full_orbit,
        "logical_holonomy_for_paired_single_puncture": "-I2",
        "epistemic_status": {
            "EXACT_CERTIFICATE": [
                "one puncture gives dim H1=1 per logical spectator cube",
                "the puncture character is nontrivial and invariant under its S2 stabilizer",
                "paired identical punctures induce -I2 on the logical doublet",
                "the full S3-orbit puncture has dim H1=2 but no nonzero S3-invariant class",
            ],
            "OPEN": [
                "identification of this S3 subgroup with a specific Fano action on the physical model",
                "full GL(3,2) Fano covariance: GL(3,2) is not an automorphism group of the cubical Q3 graph",
                "microscopic defect Hamiltonian, energy, gap and physical Pin/Spin realization",
            ],
        },
        "scope": "scalar flat Z2 transport on punctured logical spectator cubes only",
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))

#!/usr/bin/env python3
"""Exact F2 audit of S3-equivariant punctures on the logical spectator Q3.

The S3 action permutes spectator coordinates x1,x2,x3. The audit
compares (i) one S3 orbit of three faces xi=0 with (ii) the full
six-face 2-skeleton puncture. Cohomology classes are tested modulo
vertex gauge, not by requiring a cochain representative to be fixed.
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


def face_mask(face):
    mask = 0
    for edge in face["boundary"]:
        mask ^= 1 << edge
    return mask


FACE_MASKS = [face_mask(face) for face in FACES]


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


def coboundary_masks():
    result = set()
    for potential in range(1 << len(VERTICES)):
        mask = 0
        for e, (v, w, _) in enumerate(EDGES):
            if ((potential >> V_INDEX[v]) ^ (potential >> V_INDEX[w])) & 1:
                mask |= 1 << e
        result.add(mask)
    return result


COBOUNDARIES = coboundary_masks()
S3 = list(permutations(range(3)))


def permute_edge_mask(mask, perm):
    out = 0
    for e, (v, w, _) in enumerate(EDGES):
        if (mask >> e) & 1:
            vv = tuple(v[perm[j]] for j in range(3))
            ww = tuple(w[perm[j]] for j in range(3))
            if vv > ww:
                vv, ww = ww, vv
            target = next(k for k, (a, b, _) in enumerate(EDGES)
                          if a == vv and b == ww)
            out ^= 1 << target
    return out


def invariant_cohomology_classes(retained_face_indices):
    retained_masks = [FACE_MASKS[i] for i in retained_face_indices]
    cocycles = [
        alpha for alpha in range(1 << len(EDGES))
        if all((alpha & face).bit_count() % 2 == 0
               for face in retained_masks)
    ]
    classes = set()
    for alpha in cocycles:
        if all((permute_edge_mask(alpha, p) ^ alpha) in COBOUNDARIES
               for p in S3):
            classes.add(min(alpha ^ cob for cob in COBOUNDARIES))
    return cocycles, classes


def audit():
    # The 1-skeleton is Q3: its cycle rank is 12 - 8 + 1 = 5.
    graph_cycle_rank = len(EDGES) - len(VERTICES) + 1
    assert (len(VERTICES), len(EDGES), len(FACES)) == (8, 12, 6)
    assert graph_cycle_rank == 5
    assert len(CYCLES) == 1 << graph_cycle_rank
    assert len(COBOUNDARIES) == 1 << (len(VERTICES) - 1)

    # Puncture only the S3 orbit xi=0; retain xi=1 faces.
    punctured_orbit = [i for i, f in enumerate(FACES)
                       if f["fixed_bit"] == 0]
    retained_orbit = [i for i, f in enumerate(FACES)
                      if f["fixed_bit"] == 1]
    rank_orbit = xor_rank([FACE_MASKS[i] for i in retained_orbit])
    cocycles_orbit, classes_orbit = invariant_cohomology_classes(
        retained_orbit
    )
    h1_orbit = graph_cycle_rank - rank_orbit
    assert (len(punctured_orbit), len(retained_orbit), rank_orbit,
            h1_orbit, len(classes_orbit)) == (3, 3, 3, 2, 1)

    # Puncture the full S3-invariant set of all six square 2-cells.
    retained_full = []
    rank_full = xor_rank([FACE_MASKS[i] for i in retained_full])
    cocycles_full, classes_full = invariant_cohomology_classes(retained_full)
    h1_full = graph_cycle_rank - rank_full
    assert (rank_full, h1_full, len(cocycles_full), len(classes_full)) == (
        0, 5, 1 << 12, 2
    )
    nonzero_class = next(c for c in classes_full if c != 0)

    # Find a square boundary detecting the nonzero invariant class.
    witness_face = next(
        i for i, face in enumerate(FACES)
        if (nonzero_class & FACE_MASKS[i]).bit_count() % 2 == 1
    )
    witness_mask = FACE_MASKS[witness_face]
    assert witness_mask in CYCLES
    assert (nonzero_class & witness_mask).bit_count() % 2 == 1

    # Verify the cohomology class is fixed by all S3 permutations modulo gauge.
    assert all(
        (permute_edge_mask(nonzero_class, p) ^ nonzero_class)
        in COBOUNDARIES for p in S3
    )

    support_edges = [
        {"edge_index": e, "from": list(v), "to": list(w), "axis": axis}
        for e, (v, w, axis) in enumerate(EDGES)
        if (nonzero_class >> e) & 1
    ]
    witness_edges = [
        {"edge_index": e, "from": list(v), "to": list(w), "axis": axis}
        for e, (v, w, axis) in enumerate(EDGES)
        if (witness_mask >> e) & 1
    ]

    return {
        "logical_active_states": ["010", "001"],
        "spectator_cube": {
            "vertices": len(VERTICES), "edges": len(EDGES),
            "squares_before_puncture": len(FACES),
            "graph_cycle_rank": graph_cycle_rank,
        },
        "one_S3_orbit_puncture": {
            "removed_faces": ["x1=0", "x2=0", "x3=0"],
            "retained_squares": len(retained_orbit),
            "rank_d2": rank_orbit,
            "dim_H1_F2": h1_orbit,
            "S3_invariant_H1_cohomology_classes": len(classes_orbit),
            "S3_invariant_nonzero_classes": len(classes_orbit) - 1,
        },
        "full_S3_symmetric_puncture": {
            "removed_faces": ["all six square 2-cells"],
            "retained_squares": 0,
            "rank_d2": rank_full,
            "dim_H1_F2": h1_full,
            "S3_invariant_H1_cohomology_classes": len(classes_full),
            "S3_invariant_nonzero_classes": len(classes_full) - 1,
            "nonzero_invariant_cocycle_representative_edges": support_edges,
            "wilson_minus_one_witness_face": {
                "fixed_axis_zero_based": FACES[witness_face]["fixed_axis"],
                "fixed_bit": FACES[witness_face]["fixed_bit"],
                "boundary_edges": witness_edges,
                "wilson_exponent": 1,
            },
        },
        "logical_two_copy_holonomy": "diag(-1,-1) = -I2",
        "interpretation": (
            "The same S3-invariant scalar cohomology class in both logical "
            "fibres yields central -I2. It is a nontrivial bundle holonomy "
            "but only a global phase on an isolated qubit."
        ),
        "epistemic_status": {
            "EXACT_CERTIFICATE": [
                "one S3 face orbit puncture has H1 dimension 2 but no nonzero S3-invariant scalar class",
                "full six-face puncture has H1 dimension 5 and exactly one nonzero S3-invariant scalar class",
                "the explicit invariant class has a square-boundary Wilson exponent 1",
                "identical class in the two logical fibres induces -I2",
            ],
            "PROVED": [
                "the coordinate-permutation S3 is a subgroup of GL(3,2)",
                "the full GL(3,2) does not act by automorphisms of the cubical Q3 graph",
                "-I2 is projectively trivial and commutes with irreducible SU(2)23",
            ],
            "OPEN": [
                "physical realization and energetic stability of the six-face defect core",
                "extension from the Fano S3 subgroup to full GL(3,2) via a different transport graph",
                "relative-phase interferometry and any noncentral projective logical gate",
            ],
        },
        "scope": "flat scalar Z2 transport on the punctured spectator Q3 complex",
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))

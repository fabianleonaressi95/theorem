#!/usr/bin/env python3
"""T327: verify the oriented S4 action on the six M_T endpoint pairing bits.

The four outward-oriented tetrahedron faces are the boundary orientation of
[0,1,2,3]. For a vertex permutation p, each transported face cycle is compared
with the canonical outward cycle on its image face. The audit checks that the
orientation flip is the same on all four faces (the sign of p). Consequently
the two faces incident to any edge acquire the same branch relabelling, which
cancels in their local matching relation. Thus the induced action on the six
pairing bits is exactly the ordinary permutation action on K4 edges.
"""
from __future__ import annotations

import collections
import itertools
import json

VERTICES = tuple(range(4))
EDGES = tuple(itertools.combinations(VERTICES, 2))
EDGE_INDEX = {edge: i for i, edge in enumerate(EDGES)}
PERMUTATIONS = tuple(itertools.permutations(VERTICES))
GROUP_ORDER = len(PERMUTATIONS)


def outward_faces() -> tuple[tuple[int, int, int], ...]:
    """Boundary-oriented faces of the ordered tetrahedron [0,1,2,3]."""
    faces = []
    for omitted in VERTICES:
        face = [v for v in VERTICES if v != omitted]
        # Boundary formula: sum_i (-1)^i [v_0,...,hat(v_i),...,v_3].
        if omitted % 2:
            face[1], face[2] = face[2], face[1]
        faces.append(tuple(face))
    return tuple(faces)


FACES = outward_faces()
FACE_BY_SET = {frozenset(face): face for face in FACES}


def permutation_sign(permutation: tuple[int, ...]) -> int:
    inversions = sum(
        permutation[i] > permutation[j]
        for i in range(4) for j in range(i + 1, 4)
    )
    return inversions % 2


def cycle_orientation_flip(
    transported: tuple[int, int, int],
    canonical: tuple[int, int, int],
) -> int:
    """0 if same cyclic orientation, 1 if reversed."""
    for shift in range(3):
        rotated = transported[shift:] + transported[:shift]
        if rotated == canonical:
            return 0
        if rotated == tuple(reversed(canonical)):
            return 1
    raise AssertionError("transported face is not the target face cycle")


def face_branch_flips(permutation: tuple[int, ...]) -> dict[frozenset[int], int]:
    flips = {}
    for face in FACES:
        transported = tuple(permutation[v] for v in face)
        target_set = frozenset(transported)
        canonical = FACE_BY_SET[target_set]
        flips[target_set] = cycle_orientation_flip(transported, canonical)
    return flips


def act_oriented(mask: int, permutation: tuple[int, ...]) -> int:
    """Transport endpoint matching bits, including face branch relabelling.

    A bit b encodes branch relation 1 xor b across the two incident faces.
    If face labels flip by eps_a and eps_b, then b' = b xor eps_a xor eps_b.
    """
    flips = face_branch_flips(permutation)
    image = 0
    for index, edge in enumerate(EDGES):
        if not ((mask >> index) & 1):
            continue
        target_edge = tuple(sorted(permutation[v] for v in edge))
        incident_faces = [
            face for face in FACES if set(target_edge) <= set(face)
        ]
        if len(incident_faces) != 2:
            raise AssertionError("each tetrahedron edge must lie in two faces")
        relabel = flips[frozenset(incident_faces[0])] ^ flips[frozenset(incident_faces[1])]
        transported_bit = 1 ^ relabel
        image |= transported_bit << EDGE_INDEX[target_edge]
    # The formula above transports the bit value 1; bit 0 is also transported
    # correctly because the relabelling acts by XOR.
    return image


def act_plain(mask: int, permutation: tuple[int, ...]) -> int:
    image = 0
    for index, (a, b) in enumerate(EDGES):
        if (mask >> index) & 1:
            edge_image = tuple(sorted((permutation[a], permutation[b])))
            image |= 1 << EDGE_INDEX[edge_image]
    return image


def compose(p: tuple[int, ...], q: tuple[int, ...]) -> tuple[int, ...]:
    """q after p."""
    return tuple(q[p[i]] for i in VERTICES)


def classify_orbits() -> list[dict]:
    unseen = set(range(1 << len(EDGES)))
    records = []
    while unseen:
        representative = min(unseen)
        members = frozenset(act_oriented(representative, p) for p in PERMUTATIONS)
        if not members <= unseen:
            raise AssertionError("orbits do not partition the assignment set")
        unseen.difference_update(members)
        stabilizer = sum(
            act_oriented(representative, p) == representative
            for p in PERMUTATIONS
        )
        if len(members) * stabilizer != GROUP_ORDER:
            raise AssertionError("orbit-stabilizer identity failed")
        records.append({
            "representative_mask": representative,
            "orbit_size": len(members),
            "stabilizer_order": stabilizer,
        })
    return sorted(records, key=lambda x: (x["orbit_size"], x["representative_mask"]))


def audit() -> dict:
    face_checks = []
    edge_cancellation_checks = 0
    for permutation in PERMUTATIONS:
        flips = face_branch_flips(permutation)
        parity = permutation_sign(permutation)
        if set(flips.values()) != {parity}:
            raise AssertionError(
                f"face flips are not globally constant for permutation {permutation}: {flips}"
            )
        for edge in EDGES:
            target_edge = tuple(sorted(permutation[v] for v in edge))
            incident = [face for face in FACES if set(target_edge) <= set(face)]
            if len(incident) != 2:
                raise AssertionError("edge-face incidence must be two")
            eps_a = flips[frozenset(incident[0])]
            eps_b = flips[frozenset(incident[1])]
            if eps_a ^ eps_b != 0:
                raise AssertionError("relative branch relabelling did not cancel")
            edge_cancellation_checks += 1
        face_checks.append({
            "permutation": list(permutation),
            "permutation_parity": parity,
            "face_branch_flips": sorted(set(flips.values())),
        })

    # Verify the full group action and agreement with the naive edge action.
    action_checks = 0
    composition_checks = 0
    for mask in range(1 << len(EDGES)):
        for p in PERMUTATIONS:
            if act_oriented(mask, p) != act_plain(mask, p):
                raise AssertionError("oriented and plain edge actions disagree")
            action_checks += 1
            for q in PERMUTATIONS:
                if act_oriented(act_oriented(mask, p), q) != act_oriented(
                    mask, compose(p, q)
                ):
                    raise AssertionError("oriented action violates composition law")
                composition_checks += 1

    orbits = classify_orbits()
    histogram = dict(sorted(collections.Counter(
        record["orbit_size"] for record in orbits
    ).items()))
    fixed_by_permutation_parity = {
        "even_permutations": sum(permutation_sign(p) == 0 for p in PERMUTATIONS),
        "odd_permutations": sum(permutation_sign(p) == 1 for p in PERMUTATIONS),
    }
    result = {
        "status": "PASS" if (
            len(face_checks) == 24
            and edge_cancellation_checks == 144
            and action_checks == 1536
            and composition_checks == 36864
            and len(orbits) == 11
            and sum(record["orbit_size"] for record in orbits) == 64
            and histogram == {1: 2, 3: 2, 4: 2, 6: 2, 12: 3}
        ) else "FAIL",
        "epistemic_status": "EXACT_COMBINATORIAL",
        "oriented_face_convention": "boundary orientation of [0,1,2,3]",
        "group": "S4",
        "group_order": GROUP_ORDER,
        "face_orientation_result": (
            "For every vertex permutation, all four outward face cycles flip "
            "together exactly when the permutation is odd."
        ),
        "relative_branch_relabelling": (
            "At each edge the two incident faces have equal branch-flip bits; "
            "their XOR is zero, so the local matching bit is unchanged apart "
            "from transport of the edge itself."
        ),
        "oriented_action_equals_plain_edge_action": True,
        "checks": {
            "permutations": len(face_checks),
            "edge_cancellations": edge_cancellation_checks,
            "all_assignment_permutation_actions": action_checks,
            "group_composition_checks": composition_checks,
        },
        "orbit_count": len(orbits),
        "orbit_size_histogram": histogram,
        "orbit_representatives": orbits,
        "parity_counts": fixed_by_permutation_parity,
        "scope": (
            "This validates the natural S4 action on the six endpoint pairing "
            "bits under the stated oriented-face convention. It does not show "
            "that the assignments are realizable as rigid-body mechanisms, "
            "compute endpoint Jacobian ranks, prove nonlinear integrability, "
            "or establish a finite M_T-to-M_O path."
        ),
    }
    return result


if __name__ == "__main__":
    report = audit()
    print(json.dumps(report, indent=2))
    if report["status"] != "PASS":
        raise SystemExit("T327 oriented S4 equivariance audit failed")

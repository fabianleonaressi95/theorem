"""Equivariance and incidence-operator audit for the H3-flag/Q6-square bridge.

The source is the 120-element H3 flag torsor. Its rotational A5 subgroup acts
freely with two 60-element cosets. The target is the 240 square 2-faces of Q6,
with the signed six-axis action induced by proper icosahedral rotations.

This audit tests the requested two-sheet equivariant bijection rather than
manufacturing one by enumeration order. The A5 action on Q6 squares has
orbit sizes 30,30,60,60,60, so a free 4-copy source (four 60-orbits) cannot
be A5-equivariantly bijective to the target. It also constructs the genuine
Q6 square-incidence graph Laplacian and reports its shell quotient and
unprojected residual Q=(I-ER)LE.
"""
from collections import deque
from itertools import combinations, product
import numpy as np

from audits.dodeca_icosa_q6_count_bridge import (
    icosahedral_signed_axis_group,
)


def q6_square_faces():
    faces = []
    for varying in combinations(range(6), 2):
        fixed = tuple(i for i in range(6) if i not in varying)
        for bits in product((0, 1), repeat=4):
            faces.append((tuple(varying), tuple(zip(fixed, bits))))
    return faces


def act_on_face(face, signed_element):
    permutation, signs = signed_element
    varying, fixed = face
    return (
        tuple(sorted(permutation[i] for i in varying)),
        tuple(sorted(
            (permutation[i], bit if signs[i] == 1 else 1 - bit)
            for i, bit in fixed
        )),
    )


def orbit_partition(items, action):
    index = {item: i for i, item in enumerate(items)}
    unseen = set(range(len(items)))
    blocks = []
    while unseen:
        seed = min(unseen)
        orbit = {index[action(items[seed], g)] for g in GROUP}
        # A group orbit must be either wholly unseen or wholly contained in
        # an already emitted orbit. A partial overlap signals a broken action.
        if not orbit <= unseen:
            raise AssertionError("group orbits overlap without coinciding")
        blocks.append(sorted(orbit))
        unseen.difference_update(orbit)
    return blocks


GROUP = tuple(icosahedral_signed_axis_group())


def signed_a5_square_orbits():
    faces = q6_square_faces()
    return orbit_partition(faces, act_on_face)


def antipodal_pair_data(faces):
    index = {face: i for i, face in enumerate(faces)}
    tau = []
    for varying, fixed in faces:
        opposite = (varying, tuple((i, 1 - bit) for i, bit in fixed))
        tau.append(index[opposite])
    if any(tau[tau[i]] != i or tau[i] == i for i in range(len(faces))):
        raise AssertionError("Q6 antipode must be fixed-point-free")
    pairs = [tuple(sorted((i, tau[i]))) for i in range(len(faces)) if i < tau[i]]
    return tau, pairs


def act_on_pair(pair, signed_element, faces, face_index, tau):
    image = tuple(sorted(face_index[act_on_face(faces[i], signed_element)] for i in pair))
    return image


def signed_a5_pair_orbits():
    faces = q6_square_faces()
    tau, pairs = antipodal_pair_data(faces)
    pair_index = {pair: i for i, pair in enumerate(pairs)}
    face_index = {face: i for i, face in enumerate(faces)}
    def action(pair, g):
        image = act_on_pair(pair, g, faces, face_index, tau)
        if tau[image[0]] != image[1]:
            raise AssertionError("signed A5 action does not preserve antipodal pairs")
        return pairs[pair_index[image]]
    return orbit_partition(pairs, action)



def signed_a5_antipodal_pair_orbit_audit():
    """Return the orbit profile of the signed A5 action on Q6 square pairs."""
    faces = q6_square_faces()
    _tau, pairs = antipodal_pair_data(faces)
    blocks = signed_a5_pair_orbits()
    sizes = tuple(sorted(len(block) for block in blocks))
    if sum(sizes) != len(pairs):
        raise AssertionError("A5 pair orbits do not partition all Q6 antipodal pairs")
    return {
        "target_pair_count": len(pairs),
        "target_pair_orbit_sizes": sizes,
        "pair_stabilizer_orders": tuple(60 // size for size in sizes),
        "orbit_partition_exact": True,
    }


def square_incidence_graph(faces):
    """Two Q6 squares are adjacent iff they share a 1-cell."""
    edge_to_faces = {}
    for face_id, (varying, fixed) in enumerate(faces):
        fixed_map = dict(fixed)
        for edge_axis in varying:
            other_axis = varying[0] if varying[1] == edge_axis else varying[1]
            for bit in (0, 1):
                edge_fixed = dict(fixed_map)
                edge_fixed[other_axis] = bit
                key = (edge_axis, tuple(sorted(edge_fixed.items())))
                edge_to_faces.setdefault(key, []).append(face_id)
    adjacency = np.zeros((len(faces), len(faces)), dtype=int)
    for incident in edge_to_faces.values():
        for i in incident:
            for j in incident:
                if i != j:
                    adjacency[i, j] = 1
    if not np.array_equal(adjacency, adjacency.T):
        raise AssertionError("square-incidence adjacency must be symmetric")
    return adjacency


def partition_operators(blocks, n):
    E = np.zeros((n, len(blocks)), dtype=float)
    R = np.zeros((len(blocks), n), dtype=float)
    for j, block in enumerate(blocks):
        E[block, j] = 1.0
        R[j, block] = 1.0 / len(block)
    if not np.allclose(R @ E, np.eye(len(blocks))):
        raise AssertionError("RE != I")
    return E, R


def shell_partition(adjacency, base=0):
    distance = np.full(adjacency.shape[0], -1, dtype=int)
    distance[base] = 0
    queue = deque([base])
    while queue:
        u = queue.popleft()
        for v in np.flatnonzero(adjacency[u]):
            if distance[v] < 0:
                distance[v] = distance[u] + 1
                queue.append(int(v))
    if np.any(distance < 0):
        raise AssertionError("Q6 square-incidence graph disconnected")
    blocks = [np.flatnonzero(distance == k).tolist()
              for k in range(int(distance.max()) + 1)]
    return distance, blocks


def full_audit():
    faces = q6_square_faces()
    tau, pairs = antipodal_pair_data(faces)
    square_orbits = signed_a5_square_orbits()
    pair_orbits = signed_a5_pair_orbits()

    # H3 flags are group elements. Left multiplication by A5 preserves each
    # determinant coset and is free; hence two source orbits of size 60.
    flag_orbits = (60, 60)
    # Two independent flag sheets give four regular A5-orbits.
    two_sheet_source_orbits = (60, 60, 60, 60)
    target_square_orbits = tuple(sorted(len(b) for b in square_orbits))
    target_pair_orbits = tuple(sorted(len(b) for b in pair_orbits))

    adjacency = square_incidence_graph(faces)
    degree_values = tuple(sorted(set(int(x) for x in adjacency.sum(axis=1))))
    L = np.diag(adjacency.sum(axis=1)) - adjacency
    distance, blocks = shell_partition(adjacency)
    E, R = partition_operators(blocks, len(faces))
    P = E @ R
    Q = (np.eye(len(faces)) - P) @ L @ E
    quotient = R @ L @ E
    k = np.arange(len(blocks), dtype=float)
    h = 0.5 + k / 120.0 + k * k / 240.0
    residual = quotient @ h - np.full(len(h), 1.0 / 120.0)

    return {
        "a5_order": len(GROUP),
        "flag_a5_orbits": flag_orbits,
        "two_sheet_source_a5_orbits": two_sheet_source_orbits,
        "q6_square_count": len(faces),
        "q6_antipodal_pair_count": len(pairs),
        "q6_square_a5_orbits": target_square_orbits,
        "q6_antipodal_pair_a5_orbits": target_pair_orbits,
        "square_orbit_stabilizer_orders": tuple(60 // n for n in target_square_orbits),
        "pair_orbit_stabilizer_orders": tuple(60 // n for n in target_pair_orbits),
        "two_sheet_equivariant_bijection_possible": (
            two_sheet_source_orbits == target_square_orbits
        ),
        "flag_to_antipodal_pair_equivariant_bijection_possible": (
            tuple(sorted(flag_orbits)) == target_pair_orbits
        ),
        "square_incidence_degree_values": degree_values,
        "square_shell_sizes": tuple(len(b) for b in blocks),
        "partition_RE_error_inf": float(np.linalg.norm(R @ E - np.eye(len(blocks)), ord=np.inf)),
        "projection_idempotence_error_inf": float(np.linalg.norm(P @ P - P, ord=np.inf)),
        "quotient_operator_RLE": quotient,
        "residual_Q_frobenius": float(np.linalg.norm(Q, ord="fro")),
        "residual_Q_inf": float(np.linalg.norm(Q, ord=np.inf)),
        "quadratic_profile": tuple(float(x) for x in h),
        "L_B_h_minus_1_over_120": tuple(float(x) for x in residual),
        "quadratic_curvature_derived": bool(np.allclose(residual, 0.0, atol=1e-12)),
        "status": {
            "A5_target_orbits": "NUMERICALLY_VERIFIED_SIGNED_ROTATION_ACTION",
            "source_orbit_stabilizers": "EXACT_GROUP_ACTION_ARGUMENT",
            "Q6_square_incidence": "EXACT_FINITE_COMBINATORICS",
            "quotient_and_Q": "NUMERICALLY_EVALUATED_FROM_INTEGER_INCIDENCE",
            "flag_to_square_equivariant_bijection": "OBSTRUCTED_FOR_THIS_A5_ACTION",
            "quadratic_law_from_incidence": "NOT_ESTABLISHED",
        },
    }


if __name__ == "__main__":
    result = full_audit()
    for key, value in result.items():
        if key != "quotient_operator_RLE":
            print(f"{key}: {value}")
        else:
            print(f"{key}:\n{value}")

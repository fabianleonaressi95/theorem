"""A5-equivariant twelve-vertex embedding of the icosahedral graph into Q6.

The signed A5 action is the exact Z[phi] action from
dodeca_icosa_q6_count_bridge.  The 12 Q6 codes form one full orbit, and the
icosahedral edge graph maps to Hamming-distance-two edges.
"""
from __future__ import annotations

from itertools import combinations

from audits.dodeca_icosa_q6_count_bridge import icosahedral_signed_axis_group

# T139/T146 icosa_vertices() order:
# -axis0, -axis1, +axis1, +axis0, -axis2, -axis3,
# +axis3, +axis2, -axis4, -axis5, +axis5, +axis4.
VERTEX_AXIS_SIGNS = (
    (0, -1), (1, -1), (1, 1), (0, 1),
    (2, -1), (3, -1), (3, 1), (2, 1),
    (4, -1), (5, -1), (5, 1), (4, 1),
)
BASE_VERTEX = (0, 1)
BASE_CODE = 21


def act_q6_vertex(code, permutation, signs):
    image = 0
    for axis in range(6):
        bit = (code >> axis) & 1
        image_bit = bit if signs[axis] == 1 else 1 - bit
        if image_bit:
            image |= 1 << permutation[axis]
    return image


def act_icosa_vertex(axis_sign, permutation, signs):
    axis, orientation = axis_sign
    return permutation[axis], orientation * signs[axis]


def a5_equivariant_q6_codes():
    """Return twelve Q6 codes in the exact T139 icosahedron vertex order.

    The base code 21 has exactly the order-five stabilizer of the positive
    vertex on axis 0.  Therefore the orbit map is well-defined and bijective.
    """
    group = tuple(sorted(icosahedral_signed_axis_group()))
    stabilizer = [
        g for g in group
        if act_icosa_vertex(BASE_VERTEX, *g) == BASE_VERTEX
    ]
    if len(stabilizer) != 5:
        raise AssertionError("icosahedral vertex stabilizer must have order five")
    if any(act_q6_vertex(BASE_CODE, *g) != BASE_CODE for g in stabilizer):
        raise AssertionError("base Q6 code does not contain the vertex stabilizer")
    codes = []
    for target in VERTEX_AXIS_SIGNS:
        images = {
            act_q6_vertex(BASE_CODE, *g)
            for g in group
            if act_icosa_vertex(BASE_VERTEX, *g) == target
        }
        if len(images) != 1:
            raise AssertionError("equivariant orbit map is not well-defined")
        codes.append(images.pop())
    if len(set(codes)) != 12:
        raise AssertionError("icosahedral vertex map is not injective")
    return tuple(codes)


def audit_a5_vertex_lift(faces, dual_edges):
    group = tuple(sorted(icosahedral_signed_axis_group()))
    codes = a5_equivariant_q6_codes()
    code_set = set(codes)
    edge_set = {tuple(sorted(edge)) for edge in dual_edges}
    hamming_two_edges = set()
    for i, j in combinations(range(12), 2):
        if (codes[i] ^ codes[j]).bit_count() == 2:
            hamming_two_edges.add((i, j))
    if hamming_two_edges != edge_set:
        raise AssertionError("icosahedral graph is not exactly the Hamming-2 graph on the code orbit")
    if len(faces) != 20 or any(
        all(codes[a] in code_set for a in face) is False for face in faces
    ):
        raise AssertionError("unexpected icosahedral triangular face set")
    equivariance = 0
    for permutation, signs in group:
        for i, (axis, orientation) in enumerate(VERTEX_AXIS_SIGNS):
            target = act_icosa_vertex((axis, orientation), permutation, signs)
            j = VERTEX_AXIS_SIGNS.index(target)
            if act_q6_vertex(codes[i], permutation, signs) != codes[j]:
                equivariance += 1
    return {
        "group_order": len(group),
        "orbit_size": len(code_set),
        "vertex_codes": codes,
        "base_stabilizer_order": len(stabilizer),
        "all_60_group_elements_equivariant": equivariance == 0,
        "equivariance_failures": equivariance,
        "icosahedral_edge_count": len(edge_set),
        "hamming_two_edge_count": len(hamming_two_edges),
        "icosahedral_graph_equals_induced_hamming_two_graph": True,
        "antipodal_code_pairs": sum(
            1 for i, j in combinations(range(12), 2)
            if codes[i] ^ codes[j] == 63
        ),
    }

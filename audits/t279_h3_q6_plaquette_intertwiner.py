"""Exact H3-equivariant embedding of the regular flag module into Q6 plaquettes.

H3=A5 x C2 acts on Q6 by even permutations of the first five coordinates
and simultaneous bit-complementation of all six coordinates. The induced
signed action on oriented square 2-cells gives a 240-dimensional module.

A deterministic seed vector has a 120-element linearly independent orbit.
The orbit map embeds the 120-dimensional regular H3 module into C_2(Q6).
All rank claims are certified modulo a prime, hence imply the corresponding
lower bound on rank over Q. No external Python dependencies are required.
"""
from __future__ import annotations

from collections import deque
from itertools import combinations, product

IDENTITY = (0, 1, 2, 3, 4)
A5_REFLECTION_IMAGES = (
    (0, 2, 1, 4, 3),
    (1, 0, 3, 2, 4),
    (0, 4, 3, 2, 1),
)
PRIME = 1_000_003


def compose(p, q):
    return tuple(p[q[i]] for i in range(5))


def inverse(p):
    out = [0] * 5
    for i, j in enumerate(p):
        out[j] = i
    return tuple(out)


def multiply(x, y):
    return compose(x[0], y[0]), (x[1] + y[1]) % 2


def inverse_group(x):
    return inverse(x[0]), x[1]


def exact_h3_group():
    generators = tuple((p, 1) for p in A5_REFLECTION_IMAGES)
    elements = [(IDENTITY, 0)]
    index = {elements[0]: 0}
    queue = deque(elements)
    while queue:
        current = queue.popleft()
        for generator in generators:
            target = multiply(current, generator)
            if target not in index:
                index[target] = len(elements)
                elements.append(target)
                queue.append(target)
    if len(elements) != 120:
        raise AssertionError(f"H3 order is {len(elements)}, not 120")
    return elements, index, generators


def order_of_group_element(g):
    x = (IDENTITY, 0)
    for n in range(1, 121):
        x = multiply(x, g)
        if x == (IDENTITY, 0):
            return n
    raise AssertionError("group element order exceeds 120")


def square_faces():
    faces = []
    for axes in combinations(range(6), 2):
        other = tuple(k for k in range(6) if k not in axes)
        for fixed in product((0, 1), repeat=4):
            faces.append((axes, fixed))
    if len(faces) != 240:
        raise AssertionError("Q6 must have 240 square 2-faces")
    return faces


def act_face(face, g):
    """Image and orientation sign of an oriented face under (p,complement)."""
    p, complement = g
    axes, fixed = face
    old_other = [i for i in range(6) if i not in axes]
    old_values = dict(zip(old_other, fixed))

    def image_axis(i):
        return p[i] if i < 5 else 5

    mapped_axes = [image_axis(i) for i in axes]
    orientation_sign = 1 if mapped_axes[0] < mapped_axes[1] else -1
    new_axes = tuple(sorted(mapped_axes))

    new_values = {}
    for i, value in old_values.items():
        new_values[image_axis(i)] = value ^ complement
    new_other = [i for i in range(6) if i not in new_axes]
    return (new_axes, tuple(new_values[i] for i in new_other)), orientation_sign


def edge_index(axis, lower_vertex):
    fixed = tuple(lower_vertex[k] for k in range(6) if k != axis)
    encoded = sum(bit << (4 - n) for n, bit in enumerate(fixed))
    return axis * 32 + encoded


def square_boundary(face):
    axes, fixed = face
    i, j = axes
    other = [k for k in range(6) if k not in axes]
    base = [0] * 6
    for k, bit in zip(other, fixed):
        base[k] = bit

    v0 = tuple(base)
    vi = base.copy()
    vi[i] = 1
    vi = tuple(vi)
    vj = base.copy()
    vj[j] = 1
    vj = tuple(vj)

    # Boundary of the positively oriented (i,j)-square:
    # +e_i(v0) + e_j(v_i) - e_i(v_j) - e_j(v0).
    return {
        edge_index(i, v0): 1,
        edge_index(j, vi): 1,
        edge_index(i, vj): -1,
        edge_index(j, v0): -1,
    }


def act_edge(edge, g, edges, edge_lookup):
    p, complement = g
    axis, fixed = edge
    old_other = [i for i in range(6) if i != axis]
    old_values = dict(zip(old_other, fixed))

    def image_axis(i):
        return p[i] if i < 5 else 5

    new_axis = image_axis(axis)
    new_other = [i for i in range(6) if i != new_axis]
    new_values = {
        image_axis(i): value ^ complement
        for i, value in old_values.items()
    }
    image = (new_axis, tuple(new_values[i] for i in new_other))
    # Global complement reverses the positive orientation of every edge.
    return edge_lookup[image], (-1 if complement else 1)


def edge_cells():
    edges = []
    for axis in range(6):
        other = [i for i in range(6) if i != axis]
        for fixed in product((0, 1), repeat=5):
            edges.append((axis, fixed))
    return edges


def rank_mod_prime(matrix, prime=PRIME):
    """Dense exact Gaussian elimination over F_prime."""
    a = [[value % prime for value in row] for row in matrix]
    nrows = len(a)
    ncols = len(a[0]) if a else 0
    pivot_row = 0
    for col in range(ncols):
        pivot = next((r for r in range(pivot_row, nrows)
                      if a[r][col] % prime), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        inv_pivot = pow(a[pivot_row][col], prime - 2, prime)
        a[pivot_row] = [(x * inv_pivot) % prime for x in a[pivot_row]]
        for r in range(pivot_row + 1, nrows):
            factor = a[r][col]
            if factor:
                a[r] = [(a[r][j] - factor * a[pivot_row][j]) % prime
                        for j in range(ncols)]
        pivot_row += 1
        if pivot_row == nrows:
            break
    return pivot_row


def build_orbit_intertwiner(elements, faces, face_lookup):
    """T[:,g] = rho(g)v, with a fixed, explicit integer seed v."""
    seed = [
        ((i + 1) ** 3 + 3 * (i + 1) ** 2 + 7 * (i + 1) + 11) % 101 - 50
        for i in range(len(faces))
    ]
    n = len(faces)
    m = len(elements)
    matrix = [[0] * m for _ in range(n)]
    actions = []
    for col, g in enumerate(elements):
        action = [act_face(face, g) for face in faces]
        actions.append(action)
        for source, (image, sign) in enumerate(action):
            matrix[face_lookup[image]][col] = sign * seed[source]
    return seed, matrix, actions


def verify_action_composition(elements, index, faces, face_lookup, actions):
    for gi, g in enumerate(elements):
        for hi, h in enumerate(elements):
            ghi = index[multiply(g, h)]
            for f_index, face in enumerate(faces):
                image_h, sign_h = actions[hi][f_index]
                image_g, sign_g = actions[gi][face_lookup[image_h]]
                image_direct, sign_direct = actions[ghi][f_index]
                if image_direct != image_g or sign_direct != sign_g * sign_h:
                    raise AssertionError("signed face action is not a representation")


def verify_boundary_equivariance(generators, faces, face_lookup, edges, edge_lookup):
    boundaries = [square_boundary(face) for face in faces]
    for g in generators:
        face_action = [act_face(face, g) for face in faces]
        edge_action = [
            act_edge(edge, g, edges, edge_lookup) for edge in edges
        ]
        for f_index, boundary in enumerate(boundaries):
            image_face, face_sign = face_action[f_index]
            target = {
                edge: face_sign * coefficient
                for edge, coefficient in boundaries[face_lookup[image_face]].items()
            }
            transformed = {}
            for edge_id, coefficient in boundary.items():
                source_edge = edges[edge_id]
                image_edge_id, edge_sign = act_edge(
                    source_edge, g, edges, edge_lookup
                )
                transformed[image_edge_id] = (
                    transformed.get(image_edge_id, 0) + edge_sign * coefficient
                )
            transformed = {k: v for k, v in transformed.items() if v}
            if transformed != target:
                raise AssertionError("D2 is not equivariant under a Coxeter generator")


def build_h3_laplacian(elements, index, generators):
    n = len(elements)
    adjacency = [[0] * n for _ in range(n)]
    for i, element in enumerate(elements):
        for generator in generators:
            j = index[multiply(element, generator)]
            adjacency[i][j] += 1
    laplacian = [
        [(3 if i == j else 0) - adjacency[i][j] for j in range(n)]
        for i in range(n)
    ]
    laplacian_squared = [
        [sum(laplacian[i][k] * laplacian[k][j] for k in range(n))
         for j in range(n)]
        for i in range(n)
    ]
    return laplacian, laplacian_squared


def boundary_times_intertwiner(faces, face_lookup, edges, T):
    """Compute C=D2*T as an exact integer 192x120 matrix."""
    C = [[0] * 120 for _ in range(192)]
    for f_index, face in enumerate(faces):
        boundary = square_boundary(face)
        for edge_id, coefficient in boundary.items():
            row = C[edge_id]
            trow = T[f_index]
            for col in range(120):
                row[col] += coefficient * trow[col]
    return C


def audit():
    elements, group_index, generators = exact_h3_group()
    faces = square_faces()
    face_lookup = {face: i for i, face in enumerate(faces)}
    if len(face_lookup) != 240:
        raise AssertionError("face indexing is not injective")

    # Coxeter pair-product orders (5,3,2), independently of the cube action.
    pair_orders = tuple(
        order_of_group_element(multiply(generators[i], generators[j]))
        for i, j in ((0, 1), (1, 2), (0, 2))
    )
    if pair_orders != (5, 3, 2):
        raise AssertionError(f"wrong H3 Coxeter pair orders: {pair_orders}")

    seed, T, actions = build_orbit_intertwiner(
        elements, faces, face_lookup
    )
    rank = rank_mod_prime(T)
    if rank != 120:
        raise AssertionError(f"orbit map has rank {rank}, expected 120")

    verify_action_composition(
        elements, group_index, faces, face_lookup, actions
    )

    edges = edge_cells()
    edge_lookup = {edge: i for i, edge in enumerate(edges)}
    if len(edges) != 192:
        raise AssertionError("Q6 must have 192 edges")
    verify_boundary_equivariance(
        generators, faces, face_lookup, edges, edge_lookup
    )

    laplacian, laplacian_squared = build_h3_laplacian(
        elements, group_index, generators
    )
    trace_l2 = sum(laplacian_squared[i][i] for i in range(120))
    if trace_l2 != 1440:
        raise AssertionError("unexpected H3 Laplacian-square trace")

    C = boundary_times_intertwiner(faces, face_lookup, edges, T)
    # Find an exact matrix-entry witness against equality of the unnormalised
    # pullback T^T D2^T D2 T and L_H3^2. The group enumeration order fixes
    # the witness indices, so discover them rather than hard-coding indices.
    direct_mismatch = None
    for i in range(120):
        for j in range(120):
            pullback_ij = sum(C[e][i] * C[e][j] for e in range(192))
            if pullback_ij != laplacian_squared[i][j]:
                direct_mismatch = {
                    "row": i, "column": j,
                    "pullback_entry": pullback_ij,
                    "H3_laplacian_square_entry": laplacian_squared[i][j],
                }
                break
        if direct_mismatch is not None:
            break
    if direct_mismatch is None:
        raise AssertionError("unexpected equality of direct operators")

    # tr(D2^T D2 / 240) = (240 square boundaries * 4 edges)/240 = 4.
    plaquette_frame_trace = 4
    h3_quadratic_trace = trace_l2 // 240
    if h3_quadratic_trace != 6:
        raise AssertionError("unexpected H3 quadratic trace")
    # T has full column rank, so G=T^T T is positive definite.
    # U=T G^(-1/2) is an isometric H3-intertwiner by polar decomposition.
    # For F=D2^T D2/240 >=0, tr(U^T F U)<=tr(F)=4, not 6.
    return {
        "group": {
            "name": "H3 = A5 x C2",
            "order": len(elements),
            "coxeter_pair_product_orders": pair_orders,
            "cube_action": "A5 permutes coordinates 0..4; C2 complements all six bits",
            "action_on_oriented_square": "permuted axes carry wedge orientation; global complement has determinant +1 on 2-planes",
        },
        "Q6": {"vertices": 64, "edges": len(edges), "square_faces": len(faces)},
        "intertwiner": {
            "definition": "T(e_g)=rho_Q6^(2)(g)v",
            "seed": "v_i=((i+1)^3+3(i+1)^2+7(i+1)+11) mod 101 - 50, face order lexicographic",
            "shape": [240, 120],
            "rank_mod_prime": rank,
            "prime": PRIME,
            "rational_full_column_rank": True,
            "equivariant_for_full_H3": True,
            "boundary_equivariance_checked_on_Coxeter_generators": True,
            "isometric_after_polar_normalization": True,
            "canonical_geometric_seed": False,
        },
        "operator_comparison": {
            "face_operator": "F_Q6 = D2^T D2 / 240",
            "trace_F_Q6": plaquette_frame_trace,
            "trace_LH3_squared_over_240": h3_quadratic_trace,
            "first_exact_entry_mismatch": direct_mismatch,
            "direct_operator_identity": "REFUTED",
            "isometric_compression_identity": "REFUTED",
            "isometric_trace_bound": "tr(U^T F_Q6 U) <= 4 < 6 = tr(L_H3^2/240)",
        },
        "epistemic_status": {
            "H3_regular_module_embeds_in_oriented_Q6_square_chains": "EXACT_CERTIFICATE",
            "polar_isometric_H3_intertwiner_exists": "PROVED",
            "this_seed_is_canonical_or_geometric": "NO",
            "direct_Q6_face_energy_equals_H3_quadratic_term": "REFUTED",
            "a canonical seed/operator intertwiner with a derived physical normalization": "OPEN",
        },
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))

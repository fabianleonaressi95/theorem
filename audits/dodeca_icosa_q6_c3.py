"""C3 (120-degree) action audit for H3 flags and Q6 square faces.

The Q6 action uses the signed permutation representation on the six antipodal
icosahedral vertex axes. It does NOT approximate a rotated Cartesian axis by
its nearest coordinate axis. H3 enumeration is floating-point Coxeter data;
all orbit and projector dimensions are finite permutation identities once
those actions have been constructed.
"""
from itertools import combinations, product
import numpy as np

from audits.dodeca_icosa_q6_count_bridge import icosahedral_signed_axis_group


def _h3_flag_c3_permutation():
    gram = np.array([
        [1.0, -np.cos(np.pi / 5.0), 0.0],
        [-np.cos(np.pi / 5.0), 1.0, -0.5],
        [0.0, -0.5, 1.0],
    ])
    roots = np.linalg.cholesky(gram).T
    reflections = []
    for i in range(3):
        v = roots[:, i]
        reflections.append(np.eye(3) - 2.0 * np.outer(v, v))

    def key(matrix):
        return tuple(np.round(matrix, 8).ravel())

    identity = np.eye(3)
    matrices = {key(identity): identity}
    frontier = [identity]
    while frontier:
        current = frontier.pop()
        for reflection in reflections:
            candidate = current @ reflection
            candidate_key = key(candidate)
            if candidate_key not in matrices:
                matrices[candidate_key] = candidate
                frontier.append(candidate)
    elements = list(matrices.values())
    if len(elements) != 120:
        raise AssertionError(f"H3 enumeration produced {len(elements)}, not 120")
    index = {key(matrix): i for i, matrix in enumerate(elements)}
    proper_order_three = [
        matrix for matrix in elements
        if np.linalg.det(matrix) > 0.999999
        and np.allclose(np.linalg.matrix_power(matrix, 3), identity, atol=1e-8)
        and not np.allclose(matrix, identity, atol=1e-8)
    ]
    if not proper_order_three:
        raise AssertionError("no proper order-three element found in H3")
    generator = min(proper_order_three, key=key)
    permutation = np.asarray([
        index[key(generator @ matrix)] for matrix in elements
    ], dtype=int)
    if not np.array_equal(permutation[permutation[permutation]], np.arange(120)):
        raise AssertionError("H3 flag action does not have order three")
    return permutation, elements, reflections


def _signed_compose(g, h):
    """Composition g after h for signed coordinate permutations."""
    p, s = g
    q, t = h
    return (
        tuple(p[q[i]] for i in range(6)),
        tuple(t[i] * s[q[i]] for i in range(6)),
    )


def _signed_c3_generator():
    group = icosahedral_signed_axis_group()
    identity = (tuple(range(6)), (1,) * 6)
    candidates = []
    for element in group:
        if element == identity:
            continue
        square = _signed_compose(element, element)
        cube = _signed_compose(element, square)
        if cube == identity and square != identity:
            candidates.append(element)
    if not candidates:
        raise AssertionError("signed icosahedral A5 contains no order-three element")
    return min(candidates), len(group)


def q6_square_faces():
    faces = []
    for varying in combinations(range(6), 2):
        fixed = tuple(i for i in range(6) if i not in varying)
        for bits in product((0, 1), repeat=4):
            faces.append((varying, tuple(zip(fixed, bits))))
    return faces


def _act_on_square(face, signed_element):
    permutation, signs = signed_element
    varying, fixed = face
    return (
        tuple(sorted(permutation[i] for i in varying)),
        tuple(sorted(
            (permutation[i], bit if signs[i] == 1 else 1 - bit)
            for i, bit in fixed
        )),
    )


def _permutation_from_action(items, action):
    index = {item: i for i, item in enumerate(items)}
    return np.asarray([index[action(item)] for item in items], dtype=int)


def _cycles(permutation):
    seen = set()
    sizes = []
    for seed in range(len(permutation)):
        if seed in seen:
            continue
        current = seed
        size = 0
        while current not in seen:
            seen.add(current)
            size += 1
            current = int(permutation[current])
        if current != seed:
            raise AssertionError("permutation orbit did not close at its seed")
        sizes.append(size)
    return tuple(sorted(sizes))


def _antipodal_pairs(faces):
    index = {face: i for i, face in enumerate(faces)}
    tau = []
    for varying, fixed in faces:
        opposite = (varying, tuple((axis, 1 - bit) for axis, bit in fixed))
        tau.append(index[opposite])
    if any(tau[tau[i]] != i or tau[i] == i for i in range(len(faces))):
        raise AssertionError("Q6 antipodal map must be fixed-point-free")
    pairs = [tuple(sorted((i, tau[i]))) for i in range(len(faces)) if i < tau[i]]
    return np.asarray(tau, dtype=int), pairs


def _pair_permutation(face_permutation, tau, pairs):
    pair_index = {pair: i for i, pair in enumerate(pairs)}
    result = []
    for a, b in pairs:
        image = tuple(sorted((
            int(face_permutation[a]), int(face_permutation[b])
        )))
        if tau[image[0]] != image[1]:
            raise AssertionError("C3 action does not commute with Q6 antipode")
        result.append(pair_index[image])
    return np.asarray(result, dtype=int)


def _equivariant_bijection(source_permutation, target_permutation):
    """Deterministic orbitwise C3 bijection; not a geometric/incidence map."""
    source_cycles, target_cycles = [], []
    for permutation, destination in (
        (source_permutation, source_cycles),
        (target_permutation, target_cycles),
    ):
        seen = set()
        for seed in range(len(permutation)):
            if seed in seen:
                continue
            cycle, current = [], seed
            while current not in seen:
                seen.add(current)
                cycle.append(current)
                current = int(permutation[current])
            if current != seed:
                raise AssertionError("non-cyclic orbit in C3 permutation")
            destination.append(cycle)
    if len(source_cycles) != len(target_cycles):
        raise AssertionError("C3 orbit counts differ")
    mapping = np.full(len(source_permutation), -1, dtype=int)
    for source_cycle, target_cycle in zip(source_cycles, target_cycles):
        if len(source_cycle) != len(target_cycle):
            raise AssertionError("C3 orbit lengths differ")
        for source, target in zip(source_cycle, target_cycle):
            mapping[source] = target
    if len(set(mapping.tolist())) != len(mapping):
        raise AssertionError("constructed C3 map is not bijective")
    if not np.array_equal(mapping[source_permutation], target_permutation[mapping]):
        raise AssertionError("constructed map is not C3-equivariant")
    return mapping


def _spectral_projector_dimensions(permutation):
    n = len(permutation)
    P = np.zeros((n, n), dtype=complex)
    P[permutation, np.arange(n)] = 1.0
    P2 = P @ P
    identity = np.eye(n, dtype=complex)
    omega = np.exp(2j * np.pi / 3.0)
    omega_bar = np.conjugate(omega)
    projectors = (
        (identity + P + P2) / 3.0,
        (identity + omega_bar * P + omega * P2) / 3.0,
        (identity + omega * P + omega_bar * P2) / 3.0,
    )
    dimensions = tuple(
        int(round(float(np.real(np.trace(projector)))))
        for projector in projectors
    )
    errors = {
        "P_cubed_identity_inf": float(np.linalg.norm(P2 @ P - identity, ord=np.inf)),
        "projector_sum_inf": float(np.linalg.norm(sum(projectors) - identity, ord=np.inf)),
        "projector_idempotence_inf": max(
            float(np.linalg.norm(projector @ projector - projector, ord=np.inf))
            for projector in projectors
        ),
        "projector_orthogonality_inf": max(
            float(np.linalg.norm(projectors[i] @ projectors[j], ord=np.inf))
            for i in range(3) for j in range(3) if i != j
        ),
    }
    return dimensions, errors, P, projectors



def _square_boundary_edges(face):
    """Return the four Q6 1-faces in the boundary of a square 2-face."""
    varying, fixed = face
    fixed_map = dict(fixed)
    edges = set()
    for axis in varying:
        other_varying = next(i for i in varying if i != axis)
        for bit in (0, 1):
            assignments = dict(fixed_map)
            assignments[other_varying] = bit
            edges.add((axis, tuple(sorted(assignments.items()))))
    return frozenset(edges)


def q6_antipodal_pair_edge_incidence(pairs, faces, tau):
    """Natural graph on antipodal square pairs: adjacency means sharing a Q6 edge.

    This is an incidence-defined candidate target for the flag graph. It is
    deliberately not tailored to force degree three.
    """
    pair_boundaries = []
    for a, b in pairs:
        pair_boundaries.append(
            _square_boundary_edges(faces[a]) | _square_boundary_edges(faces[b])
        )
    n = len(pairs)
    adjacency = np.zeros((n, n), dtype=int)
    for i in range(n):
        for j in range(i + 1, n):
            if pair_boundaries[i] & pair_boundaries[j]:
                adjacency[i, j] = adjacency[j, i] = 1
    return adjacency, tuple(len(edges) for edges in pair_boundaries)


def c3_incidence_bridge_audit(pair_permutation, pairs, faces, tau,
                              flag_laplacian):
    adjacency, boundary_sizes = q6_antipodal_pair_edge_incidence(
        pairs, faces, tau
    )
    degree = adjacency.sum(axis=1)
    if not np.array_equal(adjacency, adjacency.T):
        raise AssertionError("Q6 pair edge-incidence graph is not symmetric")
    P = np.zeros_like(adjacency)
    P[pair_permutation, np.arange(len(pair_permutation))] = 1
    equivariance_error = int(np.max(np.abs(P @ adjacency - adjacency @ P)))
    flag_degree = np.diag(flag_laplacian)
    pair_degree_histogram = {
        int(value): int(np.sum(degree == value))
        for value in sorted(set(degree.tolist()))
    }
    # Any graph isomorphism from the 3-regular flag graph to this incidence
    # graph would preserve degrees. This test can reject this canonical
    # incidence candidate without claiming to rule out all possible maps.
    degree_obstruction = (
        len(set(flag_degree.tolist())) == 1
        and len(set(degree.tolist())) == 1
        and int(flag_degree[0]) != int(degree[0])
    )
    return {
        "q6_pair_boundary_edge_counts": tuple(sorted(set(boundary_sizes))),
        "q6_pair_edge_incidence_degree_histogram": pair_degree_histogram,
        "q6_pair_edge_incidence_regular_degree": (
            int(degree[0]) if len(set(degree.tolist())) == 1 else None
        ),
        "q6_pair_edge_incidence_c3_commutator_inf": equivariance_error,
        "flag_graph_degree": int(flag_degree[0]),
        "canonical_edge_incidence_degree_obstruction": bool(degree_obstruction),
        "interpretation": (
            "The natural shared-Q6-edge adjacency on antipodal square pairs "
            "is C3-invariant, but its degree differs from the 3-regular H3 "
            "flag graph; hence no graph isomorphism can preserve this chosen "
            "incidence adjacency. This rejects this candidate relation only."
        ),
    }

def c3_audit():
    flag_permutation, h3_elements, reflections = _h3_flag_c3_permutation()
    flag_orbits = _cycles(flag_permutation)
    if flag_orbits != (3,) * 40:
        raise AssertionError("H3 flags should form forty free C3 orbits")

    faces = q6_square_faces()
    signed_generator, a5_order = _signed_c3_generator()
    face_permutation = _permutation_from_action(
        faces, lambda face: _act_on_square(face, signed_generator)
    )
    face_orbits = _cycles(face_permutation)
    tau, pairs = _antipodal_pairs(faces)
    pair_permutation = _pair_permutation(face_permutation, tau, pairs)
    pair_orbits = _cycles(pair_permutation)

    flag_dims, flag_errors, P_flags, flag_projectors = (
        _spectral_projector_dimensions(flag_permutation)
    )
    face_dims, face_errors, _, _ = _spectral_projector_dimensions(face_permutation)
    pair_dims, pair_errors, _, _ = _spectral_projector_dimensions(pair_permutation)

    index = {
        tuple(np.round(matrix, 8).ravel()): i
        for i, matrix in enumerate(h3_elements)
    }
    adjacency = np.zeros((120, 120), dtype=int)
    for i, matrix in enumerate(h3_elements):
        for reflection in reflections:
            j = index[tuple(np.round(matrix @ reflection, 8).ravel())]
            adjacency[i, j] = 1
    if not np.array_equal(adjacency, adjacency.T):
        raise AssertionError("H3 flag adjacency is not symmetric")
    L = np.diag(adjacency.sum(axis=1)) - adjacency
    commutator_error = float(np.linalg.norm(L @ P_flags - P_flags @ L, ord=np.inf))
    cross_sector_error = max(
        float(np.linalg.norm(flag_projectors[i] @ L @ flag_projectors[j], ord=np.inf))
        for i in range(3) for j in range(3) if i != j
    )

    sector_spectra = []
    for projector in flag_projectors:
        U, singular_values, _ = np.linalg.svd(projector)
        rank = int(np.sum(singular_values > 0.5))
        basis = U[:, :rank]
        restricted = basis.conj().T @ L @ basis
        sector_spectra.append(tuple(float(x) for x in np.linalg.eigvalsh(restricted)))

    mapping = _equivariant_bijection(flag_permutation, pair_permutation)
    incidence_bridge = c3_incidence_bridge_audit(
        pair_permutation, pairs, faces, tau, L
    )
    return {
        "a5_order": a5_order,
        "h3_flag_count": len(flag_permutation),
        "flag_c3_orbit_sizes": flag_orbits,
        "flag_orbit_count": len(flag_orbits),
        "q6_square_count": len(faces),
        "q6_square_c3_orbit_sizes": face_orbits,
        "q6_square_fixed_count": face_orbits.count(1),
        "q6_square_orbit_count": len(face_orbits),
        "q6_antipodal_pair_count": len(pairs),
        "q6_pair_c3_orbit_sizes": pair_orbits,
        "q6_pair_fixed_count": pair_orbits.count(1),
        "q6_pair_orbit_count": len(pair_orbits),
        "flag_projector_dimensions": flag_dims,
        "square_projector_dimensions": face_dims,
        "pair_projector_dimensions": pair_dims,
        "flag_projector_errors": flag_errors,
        "square_projector_errors": face_errors,
        "pair_projector_errors": pair_errors,
        "flag_laplacian_commutator_inf": commutator_error,
        "flag_cross_sector_inf": cross_sector_error,
        "flag_sector_spectra": tuple(sector_spectra),
        "flag_pair_c3_equivariant_bijection_exists": True,
        "constructed_flag_to_pair_map": tuple(int(x) for x in mapping),
        "map_is_geometric_or_incidence_preserving": False,
        "incidence_bridge_audit": incidence_bridge,
        "interpretation": (
            "Both 120-element C3-sets are free with forty 3-cycles, so they "
            "are isomorphic as C3-sets. The deterministic orbit matching is "
            "not a geometric or incidence-preserving identification."
        ),
        "status": {
            "finite_orbit_counts": "EXACT_COMBINATORIAL",
            "h3_rotation_realization": "NUMERICALLY_VERIFIED",
            "signed_icosahedral_axis_realization": "NUMERICALLY_VERIFIED",
            "C3_module_isomorphism": "EXACT_COMBINATORIAL",
            "geometric_flag_pair_correspondence": "OPEN",
        },
    }


if __name__ == "__main__":
    result = c3_audit()
    for key, value in result.items():
        if key != "constructed_flag_to_pair_map":
            print(f"{key}: {value}")

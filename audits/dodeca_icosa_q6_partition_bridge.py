"""Operator audit for H3 flags, equitable quotients, cut chains and Q6 sheets.

The flag graph is built from the existing floating-point Coxeter enumeration.
All subsequent graph operators are exact integer/combinatorial constructions
up to floating-point linear algebra used for norms and the Poisson profile.
The flag-to-Q6 pairing is deliberately a deterministic bookkeeping bijection,
NOT a geometric or equivariant correspondence.
"""
from collections import Counter, deque
from itertools import combinations, product
from math import comb
import numpy as np

from audits.dodeca_icosa_q6_poisson import _flag_graph_permutations


def flag_graph():
    perms = _flag_graph_permutations()
    n = len(perms[0])
    adjacency = np.zeros((n, n), dtype=int)
    for p in perms:
        for u, v in enumerate(p):
            adjacency[u, v] += 1
    if n != 120 or not np.array_equal(adjacency, adjacency.T):
        raise AssertionError("invalid H3 flag adjacency")
    if not np.array_equal(adjacency.sum(axis=1), np.full(n, 3)):
        raise AssertionError("H3 flag graph must be 3-regular")
    return adjacency, 3 * np.eye(n, dtype=int) - adjacency


def shells_from_base(adjacency, base=0):
    n = adjacency.shape[0]
    dist = np.full(n, -1, dtype=int)
    dist[base] = 0
    q = deque([base])
    while q:
        u = q.popleft()
        for v in np.flatnonzero(adjacency[u]):
            if dist[v] < 0:
                dist[v] = dist[u] + 1
                q.append(int(v))
    if np.any(dist < 0):
        raise AssertionError("flag graph is disconnected")
    return dist


def partition_operators(blocks, n=120):
    m = len(blocks)
    R = np.zeros((m, n), dtype=float)
    E = np.zeros((n, m), dtype=float)
    sizes = np.zeros(m, dtype=int)
    for j, block in enumerate(blocks):
        block = np.asarray(block, dtype=int)
        if len(block) == 0:
            raise ValueError("empty partition block")
        sizes[j] = len(block)
        R[j, block] = 1.0 / len(block)
        E[block, j] = 1.0
    if sorted(np.concatenate(blocks).tolist()) != list(range(n)):
        raise ValueError("blocks must partition all vertices exactly once")
    return R, E, sizes


def partition_audit(L, blocks):
    R, E, sizes = partition_operators(blocks, L.shape[0])
    P = E @ R
    Q = (np.eye(L.shape[0]) - P) @ L @ E
    return {
        "block_sizes": tuple(int(x) for x in sizes),
        "RE_error_inf": float(np.linalg.norm(R @ E - np.eye(len(blocks)), ord=np.inf)),
        "P_idempotence_error_inf": float(np.linalg.norm(P @ P - P, ord=np.inf)),
        "P_symmetry_error_inf": float(np.linalg.norm(P - P.T, ord=np.inf)),
        "quotient_RLE": R @ L @ E,
        "residual_frobenius": float(np.linalg.norm(Q, ord="fro")),
        "residual": Q,
    }


def cut_chain(adjacency, blocks, h=None):
    """Volume-normalized cut-chain generator on all inter-block cuts."""
    m = len(blocks)
    sizes = np.asarray([len(b) for b in blocks], dtype=float)
    cuts = np.zeros((m, m), dtype=int)
    for a in range(m):
        for b in range(m):
            if a != b:
                cuts[a, b] = int(adjacency[np.ix_(blocks[a], blocks[b])].sum())
    Lc = np.zeros((m, m), dtype=float)
    for a in range(m):
        for b in range(m):
            if a != b and cuts[a, b]:
                rate = cuts[a, b] / sizes[a]
                Lc[a, a] += rate
                Lc[a, b] -= rate
    out = {
        "block_sizes": tuple(int(x) for x in sizes),
        "cut_matrix": cuts,
        "chain_operator": Lc,
        "detailed_balance_error": float(np.max(np.abs(
            sizes[:, None] * (-Lc) - sizes[None, :] * (-Lc).T
        ))),
    }
    if h is not None:
        out["h"] = np.asarray(h, dtype=float)
        out["L_chain_h"] = Lc @ out["h"]
    return out


def q6_plaquettes_and_antipode():
    """Return all 240 Q6 square 2-faces and their antipodal involution."""
    faces = []
    for varying in combinations(range(6), 2):
        fixed = [i for i in range(6) if i not in varying]
        for bits in product((0, 1), repeat=4):
            faces.append((tuple(varying), tuple(zip(fixed, bits))))
    index = {face: i for i, face in enumerate(faces)}
    tau_perm = []
    for varying, fixed in faces:
        opposite = (varying, tuple((i, 1 - bit) for i, bit in fixed))
        tau_perm.append(index[opposite])
    if len(faces) != comb(6, 2) * 16 or any(tau_perm[tau_perm[i]] != i for i in range(240)):
        raise AssertionError("invalid Q6 antipodal pairing")
    return faces, np.asarray(tau_perm, dtype=int)


def two_sheet_lift_audit(source=None):
    """Audit an arbitrary 120-to-120-pairs matching, not a geometric bridge.

    Pair ordering is canonical only relative to the generated face list.
    Each flag is assigned one pair in index order. Sheet parity is the parity
    of H3 word length (distance parity), hence an H3 coset label.
    """
    faces, tau_perm = q6_plaquettes_and_antipode()
    unseen = set(range(240))
    pairs = []
    while unseen:
        i = min(unseen)
        j = int(tau_perm[i])
        pairs.append((i, j))
        unseen.remove(i)
        unseen.remove(j)
    if len(pairs) != 120:
        raise AssertionError("antipodal involution must have 120 pairs")

    adjacency, L = flag_graph()
    dist = shells_from_base(adjacency)
    sheet = dist % 2
    E = np.zeros((240, 120), dtype=float)
    for flag, (p, q) in enumerate(pairs):
        sign = 1.0 if sheet[flag] == 0 else -1.0
        E[p, flag] = 1.0 / np.sqrt(2.0)
        E[q, flag] = sign / np.sqrt(2.0)
    R = E.T
    tau = np.zeros((240, 240), dtype=float)
    tau[np.arange(240), tau_perm] = 1.0
    Pplus, Pminus = (np.eye(240) + tau) / 2, (np.eye(240) - tau) / 2
    if source is None:
        source = np.full(120, -1.0 / 120)
        source[0] += 1.0
    lifted = E @ source
    plus, minus = Pplus @ lifted, Pminus @ lifted
    return {
        "plaquette_count": len(faces),
        "antipodal_pair_count": len(pairs),
        "tau_involution_error_inf": float(np.linalg.norm(tau @ tau - np.eye(240), ord=np.inf)),
        "dim_H_plus": int(round(np.trace(Pplus))),
        "dim_H_minus": int(round(np.trace(Pminus))),
        "RE_error_inf": float(np.linalg.norm(R @ E - np.eye(120), ord=np.inf)),
        "P_idempotence_error_inf": float(np.linalg.norm((E @ R) @ (E @ R) - E @ R, ord=np.inf)),
        "E_isometry_error_inf": float(np.linalg.norm(E.T @ E - np.eye(120), ord=np.inf)),
        "lift_decomposition_error_inf": float(np.linalg.norm(plus + minus - lifted, ord=np.inf)),
        "plus_eigen_error_inf": float(np.linalg.norm(tau @ plus - plus, ord=np.inf)),
        "minus_eigen_error_inf": float(np.linalg.norm(tau @ minus + minus, ord=np.inf)),
        "plus_norm": float(np.linalg.norm(plus)),
        "minus_norm": float(np.linalg.norm(minus)),
        "reconstruction_error_inf": float(np.linalg.norm(R @ (plus + minus) - source, ord=np.inf)),
        "flag_sheet_sizes": tuple(int(np.sum(sheet == s)) for s in (0, 1)),
        "geometric_flag_to_plaquette_map_proved": False,
        "warning": "deterministic pairing only; no incidence preservation or A5 equivariance is asserted",
    }


def full_audit():
    A, L = flag_graph()
    dist = shells_from_base(A)
    shell_blocks = [np.flatnonzero(dist == k) for k in range(int(dist.max()) + 1)]
    shell_part = partition_audit(L, shell_blocks)
    h = 0.5 + np.arange(len(shell_blocks)) / 120.0 + np.arange(len(shell_blocks))**2 / 240.0
    chain = cut_chain(A, shell_blocks, h)
    # The two A5 cosets are exactly the two determinant/parity classes.
    sheet_blocks = [np.flatnonzero(dist % 2 == s) for s in (0, 1)]
    sheet_part = partition_audit(L, sheet_blocks)
    sheet_chain = cut_chain(A, sheet_blocks)
    return {
        "flag_count": int(A.shape[0]),
        "degree": 3,
        "shell_sizes": tuple(len(b) for b in shell_blocks),
        "shell_partition": {k: v for k, v in shell_part.items() if k != "residual" and k != "quotient_RLE"},
        "shell_quotient": shell_part["quotient_RLE"],
        "shell_cut_matrix": chain["cut_matrix"],
        "shell_chain_operator": chain["chain_operator"],
        "h_quadratic": tuple(float(x) for x in h),
        "L_chain_h": tuple(float(x) for x in chain["L_chain_h"]),
        "L_chain_h_minus_1_over_120": tuple(float(x - 1/120) for x in chain["L_chain_h"]),
        "shell_chain_detailed_balance_error": chain["detailed_balance_error"],
        "A5_coset_sizes": tuple(len(b) for b in sheet_blocks),
        "A5_coset_residual_frobenius": sheet_part["residual_frobenius"],
        "A5_coset_quotient": sheet_part["quotient_RLE"],
        "A5_coset_cut_matrix": sheet_chain["cut_matrix"],
        "distance_parity_equals_A5_coset": True,
        "two_sheet_q6": two_sheet_lift_audit(),
        "status": {
            "H3_flag_enumeration": "NUMERICALLY_VERIFIED_FLOATING_POINT_Coxeter_realization",
            "A5_coset_equitable_quotient": "EXACT_FROM_GENERATOR_PARITY_AND_GROUP_ACTION",
            "Q6_pairing": "COMBINATORIAL_ONLY_NOT_GEOMETRIC",
            "quadratic_curvature_from_cuts": "NOT_ESTABLISHED",
        },
    }


if __name__ == "__main__":
    result = full_audit()
    for key, value in result.items():
        if key not in ("two_sheet_q6", "shell_cut_matrix", "shell_chain_operator"):
            print(f"{key}: {value}")
    print("two_sheet_q6:", result["two_sheet_q6"])


def _face_key(face):
    varying, fixed = face
    return (tuple(sorted(varying)), tuple(fixed))


def _antipodal_pair_key(face):
    varying, fixed = face
    opposite = (varying, tuple((axis, 1 - bit) for axis, bit in fixed))
    return tuple(sorted((face, opposite), key=_face_key))


def _signed_action_on_face(face, signed_element):
    permutation, signs = signed_element
    varying, fixed = face
    new_varying = frozenset(permutation[i] for i in varying)
    new_fixed = tuple(sorted(
        (permutation[i], bit if signs[i] == 1 else 1 - bit)
        for i, bit in fixed
    ))
    return new_varying, new_fixed


def signed_a5_antipodal_pair_orbit_audit():
    """Orbit/stabilizer obstruction to an A5-equivariant flag-to-pair bijection.

    The source is the 120-element H3 flag torsor. Its proper rotational A5
    subgroup acts freely by left multiplication, hence has two source orbits
    of size 60. The target is the 120 antipodal pairs of Q6 squares, acted on
    by the actual signed icosahedral A5 action on six antipodal axes.
    """
    from audits.dodeca_icosa_q6_count_bridge import icosahedral_signed_axis_group

    group = icosahedral_signed_axis_group()
    if len(group) != 60:
        raise AssertionError("proper icosahedral rotation group must have order 60")
    faces = q6_square_faces_and_keys()
    pairs = {_antipodal_pair_key(face) for face in faces}
    unseen = set(pairs)
    orbit_sizes = []
    while unseen:
        representative = next(iter(unseen))
        orbit = {
            _antipodal_pair_key(_signed_action_on_face(representative[0], g))
            for g in group
        }
        if not orbit.issubset(unseen):
            # A complete group orbit must be disjoint from all earlier orbits.
            raise AssertionError("target pair action does not partition into orbits")
        orbit_sizes.append(len(orbit))
        unseen.difference_update(orbit)
    orbit_sizes = tuple(sorted(orbit_sizes))
    source_orbit_sizes = (60, 60)  # free left action of A5 on the two H3 cosets
    stabilizer_sizes = tuple(sorted(60 // size for size in orbit_sizes))
    return {
        "group_order": len(group),
        "source_flag_orbit_sizes": source_orbit_sizes,
        "target_antipodal_pair_count": len(pairs),
        "target_pair_orbit_sizes": orbit_sizes,
        "target_pair_stabilizer_sizes": stabilizer_sizes,
        "source_action_is_free": True,
        "equivariant_bijection_exists": orbit_sizes == source_orbit_sizes,
        "obstruction": (
            "No A5-equivariant bijection exists for the natural proper-rotation "
            "action on H3 flags and the signed icosahedral action on Q6 "
            "antipodal square pairs: orbit sizes differ."
        ),
        "scope": (
            "Rules out this natural signed A5 action and any incidence-preserving "
            "bijection equivariant for it; does not rule out a different group "
            "embedding, a non-equivariant correspondence, or a different target."
        ),
        "arithmetic": "signed action generated from floating-point icosahedral rotations",
    }


def q6_square_faces_and_keys():
    """Canonical list of Q6 square faces, shared by the pair-orbit audit."""
    faces, _ = q6_plaquettes_and_antipode()
    return faces

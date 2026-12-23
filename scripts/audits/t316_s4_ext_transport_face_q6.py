#!/usr/bin/env python3
"""Compare the T/T extension classes transported by the T316 cross-Hom bridge.

The cube-face module and the distinguished Q6 pair subquotient each fit
0 -> T -> M -> T -> 0, T = 1 direct-sum S. The rank-three cross-Hom maps
identify the quotient of either module with the distinguished submodule of
the other. This script uses precisely those maps to transport the end
identifications, extracts both extension cocycles in one common T basis,
and compares their four H^1 coefficient components over GF(2).
"""
from itertools import combinations, permutations

import t316_s4_sixdimensional_subquotients as audit
import t316_s4_face_extension_class as face_ext


def mat_mul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(len(b))) % 2
                       for j in range(len(b[0]))) for i in range(len(a)))


def mat_add(a, b):
    return tuple(tuple(x ^ y for x, y in zip(ra, rb)) for ra, rb in zip(a, b))


def block_diag(a, b):
    n, m = len(a), len(b)
    return tuple(tuple(
        a[i][j] if i < n and j < n else
        b[i - n][j - n] if i >= n and j >= n else 0
        for j in range(n + m)) for i in range(n + m))


def matrix_from_columns(columns):
    return tuple(tuple(columns[j][i] for j in range(len(columns)))
                 for i in range(len(columns[0])))


def basis_vector_mask(basis, coords):
    out = 0
    for bit, vector in zip(coords, basis):
        if bit:
            out ^= vector
    return out


def map_mask(matrix, mask):
    return audit.apply_mask(mask, matrix, 6)


def coords_in_subspace(mask, basis):
    return audit.coordinates(mask, basis)


def unique_rank_three_map(source, target):
    basis = audit.hom_basis(source, target)
    assert len(basis) == 2
    candidates = []
    for mask in range(1, 1 << len(basis)):
        candidate = tuple(tuple(
            sum(basis[k][i][j] for k in range(len(basis)) if (mask >> k) & 1) % 2
            for j in range(6)) for i in range(6))
        if audit.matrix_rank(candidate) == 3:
            candidates.append(candidate)
    assert len(candidates) == 1
    return candidates[0]


def construct_actions(perms):
    rotations = audit.rotations()
    diagonals = ((1, 1, 1), (1, 1, -1), (1, -1, 1), (1, -1, -1))
    by_s4 = {
        audit.induced_permutation(
            diagonals,
            lambda v, a=a: audit.canonical_line(audit.act3(a, v))
        ): a for a in rotations
    }
    assert len(by_s4) == 24
    faces = tuple(
        tuple(sign if i == axis else 0 for i in range(3))
        for axis in range(3) for sign in (-1, 1)
    )
    pairs = tuple(combinations(range(4), 2))
    face_actions, pair_actions = [], []
    for p in perms:
        rotation = by_s4[p]
        face_perm = audit.induced_permutation(
            faces, lambda f, a=rotation: audit.act3(a, f))
        pair_perm = audit.induced_permutation(
            pairs, lambda x, p=p: tuple(sorted(p[i] for i in x)))
        face_actions.append(audit.permutation_matrix(face_perm))
        pair_actions.append(audit.permutation_matrix(pair_perm))
    return face_actions, pair_actions


def extension_cocycle(module, subspace, t_module, sub_identification,
                      quotient_identification):
    """Return canonical 3x3 block cocycle; maps T->sub and quotient->T."""
    sub_basis, sub_rep = audit.restrict_to_subspace(module, subspace, 6)
    full_basis, quotient_rep = audit.quotient_by_subspace(module, subspace, 6)
    assert len(sub_basis) == 3 and len(full_basis) == 6
    assert len(sub_identification) == len(quotient_identification) == 3

    f = matrix_from_columns(tuple(audit.decode(v, 6) for v in full_basis))
    f_inv = audit.inverse_gf2(f)
    p = block_diag(sub_identification, audit.inverse_gf2(quotient_identification))
    p_inv = audit.inverse_gf2(p)
    cocycles = []
    canonical = []
    for t, r in zip(t_module, module):
        adapted = mat_mul(mat_mul(f_inv, r), f)
        rho = mat_mul(mat_mul(p_inv, adapted), p)
        assert tuple(tuple(rho[i][j] for j in range(3)) for i in range(3)) == t
        assert tuple(tuple(rho[i + 3][j + 3] for j in range(3)) for i in range(3)) == t
        assert all(rho[i + 3][j] == 0 for i in range(3) for j in range(3))
        c = tuple(tuple(rho[i][j + 3] for j in range(3)) for i in range(3))
        canonical.append(rho)
        cocycles.append(mat_mul(c, audit.inverse_gf2(t)))
    return cocycles, sub_basis, full_basis, sub_rep, quotient_rep


def main():
    perms = tuple(permutations(range(4)))
    t_module = face_ext.make_t_module(perms)
    face_actions, pair_actions = construct_actions(perms)

    face_lattice = audit.invariant_subspaces(face_actions, 6)
    pair_lattice = audit.invariant_subspaces(pair_actions, 6)
    face_subs = [u for u in face_lattice if len(u) == 8]
    pair_subs = [u for u in pair_lattice if len(u) == 8]
    assert len(face_subs) == 1 and len(pair_subs) == 3
    u_face = face_subs[0]

    # The distinguished Q6 3D submodule has T restriction and T quotient.
    t_pair_candidates = []
    for u in pair_subs:
        _, sr = audit.restrict_to_subspace(pair_actions, u, 6)
        _, qr = audit.quotient_by_subspace(pair_actions, u, 6)
        if (audit.module_dimensions(sr, 3) == [0, 1, 2, 3]
                and audit.module_dimensions(qr, 3) == [0, 1, 2, 3]):
            t_pair_candidates.append(u)
    assert len(t_pair_candidates) == 1
    u_pair = t_pair_candidates[0]

    # Face extension identifications, in the same convention as its Ext audit.
    face_sub_basis, face_sub_rep = audit.restrict_to_subspace(face_actions, u_face, 6)
    face_full_basis, face_quotient_rep = audit.quotient_by_subspace(face_actions, u_face, 6)
    a_face = audit.find_isomorphism(t_module, face_sub_rep)  # T -> U_face
    b_face = audit.find_isomorphism(face_quotient_rep, t_module)  # M_F/U -> T
    assert a_face is not None and b_face is not None

    # Unique rank-three maps implementing the reciprocal bridge.
    f_to_q = unique_rank_three_map(face_actions, pair_actions)
    q_to_f = unique_rank_three_map(pair_actions, face_actions)

    # Q6 submodule identification T -> U_pair is induced by
    # T --b_face^-1--> M_face/U_face --f_to_q--> U_pair.
    b_face_inv = audit.inverse_gf2(b_face)
    pair_sub_basis, pair_sub_rep = audit.restrict_to_subspace(pair_actions, u_pair, 6)
    pair_full_basis, pair_quotient_rep = audit.quotient_by_subspace(pair_actions, u_pair, 6)
    a_pair_columns = []
    for j in range(3):
        e = tuple(int(i == j) for i in range(3))
        quotient_coords = audit.mat_vec(b_face_inv, e)
        face_lift = basis_vector_mask(face_full_basis[3:], quotient_coords)
        pair_image = map_mask(f_to_q, face_lift)
        a_pair_columns.append(coords_in_subspace(pair_image, pair_sub_basis))
    a_pair = matrix_from_columns(a_pair_columns)

    # Q6 quotient identification M_Q/U_pair -> T is induced by
    # M_Q/U_pair --q_to_f--> U_face --a_face^-1--> T.
    a_face_inv = audit.inverse_gf2(a_face)
    b_pair_columns = []
    for j in range(3):
        e = tuple(int(i == j) for i in range(3))
        pair_lift = basis_vector_mask(pair_full_basis[3:], e)
        face_image = map_mask(q_to_f, pair_lift)
        face_coords = coords_in_subspace(face_image, face_sub_basis)
        b_pair_columns.append(audit.mat_vec(a_face_inv, face_coords))
    b_pair = matrix_from_columns(b_pair_columns)

    assert audit.matrix_rank(a_pair) == audit.matrix_rank(b_pair) == 3

    face_cocycle, *_ = extension_cocycle(
        face_actions, u_face, t_module, a_face, b_face)
    pair_cocycle, *_ = extension_cocycle(
        pair_actions, u_pair, t_module, a_pair, b_pair)

    # Both cocycles satisfy the full identity for all 576 ordered pairs.
    pindex = {p: i for i, p in enumerate(perms)}
    for cocycle in (face_cocycle, pair_cocycle):
        for g in perms:
            tg = t_module[pindex[g]]
            tg_inv = audit.inverse_gf2(tg)
            for h in perms:
                gh = tuple(g[h[i]] for i in range(4))
                rhs = mat_add(cocycle[pindex[g]], mat_mul(
                    mat_mul(tg, cocycle[pindex[h]]), tg_inv))
                assert cocycle[pindex[gh]] == rhs

    difference = [mat_add(x, y) for x, y in zip(face_cocycle, pair_cocycle)]
    blocks = {
        "Hom(1,1)": ("11", (1, 1)),
        "Hom(S,1)": ("S1", (1, 2)),
        "Hom(1,S)": ("1S", (2, 1)),
        "End(S)": ("SS", (2, 2)),
    }
    results = {}
    for label, (kind, shape) in blocks.items():
        face_result = face_ext.cohomology_component(
            perms, t_module, face_cocycle, kind, shape)
        pair_result = face_ext.cohomology_component(
            perms, t_module, pair_cocycle, kind, shape)
        diff_result = face_ext.cohomology_component(
            perms, t_module, difference, kind, shape)
        results[label] = (face_result, pair_result, diff_result)
        assert face_result[2] == pair_result[2] == diff_result[2] == 1

    # With bridge-induced identifications, the extension classes agree iff
    # the difference cocycle is a coboundary in every coefficient block.
    assert all(result[0][2] == result[1][2] == result[2][2] == 1
               for result in results.values())

    print("T316 face/Q6 transported Ext-class comparison: PASS")
    print("S4 order:", len(perms))
    print("both filtrations: 0 -> T -> M -> T -> 0, T = 1 direct-sum S")
    print("Q6 end identifications are induced by the two rank-three cross-Hom maps")
    print("component                         face nonzero  Q6 nonzero  difference coboundary")
    for label, (fr, qr, dr) in results.items():
        print(f"{label:32s} {not fr[3]!s:12s} {not qr[3]!s:11s} {dr[3]}")
    equal = all(result[2][3] for result in results.values())
    print("transported extension classes equal:", equal)
    print("The bridge-induced comparison is componentwise exact; a False") 
    print("difference-coboundary entry certifies distinct Ext classes in that block.")
    print("This does not identify the original E*/E extension with the T/T filtration.")


if __name__ == "__main__":
    main()

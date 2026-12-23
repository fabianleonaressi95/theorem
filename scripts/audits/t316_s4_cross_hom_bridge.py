#!/usr/bin/env python3
"""Exact cross-Hom audit between the cube-face and Q6 pair S4 modules.

All linear algebra is over GF(2). The shared T316 helper constructs both
actions using one common ordering of S4. The audit computes both complete
Hom spaces, every nonzero intertwiner rank, and kernels/images relative to
the distinguished three-dimensional T=1+S submodules.

It proves reciprocal quotient-to-submodule isomorphisms:
  M_face / U_face ~= U_pair,T
  M_pair / U_pair,T ~= U_face
The rank-three maps compose to zero on the six-dimensional modules. There
is no six-dimensional isomorphism: every nonzero intertwiner has rank 1, 2,
or 3. This is a finite S4-module result, not a Q6 graph identification.
"""
from itertools import combinations, permutations

import t316_s4_sixdimensional_subquotients as audit


def apply_map(matrix, vector, n=6):
    bits = audit.decode(vector, n)
    return audit.encode(tuple(
        sum(matrix[i][j] * bits[j] for j in range(n)) % 2
        for i in range(len(matrix))
    ))


def image(matrix, subspace):
    return frozenset(apply_map(matrix, v) for v in subspace)


def kernel(matrix, n=6):
    return frozenset(v for v in range(1 << n) if apply_map(matrix, v, n) == 0)


def matrix_product(a, b):
    return tuple(tuple(
        sum(a[i][k] * b[k][j] for k in range(len(b))) % 2
        for j in range(len(b[0]))
    ) for i in range(len(a)))


def nonzero_combinations(basis):
    for mask in range(1, 1 << len(basis)):
        yield mask, tuple(tuple(
            sum(basis[k][i][j] for k in range(len(basis)) if (mask >> k) & 1) % 2
            for j in range(len(basis[0][0]))
        ) for i in range(len(basis[0])))


def main():
    rotations = audit.rotations()
    diagonals = ((1, 1, 1), (1, 1, -1), (1, -1, 1), (1, -1, -1))
    by_s4 = {
        audit.induced_permutation(
            diagonals,
            lambda v, a=a: audit.canonical_line(audit.act3(a, v))
        ): a for a in rotations
    }
    s4 = tuple(permutations(range(4)))
    assert len(by_s4) == len(s4) == 24

    faces = tuple(
        tuple(sign if i == axis else 0 for i in range(3))
        for axis in range(3) for sign in (-1, 1)
    )
    pairs = tuple(combinations(range(4), 2))
    face_actions, pair_actions = [], []
    for p in s4:
        rotation = by_s4[p]
        face_perm = audit.induced_permutation(
            faces, lambda f, a=rotation: audit.act3(a, f)
        )
        pair_perm = audit.induced_permutation(
            pairs, lambda x, p=p: tuple(sorted(p[i] for i in x))
        )
        face_actions.append(audit.permutation_matrix(face_perm))
        pair_actions.append(audit.permutation_matrix(pair_perm))

    face_lattice = audit.invariant_subspaces(face_actions, 6)
    pair_lattice = audit.invariant_subspaces(pair_actions, 6)
    face_3d = [u for u in face_lattice if len(u) == 8]
    pair_3d = [u for u in pair_lattice if len(u) == 8]
    assert len(face_lattice) == 7 and len(face_3d) == 1
    assert len(pair_lattice) == 9 and len(pair_3d) == 3
    u_face = face_3d[0]

    # U_pair,T is the unique pair-module 3D submodule with T quotient.
    t_pair = []
    for u in pair_3d:
        _, sub_rep = audit.restrict_to_subspace(pair_actions, u, 6)
        _, quotient_rep = audit.quotient_by_subspace(pair_actions, u, 6)
        if (audit.module_dimensions(sub_rep, 3) == [0, 1, 2, 3]
                and audit.module_dimensions(quotient_rep, 3) == [0, 1, 2, 3]):
            t_pair.append(u)
    assert len(t_pair) == 1
    u_pair = t_pair[0]

    hom_face_pair = audit.hom_basis(face_actions, pair_actions)
    hom_pair_face = audit.hom_basis(pair_actions, face_actions)
    assert len(hom_face_pair) == len(hom_pair_face) == 2

    def audit_direction(basis, domain_sub, target_sub):
        combos = list(nonzero_combinations(basis))
        ranks = [audit.matrix_rank(m) for _, m in combos]
        assert sorted(ranks) == [1, 2, 3]
        maximal_maps = [m for (_, m), r in zip(combos, ranks) if r == 3]
        assert len(maximal_maps) == 1
        maximal = maximal_maps[0]
        ker = kernel(maximal)
        im = image(maximal, frozenset(range(64)))
        assert ker == domain_sub
        assert im == target_sub
        assert all(image(m, domain_sub) == frozenset({0}) for _, m in combos)
        return maximal

    f_to_q = audit_direction(hom_face_pair, u_face, u_pair)
    q_to_f = audit_direction(hom_pair_face, u_pair, u_face)

    zero = tuple(tuple(0 for _ in range(6)) for _ in range(6))
    assert matrix_product(q_to_f, f_to_q) == zero
    assert matrix_product(f_to_q, q_to_f) == zero

    print("T316 cross-Hom bridge audit: PASS")
    print("S4 order:", len(s4))
    print("dim Hom(M_face, M_pair):", len(hom_face_pair))
    print("dim Hom(M_pair, M_face):", len(hom_pair_face))
    print("ranks of the three nonzero maps in each direction:", [1, 2, 3])
    print("U_face and U_pair,T are both T = 1 direct-sum S")
    print("M_face -> M_pair: kernel U_face, image U_pair,T")
    print("M_pair -> M_face: kernel U_pair,T, image U_face")
    print("M_face/U_face is isomorphic to U_pair,T")
    print("M_pair/U_pair,T is isomorphic to U_face")
    print("both compositions of the maximal maps are zero")
    print("No isomorphism M_face ~= M_pair: all nonzero maps have rank <= 3")


if __name__ == "__main__":
    main()

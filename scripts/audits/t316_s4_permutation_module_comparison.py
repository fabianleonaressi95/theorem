#!/usr/bin/env python3
"""Exact comparison of the S4 actions in T316 and the Q6 octahedral bridge.

Standard library only.  The 24 proper cube rotations are represented by signed
permutation matrices in SO(3,Z).  They induce:
  * the 6 directed face-normal action (stabilizer C4);
  * the 8 cube-vertex action (stabilizer C3);
  * the 24 face-vertex incidence action (regular);
  * the 6 two-subset action used by the Q6/GL(3,2) bridge (stabilizer V4).

The two six-point permutation modules are not isomorphic over GF(2): for a
specific 4-cycle in S4 their fixed-space dimensions are 3 and 2.
"""
from itertools import combinations, permutations, product


def det3(a):
    return (
        a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1])
        - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0])
        + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0])
    )


def signed_cube_rotations():
    out = []
    for p in permutations(range(3)):
        for signs in product((-1, 1), repeat=3):
            a = [[0] * 3 for _ in range(3)]
            for i, j in enumerate(p):
                a[i][j] = signs[i]
            a = tuple(tuple(row) for row in a)
            if det3(a) == 1:
                out.append(a)
    assert len(out) == 24 and len(set(out)) == 24
    return tuple(out)


def act(a, v):
    return tuple(sum(a[i][j] * v[j] for j in range(3)) for i in range(3))


def canonical_line(v):
    for x in v:
        if x:
            return v if x > 0 else tuple(-y for y in v)
    raise AssertionError("zero vector is not a body diagonal")


def permutation(points, action):
    index = {x: i for i, x in enumerate(points)}
    result = tuple(index[action(x)] for x in points)
    assert sorted(result) == list(range(len(points)))
    return result


def cycle_type(p):
    seen = set()
    lengths = []
    for i in range(len(p)):
        if i not in seen:
            j, length = i, 0
            while j not in seen:
                seen.add(j)
                length += 1
                j = p[j]
            lengths.append(length)
    return tuple(sorted(lengths, reverse=True))


def order_of_permutation(p):
    order = 1
    for length in cycle_type(p):
        a, b = order, length
        while b:
            a, b = b, a % b
        order = order * length // a
    return order


def permutation_matrix(p):
    """Rows are source basis vectors; one 1 in column p[i] in row i."""
    n = len(p)
    return tuple(tuple(int(j == p[i]) for j in range(n)) for i in range(n))


def fixed_space_dimension(p):
    """For a permutation matrix over GF(2), fixed vectors are cycle-constant."""
    return len(cycle_type(p))



def permute_mask(mask, p):
    out = 0
    for source, target in enumerate(p):
        if (mask >> source) & 1:
            out |= 1 << target
    return out


def span_gf2(vectors):
    sub = {0}
    for v in vectors:
        sub |= {x ^ v for x in tuple(sub)}
    return frozenset(sub)


def invariant_closure(seed, perms):
    sub = set(span_gf2(seed))
    changed = True
    while changed:
        changed = False
        for vector in tuple(sub):
            for p in perms:
                image = permute_mask(vector, p)
                if image not in sub:
                    sub = set(span_gf2(tuple(sub) + (image,)))
                    changed = True
    return frozenset(sub)


def all_invariant_subspaces(perms, dimension):
    zero = frozenset({0})
    seen = {zero}
    queue = [zero]
    while queue:
        sub = queue.pop()
        for vector in range(1 << dimension):
            if vector not in sub:
                larger = invariant_closure(tuple(sub) + (vector,), perms)
                if larger not in seen:
                    seen.add(larger)
                    queue.append(larger)
    return seen


def subspace_dimension(sub):
    size = len(sub)
    assert size and size & (size - 1) == 0
    return size.bit_length() - 1


def composition_factor_profiles(subspaces):
    ordered = tuple(subspaces)
    bottom = min(ordered, key=len)
    top = max(ordered, key=len)
    dimensions = {sub: subspace_dimension(sub) for sub in ordered}

    def covers(sub):
        for larger in ordered:
            if len(larger) <= len(sub) or not sub.issubset(larger):
                continue
            if not any(
                sub.issubset(middle) and middle.issubset(larger)
                and middle not in (sub, larger)
                for middle in ordered
            ):
                yield larger

    memo = {}

    def paths(sub):
        if sub == top:
            return [()]
        if sub in memo:
            return memo[sub]
        out = []
        for larger in covers(sub):
            increment = dimensions[larger] - dimensions[sub]
            out.extend((increment,) + tail for tail in paths(larger))
        memo[sub] = out
        return out

    return paths(bottom)


def main():
    rotations = signed_cube_rotations()
    diagonals = ((1, 1, 1), (1, 1, -1), (1, -1, 1), (1, -1, -1))
    def diagonal_action(a, v):
        return canonical_line(act(a, v))

    s4_elements = {
        permutation(diagonals, lambda v, a=a: diagonal_action(a, v)): a
        for a in rotations
    }
    assert len(s4_elements) == 24

    vertices = tuple(product((-1, 1), repeat=3))
    faces = tuple(
        tuple(sign if i == axis else 0 for i in range(3))
        for axis in range(3) for sign in (-1, 1)
    )
    pairs = tuple(combinations(range(4), 2))
    flags = tuple(
        (f, v) for f in faces for v in vertices
        if sum(x * y for x, y in zip(f, v)) == 1
    )
    assert (len(vertices), len(faces), len(pairs), len(flags)) == (8, 6, 6, 24)

    def face_action(a, f):
        return act(a, f)

    def vertex_action(a, v):
        return act(a, v)

    def pair_action(a, pair):
        p = permutation(diagonals, lambda v: diagonal_action(a, v))
        return tuple(sorted(p[i] for i in pair))

    def flag_action(a, flag):
        f, v = flag
        return (face_action(a, f), vertex_action(a, v))

    face_perms, vertex_perms, pair_perms, flag_perms = [], [], [], []
    for a in rotations:
        face_perms.append(permutation(faces, lambda f, a=a: face_action(a, f)))
        vertex_perms.append(permutation(vertices, lambda v, a=a: vertex_action(a, v)))
        pair_perms.append(permutation(pairs, lambda x, a=a: pair_action(a, x)))
        flag_perms.append(permutation(flags, lambda x, a=a: flag_action(a, x)))

    # Find the chosen 4-cycle in the four body-diagonal labels.
    four_cycle = (1, 2, 3, 0)
    a4 = s4_elements[four_cycle]
    f4 = permutation(faces, lambda f: face_action(a4, f))
    p4 = permutation(pairs, lambda x: pair_action(a4, x))
    assert cycle_type(f4) == (4, 1, 1)
    assert cycle_type(p4) == (4, 2)
    assert fixed_space_dimension(f4) == 3
    assert fixed_space_dimension(p4) == 2

    # These are explicit 6x6 permutation matrices over GF(2).
    face_matrix_4 = permutation_matrix(f4)
    pair_matrix_4 = permutation_matrix(p4)
    assert len(face_matrix_4) == len(pair_matrix_4) == 6
    assert all(sum(row) == 1 for row in face_matrix_4 + pair_matrix_4)


    # Enumerate every invariant GF(2)-subspace of both 6D permutation modules.
    # This gives their composition-factor dimensions independently of GAP.
    face_subspaces = all_invariant_subspaces(face_perms, 6)
    pair_subspaces = all_invariant_subspaces(pair_perms, 6)
    assert len(face_subspaces) == 7
    assert len(pair_subspaces) == 9
    face_profiles = composition_factor_profiles(face_subspaces)
    pair_profiles = composition_factor_profiles(pair_subspaces)
    assert face_profiles and pair_profiles
    assert all(tuple(sorted(profile)) == (1, 1, 2, 2)
               for profile in face_profiles)
    assert all(tuple(sorted(profile)) == (1, 1, 2, 2)
               for profile in pair_profiles)

    # Orbit/stabilizer checks for the four S4-sets.
    def stabilizer(predicate):
        return [a for a in rotations if predicate(a)]

    face_stab = stabilizer(lambda a: face_action(a, faces[0]) == faces[0])
    pair_stab = stabilizer(lambda a: pair_action(a, pairs[0]) == pairs[0])
    vertex_stab = stabilizer(lambda a: vertex_action(a, vertices[0]) == vertices[0])
    flag_stab = stabilizer(lambda a: flag_action(a, flags[0]) == flags[0])
    assert (len(face_stab), len(pair_stab), len(vertex_stab), len(flag_stab)) == (4, 4, 3, 1)
    assert sorted(order_of_permutation(
        permutation(diagonals, lambda v, a=a: diagonal_action(a, v))
    ) for a in face_stab) == [1, 2, 4, 4]
    assert sorted(order_of_permutation(
        permutation(diagonals, lambda v, a=a: diagonal_action(a, v))
    ) for a in pair_stab) == [1, 2, 2, 2]
    assert sorted(order_of_permutation(
        permutation(diagonals, lambda v, a=a: diagonal_action(a, v))
    ) for a in vertex_stab) == [1, 3, 3]

    # All four actions are transitive; the 24 flags are regular.
    assert len({face_action(a, faces[0]) for a in rotations}) == 6
    assert len({pair_action(a, pairs[0]) for a in rotations}) == 6
    assert len({vertex_action(a, vertices[0]) for a in rotations}) == 8
    assert len({flag_action(a, flags[0]) for a in rotations}) == 24

    # Incidence is equivariant under the same rotations.
    incidence = {(f, v) for f, v in flags}
    for a in rotations:
        for f, v in incidence:
            assert (face_action(a, f), vertex_action(a, v)) in incidence

    # The Q6 bridge identifies its 6D augmentation restriction with the
    # two-subset action, not with the directed-face-normal action.
    print("T316 S4 permutation-module comparison: PASS")
    print("proper cube rotations / S4 elements:", len(rotations))
    print("directed face normals: 6 points; stabilizer C4; fixed dimension for 4-cycle = 3")
    print("Q6 two-subsets: 6 points; stabilizer V4; fixed dimension for 4-cycle = 2")
    print("both 6D modules have GF(2) composition-factor dimensions 1,1,2,2")
    print("invariant subspaces: face module 7; Q6 two-subset module 9")
    print("8 cube vertices: transitive orbit; stabilizer C3 (not S3)")
    print("24 face-vertex incidences: regular S4-set")
    print("4-cycle face permutation:", f4)
    print("4-cycle two-subset permutation:", p4)
    print("4-cycle face matrix over GF(2):", face_matrix_4)
    print("4-cycle two-subset matrix over GF(2):", pair_matrix_4)
    print("Conclusion: the two six-dimensional permutation modules are not isomorphic.")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact 6D S4 module filtrations for cube faces and Q6 two-subsets.

All computations are over GF(2), using only the Python standard library.
The 24 proper cube rotations are keyed by their induced permutation on the
four unoriented body diagonals, giving one common S4 element ordering for:
  * six directed cube-face normals;
  * six Q6 two-subsets;
  * the faithful 3D natural and contragredient modules of a point stabilizer
    S4 < GL(3,2).

The audit finds:
  FACE: 0 -> T -> M_face -> T -> 0, with T = 1 direct-sum S2.
        The 3D submodule and quotient are split, but the 6D sequence is
        nonsplit (there is no invariant 3D complement).
  PAIR: 0 -> E* -> M_pair -> E -> 0, with both 3D ends nonsplit.
        There are exactly two E* submodules with E quotient, plus one
        split 3D submodule with split quotient.  No invariant 3D complement
        exists, so the 6D sequence is nonsplit.

This is an exact finite-module computation, not a claim about Q6 adjacency.
"""
from itertools import combinations, permutations, product


def det3(a):
    return (a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1])
            - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0])
            + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0]))


def rotations():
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
    return out


def act3(a, v):
    return tuple(sum(a[i][j] * v[j] for j in range(3)) for i in range(3))


def canonical_line(v):
    first = next(x for x in v if x)
    return v if first > 0 else tuple(-x for x in v)


def induced_permutation(points, action):
    index = {x: i for i, x in enumerate(points)}
    p = tuple(index[action(x)] for x in points)
    assert sorted(p) == list(range(len(points)))
    return p


def permutation_matrix(p):
    """Column convention: basis vector e_j is sent to e_{p[j]}."""
    n = len(p)
    return tuple(tuple(int(i == p[j]) for j in range(n)) for i in range(n))


def even_weight_matrix(p):
    """Faithful 3D S4 action on E={(x1,...,x4): sum xi=0}."""
    basis = ((1, 0, 0, 1), (0, 1, 0, 1), (0, 0, 1, 1))
    columns = []
    for vector in basis:
        image = [0] * 4
        for i, bit in enumerate(vector):
            image[p[i]] = bit
        columns.append(tuple(image[:3]))
    return tuple(tuple(columns[j][i] for j in range(3)) for i in range(3))


def transpose(a):
    return tuple(tuple(a[j][i] for j in range(len(a))) for i in range(len(a[0])))


def inverse_gf2(a):
    n = len(a)
    rows = [list(a[i]) + [int(i == j) for j in range(n)] for i in range(n)]
    for col in range(n):
        pivot = next(i for i in range(col, n) if rows[i][col])
        rows[col], rows[pivot] = rows[pivot], rows[col]
        for i in range(n):
            if i != col and rows[i][col]:
                rows[i] = [x ^ y for x, y in zip(rows[i], rows[col])]
    return tuple(tuple(row[n:]) for row in rows)


def mat_vec(a, v):
    return tuple(sum(a[i][j] * v[j] for j in range(len(v))) % 2
                 for i in range(len(a)))


def encode(v):
    return sum(bit << i for i, bit in enumerate(v))


def decode(mask, n):
    return tuple((mask >> i) & 1 for i in range(n))


def span(vectors):
    result = {0}
    for vector in vectors:
        result |= {x ^ vector for x in tuple(result)}
    return frozenset(result)


def apply_mask(mask, matrix, n):
    return encode(mat_vec(matrix, decode(mask, n)))


def invariant_subspaces(matrices, n):
    def closure(seed):
        sub = set(span(seed))
        changed = True
        while changed:
            changed = False
            for vector in tuple(sub):
                for matrix in matrices:
                    image = apply_mask(vector, matrix, n)
                    if image not in sub:
                        sub = set(span(tuple(sub) + (image,)))
                        changed = True
        return frozenset(sub)

    zero = frozenset({0})
    seen, queue = {zero}, [zero]
    while queue:
        sub = queue.pop()
        for vector in range(1 << n):
            if vector not in sub:
                larger = closure(tuple(sub) + (vector,))
                if larger not in seen:
                    seen.add(larger)
                    queue.append(larger)
    return sorted(seen, key=lambda s: (len(s), sorted(s)))


def dimension(subspace):
    size = len(subspace)
    assert size and size & (size - 1) == 0
    return size.bit_length() - 1


def basis_of(subspace, n):
    basis = []
    for vector in sorted(subspace, reverse=True):
        if vector and vector not in span(basis):
            basis.append(vector)
    assert len(span(basis)) == len(subspace)
    return basis


def coordinates(vector, basis):
    for code in range(1 << len(basis)):
        candidate = 0
        for i, base_vector in enumerate(basis):
            if (code >> i) & 1:
                candidate ^= base_vector
        if candidate == vector:
            return decode(code, len(basis))
    raise AssertionError("vector is not in the supplied basis span")


def restrict_to_subspace(matrices, subspace, n):
    basis = basis_of(subspace, n)
    restricted = []
    for matrix in matrices:
        columns = [coordinates(apply_mask(v, matrix, n), basis)
                   for v in basis]
        restricted.append(tuple(tuple(columns[j][i] for j in range(len(basis)))
                                for i in range(len(basis))))
    return basis, restricted


def quotient_by_subspace(matrices, subspace, n):
    basis = basis_of(subspace, n)
    full_basis = list(basis)
    for i in range(n):
        candidate = 1 << i
        if len(span(full_basis + [candidate])) > len(span(full_basis)):
            full_basis.append(candidate)
        if len(full_basis) == n:
            break
    assert len(full_basis) == n
    k = len(basis)
    quotient = []
    for matrix in matrices:
        columns = []
        for vector in full_basis[k:]:
            coords = coordinates(apply_mask(vector, matrix, n), full_basis)
            columns.append(coords[k:])
        quotient.append(tuple(tuple(columns[j][i] for j in range(n - k))
                              for i in range(n - k)))
    return full_basis, quotient


def rank_gf2(rows, n):
    rows = [row for row in rows if row]
    pivot_row = 0
    for col in range(n):
        pivot = next((i for i in range(pivot_row, len(rows))
                      if (rows[i] >> col) & 1), None)
        if pivot is None:
            continue
        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        for i in range(len(rows)):
            if i != pivot_row and ((rows[i] >> col) & 1):
                rows[i] ^= rows[pivot_row]
        pivot_row += 1
    return pivot_row


def hom_equations(source, target):
    n, m = len(source[0]), len(target[0])
    equations = []
    for a, b in zip(source, target):
        for i in range(m):
            for j in range(n):
                row = 0
                # X A = B X, with X an m-by-n matrix.
                for k in range(n):
                    if a[k][j]:
                        row ^= 1 << (i * n + k)
                for k in range(m):
                    if b[i][k]:
                        row ^= 1 << (k * n + j)
                equations.append(row)
    return equations, m * n


def nullspace_basis(equations, n):
    rows = [row for row in equations if row]
    pivots, pivot_row = [], 0
    for col in range(n):
        pivot = next((i for i in range(pivot_row, len(rows))
                      if (rows[i] >> col) & 1), None)
        if pivot is None:
            continue
        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        for i in range(len(rows)):
            if i != pivot_row and ((rows[i] >> col) & 1):
                rows[i] ^= rows[pivot_row]
        pivots.append(col)
        pivot_row += 1
    free = [col for col in range(n) if col not in pivots]
    basis = []
    for free_col in free:
        vector = 1 << free_col
        for i, pivot_col in enumerate(pivots):
            if (rows[i] >> free_col) & 1:
                vector |= 1 << pivot_col
        basis.append(vector)
    return basis


def hom_basis(source, target):
    equations, nvars = hom_equations(source, target)
    n = len(source[0])
    m = len(target[0])
    return [
        tuple(tuple((vector >> (i * n + j)) & 1 for j in range(n))
              for i in range(m))
        for vector in nullspace_basis(equations, nvars)
    ]


def matrix_rank(matrix):
    rows = [sum(bit << j for j, bit in enumerate(row)) for row in matrix]
    return rank_gf2(rows, len(matrix[0]))


def find_isomorphism(source, target):
    """Return an invertible intertwiner from the complete Hom-space."""
    basis = hom_basis(source, target)
    if not basis:
        return None
    m, n = len(target[0]), len(source[0])
    for mask in range(1, 1 << len(basis)):
        candidate = [[0] * n for _ in range(m)]
        for k, matrix in enumerate(basis):
            if (mask >> k) & 1:
                for i in range(m):
                    for j in range(n):
                        candidate[i][j] ^= matrix[i][j]
        if matrix_rank(candidate) == n == m:
            return tuple(tuple(row) for row in candidate)
    return None


def hom_isomorphism(source, target):
    return find_isomorphism(source, target) is not None


def module_dimensions(matrices, n):
    return sorted(dimension(sub) for sub in invariant_subspaces(matrices, n))


def split_three_dimensional(matrices):
    lattice = invariant_subspaces(matrices, 3)
    lines = [sub for sub in lattice if len(sub) == 2]
    planes = [sub for sub in lattice if len(sub) == 4]
    for line in lines:
        for plane in planes:
            if len(line & plane) == 1 and len(span(tuple(line) + tuple(plane))) == 8:
                _, plane_rep = restrict_to_subspace(matrices, plane, 3)
                if module_dimensions(plane_rep, 2) == [0, 2]:
                    return True
    return False


def main():
    rotations_list = rotations()
    diagonals = ((1, 1, 1), (1, 1, -1), (1, -1, 1), (1, -1, -1))
    rotations_by_s4 = {
        induced_permutation(diagonals, lambda v, a=a: canonical_line(act3(a, v))): a
        for a in rotations_list
    }
    s4 = tuple(permutations(range(4)))
    assert len(rotations_by_s4) == len(s4) == 24

    faces = tuple(tuple(sign if i == axis else 0 for i in range(3))
                  for axis in range(3) for sign in (-1, 1))
    pairs = tuple(combinations(range(4), 2))
    face_matrices, pair_matrices = [], []
    natural, dual = [], []
    for p in s4:
        rotation = rotations_by_s4[p]
        face_perm = induced_permutation(faces, lambda f, a=rotation: act3(a, f))
        pair_perm = induced_permutation(pairs, lambda x, p=p: tuple(sorted(p[i] for i in x)))
        face_matrices.append(permutation_matrix(face_perm))
        pair_matrices.append(permutation_matrix(pair_perm))
        e = even_weight_matrix(p)
        natural.append(e)
        dual.append(transpose(inverse_gf2(e)))

    # The 3D natural and dual modules are faithful S4 representations.
    assert len(set(natural)) == len(set(dual)) == 24
    assert module_dimensions(natural, 3) == [0, 1, 3]
    assert module_dimensions(dual, 3) == [0, 2, 3]

    results = {}
    for label, module in (("face", face_matrices), ("pair", pair_matrices)):
        lattice = invariant_subspaces(module, 6)
        submodules = [sub for sub in lattice if len(sub) == 8]
        assert len(lattice) == (7 if label == "face" else 9)
        assert len(submodules) == (1 if label == "face" else 3)
        records = []
        for index, sub in enumerate(submodules):
            sub_basis, sub_rep = restrict_to_subspace(module, sub, 6)
            _, quotient_rep = quotient_by_subspace(module, sub, 6)
            sub_dims = module_dimensions(sub_rep, 3)
            quotient_dims = module_dimensions(quotient_rep, 3)
            sub_split = split_three_dimensional(sub_rep)
            quotient_split = split_three_dimensional(quotient_rep)
            sub_dual_map = find_isomorphism(dual, sub_rep)
            quotient_natural_map = find_isomorphism(quotient_rep, natural)
            sub_quotient_map = find_isomorphism(sub_rep, quotient_rep)
            sub_is_dual = sub_dual_map is not None
            quotient_is_natural = quotient_natural_map is not None
            records.append({
                "basis": sub_basis,
                "sub_dims": sub_dims,
                "quotient_dims": quotient_dims,
                "sub_split": sub_split,
                "quotient_split": quotient_split,
                "sub_is_dual": sub_is_dual,
                "quotient_is_natural": quotient_is_natural,
                "sub_isomorphic_quotient": sub_quotient_map is not None,
                "sub_dual_map": sub_dual_map,
                "quotient_natural_map": quotient_natural_map,
                "sub_quotient_map": sub_quotient_map,
            })

        # No invariant 3D submodule has an invariant 3D complement.
        complements = []
        for sub in submodules:
            for other in submodules:
                if sub != other and len(sub & other) == 1 and len(span(tuple(sub) + tuple(other))) == 64:
                    complements.append((sub, other))
        assert not complements

        if label == "face":
            assert records[0]["sub_split"] and records[0]["quotient_split"]
            assert records[0]["sub_isomorphic_quotient"]
            assert not records[0]["sub_is_dual"]
            assert not records[0]["quotient_is_natural"]
        else:
            dual_natural = [r for r in records
                            if r["sub_is_dual"] and r["quotient_is_natural"]]
            split_split = [r for r in records
                           if r["sub_split"] and r["quotient_split"]]
            assert len(dual_natural) == 2
            assert len(split_split) == 1
            assert all(not r["sub_split"] and not r["quotient_split"]
                       for r in dual_natural)
            assert all(not r["sub_isomorphic_quotient"] for r in dual_natural)
            assert split_split[0]["sub_isomorphic_quotient"]
        results[label] = records

    print("T316 explicit 6D-to-3D S4 subquotient audit: PASS")
    print("S4 elements:", len(s4))
    print("faithful natural/dual 3D restrictions: 24 distinct matrices each")
    print("FACE module: 7 invariant subspaces; exactly one 3D submodule")
    print("  exact sequence: 0 -> T -> M_face -> T -> 0")
    print("  T = 1 direct-sum S2; both 3D ends split")
    print("  no invariant 3D complement: the 6D extension is nonsplit")
    print("PAIR module: 9 invariant subspaces; exactly three 3D submodules")
    print("  two submodules are isomorphic to E*; their quotients are E")
    print("  exact sequence: 0 -> E* -> M_pair -> E -> 0 (nonsplit)")
    print("  third 3D submodule and its quotient are both 1 direct-sum S2")
    print("  no invariant 3D complement: all displayed 6D extensions are nonsplit")
    for i, record in enumerate(results["pair"]):
        print("  pair 3D submodule", i,
              "basis masks", record["basis"],
              "submodule dims", record["sub_dims"],
              "quotient dims", record["quotient_dims"],
              "E* submodule", record["sub_is_dual"],
              "E quotient", record["quotient_is_natural"])
    for i, record in enumerate(results["pair"][:2]):
        print("  explicit E* -> submodule intertwiner", i, record["sub_dual_map"])
        print("  explicit quotient -> E intertwiner", i, record["quotient_natural_map"])
    print("Conclusion: the Q6 two-subset module has a concrete E*/E filtration;")
    print("the cube-face module has split 3D ends but a different nonsplit 6D extension.")


if __name__ == "__main__":
    main()

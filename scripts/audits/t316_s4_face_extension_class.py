#!/usr/bin/env python3
"""Exact Ext^1 classification for the cube-face six-point S4 module.

The 6D permutation module on the six directed cube-face normals has a unique
3D submodule U and fits into 0 -> T -> M_face -> T -> 0, where
T = 1 direct-sum S is semisimple and S is the 2D simple S4-module.

This audit computes H^1(S4, End(T)) over GF(2), extracts the concrete
extension cocycle in an adapted basis, and resolves its four invariant
coefficient blocks:
  Hom(1,1), Hom(S,1), Hom(1,S), End(S).

Only the Python standard library is used. The shared exact S4/module helpers
are imported from t316_s4_sixdimensional_subquotients.py.
"""
from itertools import permutations

import t316_s4_sixdimensional_subquotients as audit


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


def flatten(a):
    return tuple(x for row in a for x in row)


def unflatten(v, rows, cols):
    return tuple(tuple(v[i * cols + j] for j in range(cols))
                 for i in range(rows))


def coefficient_action(t, kind, x):
    s = tuple(tuple(row[1:3]) for row in t[1:3])
    s_inv = audit.inverse_gf2(s)
    if kind == "11":
        return x
    if kind == "S1":
        return mat_mul(x, s_inv)
    if kind == "1S":
        return mat_mul(s, x)
    if kind == "SS":
        return mat_mul(mat_mul(s, x), s_inv)
    if kind == "full":
        return mat_mul(mat_mul(t, x), audit.inverse_gf2(t))
    raise AssertionError(kind)


def compose(g, h):
    return tuple(g[h[i]] for i in range(4))


def make_t_module(perms):
    """T = 1 direct-sum (E/<1111>) in an explicit 1+2 basis."""
    out = []
    for p in perms:
        e = audit.even_weight_matrix(p)
        # E has basis 1001,0101,0011; the invariant vector 1111
        # has coordinates (1,1,1). Modulo it, choose the first two
        # coordinates, reducing (a,b,c) to (a+c,b+c,0).
        s = tuple(tuple(e[i][j] ^ e[2][j] for j in range(2))
                  for i in range(2))
        out.append(((1, 0, 0),
                    (0, s[0][0], s[0][1]),
                    (0, s[1][0], s[1][1])))
    return out


def make_face_module(perms):
    rotations = audit.rotations()
    diagonals = ((1, 1, 1), (1, 1, -1), (1, -1, 1), (1, -1, -1))
    by_s4 = {
        audit.induced_permutation(
            diagonals,
            lambda v, a=a: audit.canonical_line(audit.act3(a, v)))
        : a for a in rotations
    }
    assert len(by_s4) == 24
    faces = tuple(tuple(sign if i == axis else 0 for i in range(3))
                  for axis in range(3) for sign in (-1, 1))
    matrices = []
    for p in perms:
        rotation = by_s4[p]
        face_perm = audit.induced_permutation(
            faces, lambda f, a=rotation: audit.act3(a, f))
        matrices.append(audit.permutation_matrix(face_perm))
    return matrices


def build_face_extension(perms, t_module, face_matrices):
    lattice = audit.invariant_subspaces(face_matrices, 6)
    three_d = [sub for sub in lattice if len(sub) == 8]
    assert len(lattice) == 7 and len(three_d) == 1
    sub = three_d[0]
    sub_basis, sub_rep = audit.restrict_to_subspace(face_matrices, sub, 6)
    full_basis, quotient_rep = audit.quotient_by_subspace(face_matrices, sub, 6)

    # Identify both 3D ends with the same fixed T = 1 direct-sum S.
    a = audit.find_isomorphism(t_module, sub_rep)       # T -> U
    b = audit.find_isomorphism(quotient_rep, t_module)  # M/U -> T
    assert a is not None and b is not None

    # F changes from the original six point basis to [U-basis, quotient basis].
    f = tuple(tuple((full_basis[j] >> i) & 1 for j in range(6))
              for i in range(6))
    f_inv = audit.inverse_gf2(f)
    # P identifies canonical T+T coordinates with the adapted coordinates.
    p = block_diag(a, audit.inverse_gf2(b))
    p_inv = audit.inverse_gf2(p)

    canonical = []
    cocycles = []
    for t, r in zip(t_module, face_matrices):
        adapted = mat_mul(mat_mul(f_inv, r), f)
        rho = mat_mul(mat_mul(p_inv, adapted), p)
        assert tuple(tuple(rho[i][j] for j in range(3))
                     for i in range(3)) == t
        assert tuple(tuple(rho[i + 3][j + 3] for j in range(3))
                     for i in range(3)) == t
        assert all(rho[i + 3][j] == 0 for i in range(3) for j in range(3))
        c = tuple(tuple(rho[i][j + 3] for j in range(3))
                  for i in range(3))
        canonical.append(rho)
        cocycles.append(mat_mul(c, audit.inverse_gf2(t)))
    return lattice, three_d, canonical, cocycles


def cohomology_component(perms, t_module, cocycles, kind, shape):
    rows, cols = shape
    d = rows * cols
    nvars = len(perms) * d
    pindex = {p: i for i, p in enumerate(perms)}

    # Matrix of the coefficient action on the chosen Hom-block.
    actions = {}
    for g, t in zip(perms, t_module):
        columns = []
        for k in range(d):
            unit = [0] * d
            unit[k] = 1
            x = unflatten(unit, rows, cols)
            columns.append(flatten(coefficient_action(t, kind, x)))
        actions[g] = tuple(tuple(columns[j][i] for j in range(d))
                           for i in range(d))

    # Z^1 equations: c(gh) + c(g) + g.c(h) = 0.
    equations = []
    for g in perms:
        action = actions[g]
        for h in perms:
            gh = compose(g, h)
            for a in range(d):
                row = 0
                row ^= 1 << (pindex[gh] * d + a)
                row ^= 1 << (pindex[g] * d + a)
                for b in range(d):
                    if action[a][b]:
                        row ^= 1 << (pindex[h] * d + b)
                equations.append(row)
    dim_z1 = nvars - audit.rank_gf2(equations, nvars)

    # B^1 columns are delta(X)(g) = g.X + X in characteristic two.
    coboundaries = []
    for k in range(d):
        unit = [0] * d
        unit[k] = 1
        column = 0
        for g in perms:
            action = actions[g]
            moved = tuple(sum(action[i][j] * unit[j] for j in range(d)) % 2
                          for i in range(d))
            delta = tuple(moved[i] ^ unit[i] for i in range(d))
            base = pindex[g] * d
            for i, bit in enumerate(delta):
                if bit:
                    column |= 1 << (base + i)
        coboundaries.append(column)
    rank_b1 = audit.rank_gf2(coboundaries, nvars)

    # Project the concrete 3x3 cocycle to the requested invariant block.
    class_vector = 0
    for g in perms:
        c = cocycles[pindex[g]]
        if kind == "11":
            part = ((c[0][0],),)
        elif kind == "S1":
            part = (tuple(c[0][1:3]),)
        elif kind == "1S":
            part = tuple((c[i][0],) for i in (1, 2))
        elif kind == "SS":
            part = tuple(tuple(c[i][j] for j in (1, 2))
                         for i in (1, 2))
        elif kind == "full":
            part = c
        else:
            raise AssertionError(kind)
        base = pindex[g] * d
        for i, bit in enumerate(flatten(part)):
            if bit:
                class_vector |= 1 << (base + i)

    class_is_coboundary = (
        audit.rank_gf2(coboundaries + [class_vector], nvars) == rank_b1
    )
    return dim_z1, rank_b1, dim_z1 - rank_b1, class_is_coboundary


def main():
    perms = tuple(permutations(range(4)))
    t_module = make_t_module(perms)
    face_matrices = make_face_module(perms)
    lattice, submodules, rho, cocycles = build_face_extension(
        perms, t_module, face_matrices)

    # Check the full cocycle identity for all 576 ordered pairs.
    pindex = {p: i for i, p in enumerate(perms)}
    for g in perms:
        tg = t_module[pindex[g]]
        tg_inv = audit.inverse_gf2(tg)
        for h in perms:
            gh = compose(g, h)
            lhs = cocycles[pindex[gh]]
            rhs = mat_add(
                cocycles[pindex[g]],
                mat_mul(mat_mul(tg, cocycles[pindex[h]]), tg_inv))
            assert lhs == rhs

    full = cohomology_component(
        perms, t_module, cocycles, "full", (3, 3))
    components = {
        "Hom(1,1)": cohomology_component(
            perms, t_module, cocycles, "11", (1, 1)),
        "Hom(S,1)": cohomology_component(
            perms, t_module, cocycles, "S1", (1, 2)),
        "Hom(1,S)": cohomology_component(
            perms, t_module, cocycles, "1S", (2, 1)),
        "End(S)": cohomology_component(
            perms, t_module, cocycles, "SS", (2, 2)),
    }

    assert len(lattice) == 7 and len(submodules) == 1
    assert full == (11, 7, 4, False)
    assert components["Hom(1,1)"] == (1, 0, 1, False)
    assert components["Hom(S,1)"] == (3, 2, 1, False)
    assert components["Hom(1,S)"] == (3, 2, 1, False)
    assert components["End(S)"] == (4, 3, 1, False)

    print("T316 cube-face extension-class audit: PASS")
    print("S4 order:", len(perms))
    print("face module invariant subspaces:", len(lattice))
    print("unique 3D submodule:", len(submodules) == 1)
    print("exact sequence: 0 -> T -> M_face -> T -> 0")
    print("T = 1 direct-sum S, with S the 2D simple module")
    print("dim Z1(S4, End(T)):", full[0])
    print("rank B1(S4, End(T)):", full[1])
    print("dim Ext1_S4(T,T):", full[2])
    print("face extension cocycle is a coboundary:", full[3])
    print("component calculations:")
    for name, result in components.items():
        print(" ", name, "dim Z1/rank B1/dim H1 =", result[:3],
              "; cocycle coboundary =", result[3])
    print("Conclusion: the face extension has a nonzero class in all four")
    print("direct-summand components of Ext1(T,T); it is not classified by")
    print("the one-dimensional Ext1(E,E*) found for the Q6 two-subset module.")


if __name__ == "__main__":
    main()

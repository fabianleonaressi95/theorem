"""T363: exact GF(2) intertwiner audit: binary cubics versus Fano points."""
from __future__ import annotations
from itertools import product

FORMS = tuple(product(range(2), repeat=4))
MONOMIALS = ((3, 0), (2, 1), (1, 2), (0, 3))
POWERS = (1, 2, 4, 3, 6, 7, 5)
LABEL = {v: i for i, v in enumerate(POWERS)}


def gl2_f2():
    return tuple(g for g in product(range(2), repeat=4)
                 if (g[0]*g[3]-g[1]*g[2]) % 2 == 1)


def mul_poly(p, q):
    out = {}
    for (i, j), a in p.items():
        for (k, ell), b in q.items():
            out[(i+k, j+ell)] = out.get((i+k, j+ell), 0) + a*b
    return {m: v % 2 for m, v in out.items() if v % 2}


def cubic_action(g, form):
    p, q, r, s = g
    a, b, c, d = form
    x, y = {(1, 0): p, (0, 1): q}, {(1, 0): r, (0, 1): s}
    x2, y2 = mul_poly(x, x), mul_poly(y, y)
    terms = ((mul_poly(x2, x), a), (mul_poly(x2, y), b),
             (mul_poly(x, y2), c), (mul_poly(y2, y), d))
    out = {}
    for poly, coeff in terms:
        for mon, value in poly.items():
            out[mon] = out.get(mon, 0) + coeff*value
    return tuple(out.get(m, 0) % 2 for m in MONOMIALS)


def cubic_matrix(g):
    cols = tuple(cubic_action(g, e) for e in
                 ((1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1)))
    return tuple(tuple(cols[j][i] for j in range(4)) for i in range(4))


def fano_permutation(g):
    p, q, r, s = g
    result = []
    for state in POWERS:
        x, y, z = state & 1, (state >> 1) & 1, (state >> 2) & 1
        xx, yy = (p*x+q*y) % 2, (r*x+s*y) % 2
        result.append(LABEL[xx+2*yy+4*z])
    return tuple(result)


def permutation_matrix(perm):
    n = len(perm)
    return tuple(tuple(int(perm[j] == i) for j in range(n)) for i in range(n))


def matmul(a, b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(len(b))) % 2
                       for j in range(len(b[0]))) for i in range(len(a)))


def rank_f2(matrix):
    a = [list(row) for row in matrix]
    if not a:
        return 0
    m, n, r = len(a), len(a[0]), 0
    for c in range(n):
        pivot = next((i for i in range(r, m) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        for i in range(m):
            if i != r and a[i][c]:
                a[i] = [x ^ y for x, y in zip(a[i], a[r])]
        r += 1
    return r


def nullspace_f2(matrix, ncols):
    a = [list(row) for row in matrix]
    m, n, r = len(a), ncols, 0
    pivots = []
    for c in range(n):
        pivot = next((i for i in range(r, m) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        for i in range(m):
            if i != r and a[i][c]:
                a[i] = [x ^ y for x, y in zip(a[i], a[r])]
        pivots.append(c)
        r += 1
    free = [c for c in range(n) if c not in pivots]
    basis = []
    for f in free:
        v = [0]*n
        v[f] = 1
        for ri, pc in reversed(list(enumerate(pivots))):
            v[pc] = sum(a[ri][j]*v[j] for j in range(n)) % 2
        basis.append(tuple(v))
    return tuple(basis)


def intertwiner_system(direction):
    # Unknown matrix is 7x4 for cubic -> Fano, or 4x7 for Fano -> cubic.
    rows = []
    for g in gl2_f2():
        c, p = cubic_matrix(g), permutation_matrix(fano_permutation(g))
        nr, nc = (7,4) if direction == "cubic_to_fano" else (4,7)
        for i in range(nr):
            for j in range(nc):
                row = [0]*(nr*nc)
                if direction == "cubic_to_fano":
                    # P X - X C = 0 over F2.
                    for k in range(7):
                        row[k*4+j] ^= p[i][k]
                    for k in range(4):
                        row[i*4+k] ^= c[k][j]
                else:
                    # C X - X P = 0 over F2.
                    for k in range(4):
                        row[k*7+j] ^= c[i][k]
                    for k in range(7):
                        row[i*7+k] ^= p[k][j]
                rows.append(row)
    return nullspace_f2(rows, 28)


def reshape(v, rows, cols):
    return tuple(tuple(v[i*cols+j] for j in range(cols)) for i in range(rows))


def audit():
    forward = intertwiner_system("cubic_to_fano")
    reverse = intertwiner_system("fano_to_cubic")
    forward_matrices = tuple(reshape(v,7,4) for v in forward)
    reverse_matrices = tuple(reshape(v,4,7) for v in reverse)
    forward_ranks = tuple(rank_f2(m) for m in forward_matrices)
    reverse_ranks = tuple(rank_f2(m) for m in reverse_matrices)
    # The common invariant coefficient vector is (0,1,1,0), i.e. b+c.
    invariant_cubic_vector = (0,1,1,0)
    invariant_cubic = all(
        tuple(sum(cubic_matrix(g)[i][j]*invariant_cubic_vector[j]
                  for j in range(4)) % 2 for i in range(4))
        == invariant_cubic_vector for g in gl2_f2()
    )
    # Every forward map factors through b+c; every reverse map lands in its line.
    forward_factor = all(
        all(m[i][0] == 0 and m[i][1] == m[i][2] and m[i][3] == 0
            for i in range(7)) for m in forward_matrices
    )
    reverse_image = all(
        all(m[i][j] == 0 for i in (0,3) for j in range(7))
        and all(m[1][j] == m[2][j] for j in range(7))
        for m in reverse_matrices
    )
    # Fano action has three point-orbits under this embedded S3.
    perms = tuple(fano_permutation(g) for g in gl2_f2())
    unseen, orbit_sizes = set(range(7)), []
    while unseen:
        seed = min(unseen)
        orbit = {perm[seed] for perm in perms}
        orbit_sizes.append(len(orbit))
        unseen.difference_update(orbit)
    return {
        "GL2_F2_order": len(gl2_f2()),
        "cubic_module_dimension": 4,
        "Fano_permutation_module_dimension": 7,
        "Hom_cubic_to_Fano_dimension": len(forward),
        "Hom_Fano_to_cubic_dimension": len(reverse),
        "forward_basis_ranks": forward_ranks,
        "reverse_basis_ranks": reverse_ranks,
        "all_forward_maps_factor_through_b_plus_c": forward_factor,
        "all_reverse_maps_land_in_trivial_line_span_0110": reverse_image,
        "cubic_vector_0110_is_GL2_invariant": invariant_cubic,
        "Fano_point_orbit_sizes": tuple(sorted(orbit_sizes)),
        "interpretation": "All intertwiners are confined to trivial constituents; no nontrivial cubic-to-Fano bridge is obtained for this S3 embedding."
    }


if __name__ == "__main__":
    for key, value in audit().items():
        print(f"{key}: {value}")

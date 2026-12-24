"""T362: exact finite comparison with Davenport--Heilbronn binary cubic forms.

This is a finite-characteristic representation audit, not a proof of the
Davenport--Heilbronn asymptotic theorem.  It records the Sym^3(GL_2(F_2))
coefficient action, its discriminant invariant, and the obstruction to
identifying this arithmetic action with the selected Csaszar face system.
"""
from __future__ import annotations
from itertools import product
from collections import Counter

FORMS = tuple(product(range(2), repeat=4))  # (a,b,c,d)
MONOMIALS = ((3, 0), (2, 1), (1, 2), (0, 3))


def gl2_f2():
    return tuple((p, q, r, s) for p, q, r, s in product(range(2), repeat=4)
                 if (p*s - q*r) % 2 == 1)


def poly_mul(P, Q):
    out = Counter()
    for (i, j), x in P.items():
        for (k, ell), y in Q.items():
            out[(i+k, j+ell)] += x*y
    return {m: v % 2 for m, v in out.items() if v % 2}


def substitute_binary_cubic(g, form):
    """Coefficients of f(px+qy, rx+sy), over F2."""
    p, q, r, s = g
    a, b, c, d = form
    X, Y = {(1, 0): p, (0, 1): q}, {(1, 0): r, (0, 1): s}
    X2, Y2 = poly_mul(X, X), poly_mul(Y, Y)
    terms = (
        (poly_mul(X2, X), a),
        (poly_mul(X2, Y), b),
        (poly_mul(X, Y2), c),
        (poly_mul(Y2, Y), d),
    )
    out = Counter()
    for poly, coefficient in terms:
        for monomial, value in poly.items():
            out[monomial] += coefficient * value
    return tuple(out[m] % 2 for m in MONOMIALS)


def discriminant_mod2(form):
    # Disc = b^2 c^2 - 4ac^3 - 4b^3d - 27a^2d^2 + 18abcd.
    # Reduction modulo 2 leaves b^2 c^2 + a^2 d^2 = bc + ad.
    a, b, c, d = form
    return (b*c + a*d) % 2


def orbit_partition():
    group = gl2_f2()
    unseen = set(FORMS)
    result = []
    while unseen:
        representative = min(unseen)
        orbit = frozenset(substitute_binary_cubic(g, representative) for g in group)
        result.append((representative, tuple(sorted(orbit))))
        unseen.difference_update(orbit)
    return tuple(result)


def fano_face_system():
    A = tuple(tuple(sorted((i, (i+1) % 7, (i+3) % 7))) for i in range(7))
    B = tuple(tuple(sorted((i, (i+2) % 7, (i+3) % 7))) for i in range(7))
    return frozenset(A + B)


def embedded_gl2_f2_vertex_permutation(g):
    """Embed GL2(F2) as diag(g,1) in GL3(F2), in bit basis (x,y,z)."""
    p, q, r, s = g
    powers = (1, 2, 4, 3, 6, 7, 5)  # 1, alpha, ..., alpha^6
    label = {state: i for i, state in enumerate(powers)}
    image = []
    for state in powers:
        x, y, z = state & 1, (state >> 1) & 1, (state >> 2) & 1
        xx, yy = (p*x + q*y) % 2, (r*x + s*y) % 2
        image.append(label[xx + 2*yy + 4*z])
    return tuple(image)


def preserves_face_system(permutation):
    faces = fano_face_system()
    return all(tuple(sorted(permutation[v] for v in face)) in faces for face in faces)



def coefficient_matrix(g):
    """4x4 matrix of Sym^3 substitution in basis x^3,x^2y,xy^2,y^3."""
    columns = tuple(substitute_binary_cubic(g, basis) for basis in (
        (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)
    ))
    return tuple(tuple(columns[j][i] for j in range(4)) for i in range(4))


def block_operator_ledger():
    """Dimension ledger for state, edge, face and arithmetic coefficient modules."""
    from jessen_fano_csaszar_operators import (
        state_operator_permutations, label_R, label_S,
        vertex_permutation_for_label_map, induced_edge_permutation,
        induced_face_permutation,
    )
    m8, s8 = state_operator_permutations()
    r7 = vertex_permutation_for_label_map(label_R)
    return {
        "state_block_dimension": len(m8),
        "edge_block_dimension": len(induced_edge_permutation(r7)),
        "face_block_dimension": len(induced_face_permutation(r7)),
        "binary_cubic_coefficient_block_dimension": 4,
        "arithmetic_group_order": len(gl2_f2()),
        "operator_blocks_are_distinct": (8, 21, 14, 4),
    }


def audit():
    group = gl2_f2()
    partitions = orbit_partition()
    disc_invariant = all(
        discriminant_mod2(substitute_binary_cubic(g, f)) == discriminant_mod2(f)
        for g in group for f in FORMS
    )
    orbit_sizes = Counter(len(orbit) for _, orbit in partitions)
    discriminant_counts = Counter(discriminant_mod2(f) for f in FORMS)
    embedded_face_preservation = tuple(
        preserves_face_system(embedded_gl2_f2_vertex_permutation(g)) for g in group
    )
    return {
        "group_order_GL2_F2": len(group),
        "coefficient_matrices": tuple(coefficient_matrix(g) for g in group),
        "block_operator_ledger": block_operator_ledger(),
        "binary_cubic_coefficient_dimension": 4,
        "forms_over_F2": len(FORMS),
        "discriminant_mod2_formula": "bc+ad",
        "discriminant_invariant_under_GL2_F2": disc_invariant,
        "orbit_representatives_and_sizes": tuple((rep, len(orb)) for rep, orb in partitions),
        "orbit_size_histogram": dict(sorted(orbit_sizes.items())),
        "discriminant_value_counts": dict(sorted(discriminant_counts.items())),
        "embedded_GL2_F2_face_preservation": embedded_face_preservation,
        "embedded_GL2_F2_nonidentity_preservers": sum(embedded_face_preservation) - 1,
        "interpretation": (
            "GL2(F2) acts on binary-cubic coefficients and preserves the mod-2 "
            "discriminant; the chosen block embedding does not preserve the "
            "14-face Csaszar system except at the identity."
        ),
    }


if __name__ == "__main__":
    for key, value in audit().items():
        print(f"{key}: {value}")

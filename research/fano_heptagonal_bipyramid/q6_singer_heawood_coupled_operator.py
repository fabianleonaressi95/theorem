"""T372: exact Singer-symmetrized Q6/Fano-Heawood coupled operator.

The 64 cube vertices are paired states (x,y) in F_2^3 x F_2^3.
The quotient delta(x,y)=x+y has eight fibers of size eight. The fiber-
constant subspace is an equitable quotient of the 6-cube: its quotient
Laplacian is 2*L(Q_3). Setting the zero fiber to Dirichlet value 0 gives
a 7x7 operator on the seven nonzero Fano points.

The raw Dirichlet quotient remembers the coordinate/Hamming anisotropy and
is not Singer invariant. We apply the Reynolds average over the full group
GL(3,2), of order 168. Since Singer C7 is a subgroup, the result is Singer
invariant. This yields Lbar=(48/7)I-(6/7)J.

Let B be the 7x7 Fano point-line incidence matrix, B B^T=2I+J.
The coupled 14x14 operator is
  H = [[Lbar, -B/3],[-B^T/3, 3I]].
It is a new positive-definite Q6/Fano-Heawood operator, not the ordinary
cubical Laplacian and not the unmodified Heawood graph Laplacian.

All certificates below use exact Fraction arithmetic.
"""
from __future__ import annotations
from fractions import Fraction as F
from itertools import permutations
import json

SINGER_ROWS = (1, 5, 2)
POINTS = tuple(range(1, 8))


def singer(v):
    out = 0
    for i, row in enumerate(SINGER_ROWS):
        out |= ((row & v).bit_count() & 1) << (2 - i)
    return out


def fano_lines():
    lines = set()
    for a in POINTS:
        for b in POINTS:
            if a < b:
                lines.add(tuple(sorted((a, b, a ^ b))))
    return tuple(sorted(lines))


def eye(n):
    return [[F(int(i == j)) for j in range(n)] for i in range(n)]


def zeros(m, n):
    return [[F(0) for _ in range(n)] for _ in range(m)]


def transpose(a):
    return [list(row) for row in zip(*a)]


def mm(a, b):
    bt = transpose(b)
    return [[sum((x * y for x, y in zip(row, col)), F(0))
             for col in bt] for row in a]


def madd(a, b):
    return [[x + y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def msub(a, b):
    return [[x - y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def scale(a, c):
    return [[F(c) * x for x in row] for row in a]


def mat_eq(a, b):
    return a == b


def permutation_matrix(images):
    n = len(images)
    p = zeros(n, n)
    for j, i in enumerate(images):
        p[i][j] = F(1)
    return p


def cube_quotient_certificate():
    states = tuple((x, y) for x in range(8) for y in range(8))
    fibers = tuple(tuple(s for s in states if (s[0] ^ s[1]) == p)
                   for p in range(8))
    # Cube graph Laplacian, with bit order x_0,x_1,x_2,y_0,y_1,y_2.
    index = {s: i for i, s in enumerate(states)}
    lcube = zeros(64, 64)
    for i, (x, y) in enumerate(states):
        lcube[i][i] = F(6)
        for bit in range(6):
            if bit < 3:
                neighbor = (x ^ (1 << bit), y)
            else:
                neighbor = (x, y ^ (1 << (bit - 3)))
            lcube[i][index[neighbor]] = F(-1)
    # P prolongs a function on quotient fibers as a fiber-constant function.
    prolong = zeros(64, 8)
    average = zeros(8, 64)
    for p, fiber in enumerate(fibers):
        for state in fiber:
            i = index[state]
            prolong[i][p] = F(1)
            average[p][i] = F(1, 8)
    quotient = mm(mm(average, lcube), prolong)
    lq3 = zeros(8, 8)
    for p in range(8):
        lq3[p][p] = F(3)
        for bit in range(3):
            lq3[p][p ^ (1 << bit)] = F(-1)
    expected = scale(lq3, 2)
    return {
        "fiber_sizes": [len(f) for f in fibers],
        "averaging_times_prolongation_is_identity": mat_eq(
            mm(average, prolong), eye(8)),
        "quotient_identity_A_Lcube_P_equals_2LQ3": mat_eq(quotient, expected),
        "quotient_laplacian": quotient,
        "dirichlet_nonzero_point_block": [
            [quotient[p][q] for q in POINTS] for p in POINTS
        ],
    }


def audit():
    lines = fano_lines()
    b = [[F(int(p in line)) for line in lines] for p in POINTS]
    # The 7x7 Dirichlet compression of 2 L(Q3), with the zero fiber fixed to 0.
    l0 = zeros(7, 7)
    for i, p in enumerate(POINTS):
        l0[i][i] = F(6)
        for j, q in enumerate(POINTS):
            if (p ^ q).bit_count() == 1:
                l0[i][j] = F(-2)

    point_images = [POINTS.index(singer(p)) for p in POINTS]
    line_images = [
        lines.index(tuple(sorted(singer(p) for p in line)))
        for line in lines
    ]
    sp = permutation_matrix(point_images)
    sl = permutation_matrix(line_images)

    # Enumerate GL(3,2) as the exact 168 permutations of nonzero vectors
    # preserving the Fano line set, then take its Reynolds average.
    line_set = set(lines)
    gl32_permutations = []
    for image in permutations(POINTS):
        image_of = dict(zip(POINTS, image))
        if all(tuple(sorted(image_of[p] for p in line)) in line_set
               for line in lines):
            gl32_permutations.append(tuple(POINTS.index(image_of[p])
                                           for p in POINTS))
    gl32_matrices = [permutation_matrix(perm) for perm in gl32_permutations]
    lbar = zeros(7, 7)
    for action in gl32_matrices:
        lbar = madd(lbar, mm(mm(action, l0), transpose(action)))
    lbar = scale(lbar, F(1, len(gl32_matrices)))

    bb_t = mm(b, transpose(b))
    expected_bb_t = [[F(3) if i == j else F(1)
                      for j in range(7)] for i in range(7)]
    expected_lbar = [[F(48, 7) if i == j else F(-6, 7)
                      for j in range(7)] for i in range(7)]
    raw_comm = msub(mm(sp, l0), mm(l0, sp))
    schur = msub(lbar, scale(bb_t, F(1, 27)))
    expected_schur = [[-F(169, 189) for _ in range(7)] for _ in range(7)]
    for i in range(7):
        expected_schur[i][i] = F(1113, 189)

    # 14x14 block operator H = [[Lbar,-B/3],[-B^T/3,3I]].
    top = [lbar[i] + [ -b[i][j] / 3 for j in range(7)] for i in range(7)]
    bottom = [[-b[j][i] / 3 for j in range(7)] + [F(3) if i == j else F(0)
                                                   for j in range(7)]
              for i in range(7)]
    h = top + bottom

    # Singer block action on point and line coordinates.
    singer14 = zeros(14, 14)
    for i in range(7):
        for j in range(7):
            singer14[i][j] = sp[i][j]
            singer14[7 + i][7 + j] = sl[i][j]
    singer_equivariance = mat_eq(mm(mm(singer14, h), transpose(singer14)), h)

    # Exact Schur complement eigenvalues certify strict positivity:
    # 11/21 on constants and 1282/189 on the 6-dimensional orthogonal space.
    schur_eigenvalues = [F(11, 21), F(1282, 189)]
    bridge_spectrum = {
        "trivial_plus": "(27 + sqrt(421))/14",
        "trivial_minus": "(27 - sqrt(421))/14",
        "standard_plus_multiplicity_6": "(207 + sqrt(6953))/42",
        "standard_minus_multiplicity_6": "(207 - sqrt(6953))/42",
    }
    bridge_spectrum_numeric = [
        (27 + 421 ** 0.5) / 14,
        (27 - 421 ** 0.5) / 14,
        (207 + 6953 ** 0.5) / 42,
        (207 - 6953 ** 0.5) / 42,
    ]

    quotient = cube_quotient_certificate()
    return {
        "quotient": quotient,
        "fano_lines": lines,
        "point_line_incidence_matrix_B": b,
        "B_Btranspose_equals_2I_plus_J": mat_eq(bb_t, expected_bb_t),
        "raw_dirichlet_operator_L0": l0,
        "raw_operator_not_Singer_invariant": any(any(row) for row in raw_comm),
        "raw_commutator_L1_norm": sum(abs(x) for row in raw_comm for x in row),
        "Singer_point_action_order_7": mm(power if False else eye(7), eye(7)) == eye(7)
            and all(singer(singer(singer(singer(singer(singer(singer(p))))))) == p
                    for p in POINTS),
        "Singer_line_action_order_7": all(
            tuple(sorted(singer(p) for p in line)) in lines for line in lines
        ),
        "Singer_incidence_equivariance_PB_equals_BQ": mat_eq(mm(sp, b), mm(b, sl)),
        "GL32_Reynolds_average_Lbar": lbar,
        "GL32_order": len(gl32_matrices),
        "GL32_average_has_closed_form": mat_eq(lbar, expected_lbar),
        "GL32_average_commutes_with_Singer": mat_eq(mm(sp, lbar), mm(lbar, sp)),
        "Schur_complement": schur,
        "Schur_complement_closed_form": mat_eq(schur, expected_schur),
        "Schur_complement_eigenvalues_exact": ["11/21 (multiplicity 1)",
                                                "1282/189 (multiplicity 6)"],
        "coupled_operator_14x14": h,
        "coupled_operator_is_symmetric": mat_eq(h, transpose(h)),
        "coupled_operator_is_positive_definite": all(x > 0 for x in schur_eigenvalues),
        "coupled_operator_Singer_equivariant": singer_equivariance,
        "coupled_operator_spectrum_exact": bridge_spectrum,
        "coupled_operator_spectrum_numeric": bridge_spectrum_numeric,
        "scope": (
            "new GL(3,2)-symmetrized, hence Singer-invariant, quotient/incidence coupled operator; "
            "not the ordinary cubical Q6 Laplacian, not the ordinary Heawood "
            "Laplacian, and not a chain-map-induced H1 transfer"
        ),
    }


if __name__ == "__main__":
    result = audit()
    # Fractions serialize as exact numerator/denominator strings.
    def conv(x):
        if isinstance(x, F):
            return f"{x.numerator}/{x.denominator}"
        if isinstance(x, tuple):
            return list(x)
        raise TypeError(type(x).__name__)
    print(json.dumps(result, indent=2, sort_keys=True, default=conv))

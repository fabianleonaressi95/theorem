#!/usr/bin/env python3
"""Exact H1 audit: fixed-vertex sectors for the Q6 wreath-product action.

The carrier is the 64-point set V(Q6) = {0,1}^6.  For a conjugacy
class representative g, the sector module is Q[X^g], with the
centralizer C_G(g) acting by permutation.  The reported V6
multiplicity is

  dim Hom_C(Res_C V6, Q[X^g])
    = (1/|C|) sum_{h in C} chi_V6(h) |X^g intersect X^h|.

This is a fixed-vertex permutation-sector calculation.  It is NOT
cohomology of T^6, orbifold cohomology, or Borel equivariant cohomology.

V6 is the rational 6-dimensional irreducible induced from
A tensor B of H x H, H=B3 ~= S4 x C2, where
A=1' x det-sign (the T201 constituent 1'x-) and
B=standard_3(S4) x trivial (the T201 constituent 3x+).
"""
from __future__ import annotations

import itertools
import json
from pathlib import Path


def signed_perms_3():
    return [
        (perm, flips)
        for perm in itertools.permutations(range(3))
        for flips in itertools.product((0, 1), repeat=3)
    ]


def apply_sp3(value, sp):
    perm, flips = sp
    out = 0
    for i in range(3):
        bit = (value >> perm[i]) & 1
        out |= ((bit ^ flips[i]) << i)
    return out


def vertex_permutation(element):
    lo, hi, swap = element
    out = [0] * 64
    for x in range(64):
        low, high = x & 7, x >> 3
        if swap:
            low, high = high, low
        nl = apply_sp3(low, lo)
        nh = apply_sp3(high, hi)
        out[x] = (nh << 3) | nl
    return tuple(out)


def compose(p, q):
    """Permutation composition p after q."""
    return tuple(p[q[i]] for i in range(len(p)))


def permutation_sign(p):
    inversions = sum(
        1 for i in range(len(p)) for j in range(i + 1, len(p))
        if p[i] > p[j]
    )
    return -1 if inversions % 2 else 1


TETRAHEDRAL_AXES = (
    (1, 1, 1),
    (1, -1, -1),
    (-1, 1, -1),
    (-1, -1, 1),
)


def b3_exact_data(sp):
    """Return (S4 permutation, eps, A, B) for one signed 3-permutation.

    For its signed permutation matrix M, eps=det(M) and R=eps*M lies
    in SO(3).  R permutes the four unoriented body diagonals.
    A is 1'(S4) times eps; B is the standard 3D rational S4 module.
    """
    perm, flips = sp
    eps = permutation_sign(perm) * (-1) ** sum(flips)
    p4 = []
    for v in TETRAHEDRAL_AXES:
        w = tuple(
            eps * (-1 if flips[i] else 1) * v[perm[i]]
            for i in range(3)
        )
        if w in TETRAHEDRAL_AXES:
            p4.append(TETRAHEDRAL_AXES.index(w))
        else:
            opposite = tuple(-x for x in w)
            if opposite not in TETRAHEDRAL_AXES:
                raise AssertionError("body-diagonal action is not well-defined")
            p4.append(TETRAHEDRAL_AXES.index(opposite))
    p4 = tuple(p4)
    a_character = permutation_sign(p4) * eps
    b_character = sum(1 for i, image in enumerate(p4) if image == i) - 1
    cycle_type_seen = set()
    cycle_lengths = []
    for i in range(4):
        if i not in cycle_type_seen:
            j, length = i, 0
            while j not in cycle_type_seen:
                cycle_type_seen.add(j)
                length += 1
                j = p4[j]
            cycle_lengths.append(length)
    cycle_type = tuple(sorted(cycle_lengths, reverse=True))
    s4_class = {
        (1, 1, 1, 1): 0, (2, 1, 1): 1, (2, 2): 2,
        (3, 1): 3, (4,): 4,
    }[cycle_type]
    standard_sign_character = (3, -1, -1, 0, 1)[s4_class]
    c_character = standard_sign_character * eps
    return p4, eps, a_character, b_character, c_character


def standard_s4_matrix(p4):
    """Matrix of the standard S4 representation in basis e_i-e_3."""
    matrix = [[0] * 3 for _ in range(3)]
    for col in range(3):
        image = p4[col]
        image_of_fourth = p4[3]
        for row in range(3):
            matrix[row][col] = (
                (1 if image == row else 0)
                - (1 if image_of_fourth == row else 0)
            )
    return tuple(tuple(row) for row in matrix)


def matmul(a, b):
    return tuple(
        tuple(sum(a[i][k] * b[k][j] for k in range(len(b)))
              for j in range(len(b[0])))
        for i in range(len(a))
    )


def rho_v6(element, b3_data):
    """Exact 6x6 rational matrix of Ind_(H x H)^G(A tensor B)."""
    lo, hi, swap = element
    plo, _, alo, _, _ = b3_data[lo]
    phi, _, ahi, _, _ = b3_data[hi]
    blo = standard_s4_matrix(plo)
    bhi = standard_s4_matrix(phi)
    upper = tuple(tuple(alo * bhi[i][j] for j in range(3)) for i in range(3))
    lower = tuple(tuple(ahi * blo[i][j] for j in range(3)) for i in range(3))
    result = [[0] * 6 for _ in range(6)]
    if not swap:
        for i in range(3):
            for j in range(3):
                result[i][j] = upper[i][j]
                result[i + 3][j + 3] = lower[i][j]
    else:
        for i in range(3):
            for j in range(3):
                result[i][j + 3] = upper[i][j]
                result[i + 3][j] = lower[i][j]
    return tuple(tuple(row) for row in result)


def matrix_trace(matrix):
    return sum(matrix[i][i] for i in range(len(matrix)))


def build_generators(signed_perms):
    identity_sp = signed_perms[0]
    generators = []
    for block in (0, 1):
        for axis in range(3):
            flips = [0, 0, 0]
            flips[axis] = 1
            sp = (tuple(range(3)), tuple(flips))
            generators.append((sp, identity_sp, 0) if block == 0
                              else (identity_sp, sp, 0))
        for i, j in ((0, 1), (1, 2)):
            perm = list(range(3))
            perm[i], perm[j] = perm[j], perm[i]
            sp = (tuple(perm), (0, 0, 0))
            generators.append((sp, identity_sp, 0) if block == 0
                              else (identity_sp, sp, 0))
    generators.append((identity_sp, identity_sp, 1))
    return generators


def tuple_inverse(p):
    inverse = [0] * len(p)
    for i, image in enumerate(p):
        inverse[image] = i
    return tuple(inverse)


def conjugacy_classes(permutations, lookup, generator_indices):
    unseen = set(range(len(permutations)))
    classes = []
    conjugators = {}
    identity = tuple(range(64))
    while unseen:
        seed = min(unseen)
        found = {seed}
        stack = [seed]
        conjugators[seed] = lookup[identity]
        while stack:
            g = stack.pop()
            for h in generator_indices:
                hgh_inv = compose(
                    compose(permutations[h], permutations[g]),
                    tuple_inverse(permutations[h]),
                )
                conjugate = lookup[hgh_inv]
                if conjugate not in found:
                    conjugators[conjugate] = lookup[
                        compose(permutations[h],
                                permutations[conjugators[g]])
                    ]
                    found.add(conjugate)
                    stack.append(conjugate)
        classes.append(sorted(found))
        unseen.difference_update(found)
    return classes, conjugators


def element_order(index, permutations, lookup, identity_index):
    power = tuple(range(64))
    element = permutations[index]
    order = 0
    while True:
        power = compose(element, power)
        order += 1
        if lookup[power] == identity_index:
            return order


def axis_permutation_sign(vertex_perm):
    """Sign of the linear coordinate permutation of an affine cube map."""
    translation = vertex_perm[0]
    axis_map = []
    for axis in range(6):
        difference = vertex_perm[1 << axis] ^ translation
        if difference == 0 or difference & (difference - 1):
            raise AssertionError("cube action is not a signed coordinate permutation")
        axis_map.append(difference.bit_length() - 1)
    return permutation_sign(axis_map)


def compute_certificate():
    signed_perms = signed_perms_3()
    elements = [
        (lo, hi, swap)
        for lo in signed_perms
        for hi in signed_perms
        for swap in (0, 1)
    ]
    permutations = [vertex_permutation(element) for element in elements]
    lookup = {p: i for i, p in enumerate(permutations)}
    if len(lookup) != 4608:
        raise AssertionError("the proposed action is not faithful/order 4608")

    identity_permutation = tuple(range(64))
    identity_index = lookup[identity_permutation]
    generators = build_generators(signed_perms)
    generator_indices = [lookup[vertex_permutation(g)] for g in generators]

    generated = {identity_index}
    frontier = [identity_index]
    while frontier:
        current = frontier.pop()
        for generator in generator_indices:
            product = lookup[compose(permutations[current],
                                     permutations[generator])]
            if product not in generated:
                generated.add(product)
                frontier.append(product)
    if len(generated) != 4608:
        raise AssertionError("the listed generators do not generate G")

    b3_data = [b3_exact_data(sp) for sp in signed_perms]
    b3_index = {sp: i for i, sp in enumerate(signed_perms)}
    representation_matrices = [
        rho_v6((b3_index[lo], b3_index[hi], swap), b3_data)
        for lo, hi, swap in elements
    ]
    character = [matrix_trace(matrix) for matrix in representation_matrices]
    if any(not isinstance(value, int) for value in character):
        raise AssertionError("V6 character is not integer-valued")

    # Exact bridge to T201's mixed 49-dimensional vertex-function sector.
    sp8 = [tuple(apply_sp3(x, sp) for x in range(8)) for sp in signed_perms]
    sp8_lookup = {p: i for i, p in enumerate(sp8)}
    chi7 = [sum(1 for x in range(8) if p[x] == x) - 1 for p in sp8]
    a_chars = [data[2] for data in b3_data]
    b_chars = [data[3] for data in b3_data]
    c_chars = [data[4] for data in b3_data]
    if any(chi7[i] != a_chars[i] + b_chars[i] + c_chars[i]
           for i in range(48)):
        raise AssertionError("the exact 7D contrast decomposition A+B+C failed")

    chi_v11 = []
    sign6 = []
    for (lo, hi, swap), p in zip(elements, permutations):
        il, ih = b3_index[lo], b3_index[hi]
        if not swap:
            chi_v11.append(chi7[il] * chi7[ih])
            sign6.append(axis_permutation_sign(p))
            if sign6[-1] != permutation_sign(b3_data[il][0]) * permutation_sign(b3_data[ih][0]):
                raise AssertionError("sign6 restriction to G0 is not sign4 x sign4")
        else:
            product8 = tuple(sp8[il][sp8[ih][x]] for x in range(8))
            chi_v11.append(chi7[sp8_lookup[product8]])
            sign6.append(axis_permutation_sign(p))

    v6_in_v11_numerator = sum(a * b for a, b in zip(character, chi_v11))
    if v6_in_v11_numerator != 4608:
        raise AssertionError("V6 is not a unique constituent of the exact V11 sector")

    for g in range(4608):
        for s in generator_indices:
            product_index = lookup[compose(permutations[g], permutations[s])]
            if sign6[product_index] != sign6[g] * sign6[s]:
                raise AssertionError("the T201 permutation-sign twist is not a character")

    for g in range(4608):
        for s in generator_indices:
            product_index = lookup[compose(permutations[g], permutations[s])]
            if matmul(representation_matrices[g],
                      representation_matrices[s]) != representation_matrices[product_index]:
                raise AssertionError("V6 matrices fail the representation law")

    character_norm_numerator = sum(value * value for value in character)
    if character_norm_numerator != 4608:
        raise AssertionError("V6 character norm is not exactly one")
    fs_numerator = sum(
        character[lookup[compose(p, p)]] for p in permutations
    )
    if fs_numerator != 4608:
        raise AssertionError("Frobenius-Schur indicator is not exactly +1")

    classes, conjugators = conjugacy_classes(
        permutations, lookup, generator_indices
    )
    if len(classes) != 65 or sum(map(len, classes)) != 4608:
        raise AssertionError("conjugacy-class partition is incomplete")

    fixed_sets = [
        tuple(i for i, image in enumerate(p) if image == i)
        for p in permutations
    ]
    representative_invariance_checks = 0
    for conjugacy_class in classes:
        representative = conjugacy_class[0]
        for member in conjugacy_class:
            x = permutations[conjugators[member]]
            conjugate = compose(
                compose(x, permutations[representative]), tuple_inverse(x)
            )
            if lookup[conjugate] != member:
                raise AssertionError("stored conjugator does not reach class member")
            image_fixed = {x[v] for v in fixed_sets[representative]}
            if image_fixed != set(fixed_sets[member]):
                raise AssertionError("fixed-vertex sector changes incorrectly under conjugacy")
            if character[member] != character[representative]:
                raise AssertionError("V6 character is not constant on a class")
            representative_invariance_checks += 1
    if representative_invariance_checks != 4608:
        raise AssertionError("not all class representatives were checked")

    sector_rows = []
    for class_index, conjugacy_class in enumerate(classes):
        representative = conjugacy_class[0]
        fixed_g = set(fixed_sets[representative])
        centralizer = [
            h for h in range(4608)
            if compose(permutations[h], permutations[representative])
            == compose(permutations[representative], permutations[h])
        ]
        traces = [
            len(fixed_g.intersection(fixed_sets[h]))
            for h in centralizer
        ]
        centralizer_order = len(centralizer)
        invariant_numerator = sum(traces)
        multiplicity_numerator = sum(
            character[h] * trace
            for h, trace in zip(centralizer, traces)
        )
        if invariant_numerator % centralizer_order:
            raise AssertionError("centralizer invariant dimension is not integral")
        if multiplicity_numerator % centralizer_order:
            raise AssertionError("V6 multiplicity is not integral")
        if fixed_g:
            sector_rows.append({
                "class_index": class_index,
                "class_size": len(conjugacy_class),
                "element_order": element_order(
                    representative, permutations, lookup, identity_index
                ),
                "centralizer_order": centralizer_order,
                "chi_v6_representative": character[representative],
                "fixed_vertices": len(fixed_g),
                "centralizer_invariant_dimension":
                    invariant_numerator // centralizer_order,
                "induced_v6_multiplicity":
                    multiplicity_numerator // centralizer_order,
            })

    sector_rows.sort(key=lambda row: (
        row["class_size"], row["element_order"],
        row["centralizer_order"], row["fixed_vertices"]
    ))
    if len(sector_rows) != 9:
        raise AssertionError("expected exactly nine nonempty fixed sectors")
    if any(row["centralizer_invariant_dimension"] != 1
           for row in sector_rows):
        raise AssertionError("unexpected centralizer-invariant dimension")
    twisted_multiplicity = sum(
        row["induced_v6_multiplicity"]
        for row in sector_rows if row["class_size"] != 1
    )
    total_multiplicity = sum(
        row["induced_v6_multiplicity"] for row in sector_rows
    )
    if twisted_multiplicity != 15 or total_multiplicity != 16:
        raise AssertionError("candidate 15/16 multiplicities not reproduced")

    return {
        "status": "EXACT_CERTIFICATE",
        "carrier": "X = V(Q6) = {0,1}^6 (64 vertices)",
        "sector_module": "Ind_{C_G(g)}^G Q[X^g], one summand per conjugacy class",
        "group": {
            "description": "(B3 x B3) semidirect C2, with block swap",
            "order": 4608,
            "faithful_action_on_64_vertices": True,
            "conjugacy_class_count": len(classes),
            "class_sizes_sum": sum(map(len, classes)),
            "generating_set_size": len(generator_indices),
            "representative_invariance_checks": representative_invariance_checks,
        },
        "v6": {
            "construction": "Ind_{B3 x B3}^G(A tensor B)",
            "factor_A": "1' of S4 times determinant character of B3 (T201: 1'x-)",
            "factor_B": "standard 3-dimensional rational S4 representation (T201: 3x+)",
            "dimension": 6,
            "field": "Q",
            "explicit_integral_6x6_matrices": True,
            "representation_law_checked_on_all_elements_and_generators": True,
            "character_values_integral": True,
            "character_norm_numerator": character_norm_numerator,
            "character_norm_denominator": 4608,
            "frobenius_schur_numerator": fs_numerator,
            "frobenius_schur_denominator": 4608,
            "irreducible": True,
            "frobenius_schur_indicator": 1,
            "character_first_10": character[:10],
            "exact_multiplicity_in_T201_mixed_V11": v6_in_v11_numerator // 4608,
            "V11_exact_7d_factor_decomposition": "Q^8 / Q = A(1'x-) + B(3x+) + C(3'x-)",
            "T201_sign6_twist_is_exact_character": True,
            "T201_sign6_restriction_to_G0": "sign4(low) * sign4(high)",
            "T201_twisted_G0_pair": "(1x- tensor 3'x+) + (3'x+ tensor 1x-)",
        },
        "fixed_vertex_sectors": {
            "classes_with_nonempty_fixed_set": len(sector_rows),
            "classes_with_empty_fixed_set": len(classes) - len(sector_rows),
            "centralizer_invariant_dimension_each_nonempty_sector": 1,
            "twisted_nonidentity_v6_multiplicity": twisted_multiplicity,
            "total_inertia_v6_multiplicity_in_this_permutation_model":
                total_multiplicity,
            "multiplicity_formula":
                "sum_{h in C_G(g)} chi_V6(h) * |X^g intersect X^h| / |C_G(g)|",
            "invariant_dimension_formula":
                "sum_{h in C_G(g)} |X^g intersect X^h| / |C_G(g)|",
            "sectors_sorted_by_class_size": sector_rows,
        },
        "scope_warning": (
            "Exact fixed-vertex permutation-sector certificate only. "
            "Not H*(T^6), age-graded orbifold cohomology, Borel equivariant "
            "cohomology, or a proof of Adiprasito 9.2."
        ),
    }


def main():
    result = compute_certificate()
    output = Path(__file__).resolve().parents[2] / "audits" / "Q6_H1_ORBIFOLD_V6.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact H2 audit for Borel cohomology of T6 with V6 coefficients.

The group G acts on six circle factors through the two signed 3-axis
blocks and their swap. The repository's T212 prose says bit flips act
as translations (hence trivially on H1), while its sp6_matrix routine
retains them as signs. We therefore compute both coherent conventions:
  signed: retain coordinate reflections on H1;
  unsigned: discard the flip translations on H1.
The V6-isotypic invariant space is zero in every degree in both cases.
"""
from __future__ import annotations

import json
import sys
from math import comb
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from audit_q6_h1_orbifold_v6 import (
    b3_exact_data,
    rho_v6,
    signed_perms_3,
    vertex_permutation,
)


def permutation_cycles(permutation):
    seen = set()
    cycles = []
    for start in range(len(permutation)):
        if start in seen:
            continue
        cycle = []
        current = start
        while current not in seen:
            seen.add(current)
            cycle.append(current)
            current = permutation[current]
        cycles.append(cycle)
    return cycles


def exterior_character(element, signed):
    """Exact coefficients of det(I+tM)=sum tr(Lambda^k M)t^k."""
    lo, hi, swap = element
    blocks = [(0, lo), (3, hi)]
    if swap:
        blocks = [(3, lo), (0, hi)]
    axis_image = [None] * 6
    axis_sign = [None] * 6
    for base, (permutation, flips) in blocks:
        for output_axis in range(3):
            source_axis = base + permutation[output_axis]
            target_axis = base + output_axis
            axis_image[source_axis] = target_axis
            axis_sign[source_axis] = (-1) ** flips[output_axis] if signed else 1

    coefficients = [1] + [0] * 6
    for cycle in permutation_cycles(axis_image):
        length = len(cycle)
        sign = 1
        for axis in cycle:
            sign *= axis_sign[axis]
        factor = [1] + [0] * 6
        factor[length] = -((-1) ** length) * sign
        product = [0] * 7
        for i, left in enumerate(coefficients):
            for j, right in enumerate(factor):
                if i + j <= 6:
                    product[i + j] += left * right
        coefficients = product
    return coefficients


def compute_certificate():
    signed_perms = signed_perms_3()
    b3_data = [b3_exact_data(sp) for sp in signed_perms]
    b3_index = {sp: i for i, sp in enumerate(signed_perms)}
    elements = [(lo, hi, swap) for lo in signed_perms
                for hi in signed_perms for swap in (0, 1)]
    vertex_perms = [vertex_permutation(g) for g in elements]
    lookup = {p: i for i, p in enumerate(vertex_perms)}
    if len(lookup) != 4608:
        raise AssertionError("G action on vertices is not faithful/order 4608")

    matrices = [
        rho_v6((b3_index[lo], b3_index[hi], swap), b3_data)
        for lo, hi, swap in elements
    ]
    character = [sum(matrix[i][i] for i in range(6))
                 for matrix in matrices]
    if sum(value * value for value in character) != 4608:
        raise AssertionError("V6 character norm is not exactly one")

    inverse_indices = []
    for permutation in vertex_perms:
        inverse = [0] * 64
        for source, target in enumerate(permutation):
            inverse[target] = source
        inverse_indices.append(lookup[tuple(inverse)])
    dual_character = [character[index] for index in inverse_indices]
    if dual_character != character:
        raise AssertionError("V6 character is not real/self-dual")

    conventions = {}
    for name, signed in (("signed_reflections", True),
                         ("flip_translations_trivial_on_H1", False)):
        numerators = [0] * 7
        identity_dimensions = None
        for element, chi_dual in zip(elements, dual_character):
            ext = exterior_character(element, signed=signed)
            if identity_dimensions is None:
                identity_dimensions = ext
            for degree in range(7):
                numerators[degree] += chi_dual * ext[degree]
        if identity_dimensions != [comb(6, k) for k in range(7)]:
            raise AssertionError("exterior identity dimensions are incorrect")
        if any(value != 0 for value in numerators):
            raise AssertionError("V6 coefficient invariants are not zero")
        conventions[name] = {
            "H1_action": ("signed coordinate permutation" if signed
                          else "coordinate permutation; bit-flip translations act trivially"),
            "exterior_dimensions": identity_dimensions,
            "invariant_character_inner_product_numerators": numerators,
            "denominator": 4608,
            "V6_multiplicities_in_Hk_T6": [0] * 7,
        }

    return {
        "status": "EXACT_CERTIFICATE",
        "carrier": "T6 = (S1)^6",
        "group_order": 4608,
        "coefficient_system": "dual of the rational H1 representation V6; V6 is self-dual",
        "V6_character_norm_numerator": sum(value * value for value in character),
        "V6_character_norm_denominator": 4608,
        "V6_self_dual_character_checked": True,
        "action_convention_audit": conventions,
        "rational_borel_cohomology": {
            "H_G^k(T6;V6)": [0] * 7,
            "reason": (
                "For finite G over Q, H^p(G;M)=0 for p>0. "
                "The Borel spectral sequence reduces to "
                "(H^q(T6;Q) tensor V6*)^G; exact character inner products "
                "show these invariant spaces vanish for q=0,...,6."
            ),
            "spectral_sequence": "E2 is zero in every bidegree; E-infinity is zero",
        },
        "scope_warning": (
            "Exact for the two explicit candidate actions on T6 tested here. "
            "T212 contains a convention mismatch: prose says bit flips are "
            "translations trivial on H1, while its sp6_matrix retains signs. "
            "Both conventions give zero V6 invariants. The intended geometric "
            "lift must still be fixed before identifying this with the final "
            "Adiprasito carrier."
        ),
    }


def main():
    result = compute_certificate()
    output = Path(__file__).resolve().parents[2] / "audits" / "Q6_H2_T6_BOREL_V6.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact Q6-complement transport through the #1522 antipodal CSS isometry.

The #1522 certificate embeds C[Q6] (64 dimensions) as 32 orthogonal syndrome
sectors of dimension 2 inside the [[192,1,6]] antipodal relative CSS code.
This audit computes how the Q6 complement involution acts on that image.
"""
from itertools import product
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.audit_q6_antipodal_isometry import (
    RELATIVE_EDGES,
    edge_incidence_rows,
    face_boundary_rows,
    gf2_rank,
    logical_operators,
    parity,
    syndrome_of_z_error,
    syndrome_representatives,
)

KERNEL_REPEAT = 5
ALL_ONES_Y = tuple([1] * KERNEL_REPEAT)


def complement_bits(bits):
    return tuple(1 - bit for bit in bits)


def complement_y(y):
    return tuple(1 - bit for bit in y)


def sector_label(state):
    # state = (x0,x1,...,x5); label = (y=(x1,...,x5), b=x0)
    return state[1:], state[0]


def support(bits):
    return [i for i in range(len(RELATIVE_EDGES)) if (bits >> i) & 1]


def error_for_y(y, representatives):
    error = 0
    for bit, representative in zip(y, representatives):
        if bit:
            error ^= representative
    return error


def permutation_p(label):
    y, b = label
    return complement_y(y), 1 - b


def cycle_decomposition(labels, p):
    seen = set()
    cycles = []
    for label in labels:
        if label in seen:
            continue
        cycle = []
        current = label
        while current not in seen:
            seen.add(current)
            cycle.append(current)
            current = p(current)
        cycles.append(cycle)
    return cycles


def build_transport_data(return_data=False):
    hx_rows = edge_incidence_rows()
    hz_rows = face_boundary_rows()
    logical_x, logical_z = logical_operators()
    representatives = syndrome_representatives(hx_rows, logical_x)

    assert len(representatives) == KERNEL_REPEAT
    assert len(RELATIVE_EDGES) == 192
    assert gf2_rank(hx_rows) == 62
    assert gf2_rank(hz_rows) == 129
    assert parity(logical_x & logical_z) == 1

    e_all = 0
    for representative in representatives:
        e_all ^= representative

    syndrome_e_all = syndrome_of_z_error(e_all, hx_rows)
    assert len(syndrome_e_all) == 62
    assert list(syndrome_e_all[:KERNEL_REPEAT]) == [1] * KERNEL_REPEAT
    assert all(bit == 0 for bit in syndrome_e_all[KERNEL_REPEAT:])

    for i, representative in enumerate(representatives):
        syndrome = syndrome_of_z_error(representative, hx_rows)
        assert syndrome == tuple(int(j == i) for j in range(62))
        assert parity(representative & logical_x) == 0

    assert parity(e_all & logical_x) == 0

    y_labels = list(product((0, 1), repeat=KERNEL_REPEAT))
    for y in y_labels:
        assert error_for_y(complement_y(y), representatives) == (
            error_for_y(y, representatives) ^ e_all
        )
        syndrome_complemented = syndrome_of_z_error(
            error_for_y(complement_y(y), representatives), hx_rows
        )
        syndrome_plain = syndrome_of_z_error(error_for_y(y, representatives), hx_rows)
        assert syndrome_complemented == tuple(
            int(a) ^ int(b) for a, b in zip(syndrome_plain, syndrome_e_all)
        )

    labels = [(y, b) for y in y_labels for b in (0, 1)]
    assert len(labels) == 64
    assert all(permutation_p(permutation_p(label)) == label for label in labels)
    assert all(permutation_p(label) != label for label in labels)

    cycles = cycle_decomposition(labels, permutation_p)
    assert len(cycles) == 32
    assert all(len(cycle) == 2 for cycle in cycles)

    states = list(product((0, 1), repeat=6))
    assert len(states) == 64
    for state in states:
        y, b = sector_label(state)
        complemented = complement_bits(state)
        cy, cb = sector_label(complemented)
        assert (cy, cb) == permutation_p((y, b))

    data = {
        "certificate": "q6_complement_transport_through_antipodal_css_isometry",
        "reference_pr": 1522,
        "source": {
            "space": "C[Q6] = C[F_2^6]",
            "complement": "x -> (1-x_0,...,1-x_5)",
            "isometry": "V|x0,x1,...,x5> = E_(x1,...,x5)|x0>_L",
            "sector_label": "y=(x1,...,x5) in F_2^5",
            "logical_bit": "b=x0",
        },
        "code": {
            "parameters": "[[192,1,6]]",
            "rank_HX": 62,
            "rank_HZ": 129,
            "distance": 6,
        },
        "transport_operator": {
            "name": "R = E_{(1,...,1)} X_L",
            "E_all_support_edge_indices": support(e_all),
            "E_all_weight": e_all.bit_count(),
            "syndrome_shift_check_indices": [
                i for i, bit in enumerate(syndrome_e_all) if bit
            ],
            "maps_sector": "y -> complement_y(y) = y + (1,...,1) in F_2^5",
            "maps_logical_bit": "b -> b+1 mod 2",
            "commutes_with_XL": True,
            "commutes_with_ZL": False,
            "logical_pauli_type": "X-like (commutes with X_L, anticommutes with Z_L)",
            "order": 2,
            "fixed_points_on_64_image": 0,
            "transpositions_on_64_image": 32,
            "eigenvalue_multiplicities": {"+1": 32, "-1": 32},
        },
        "exact_identities": {
            "E_all_equals_product_of_five_syndrome_representatives": True,
            "E_all_syndrome_is_unit_on_first_five_X_checks": True,
            "error_for_complement_y_equals_E_all_times_error_for_y": True,
            "syndrome_of_complement_y_equals_syndrome_plus_s_all": True,
            "V_complement_equals_R_V_on_all_64_basis_states": True,
            "complement_induced_map_is_fixed_point_free_involution": True,
            "complement_parity_eigenspaces_have_dimension_32_each": True,
        },
        "mobius_antitwin_connection": {
            "finite_avatar": (
                "The Q6 complement/antipodal map is represented on the CSS image "
                "by a fixed-point-free involution that flips the logical sheet "
                "bit (X_L factor) and translates the syndrome sector by the "
                "all-ones syndrome vector (E_all factor)."
            ),
            "holonomy_minus_one_interpretation": (
                "The nontrivial monodromy/sign is carried by the logical-sheet "
                "exchange factor X_L; the syndrome translation records transport "
                "between the 32 sectors without by itself changing the logical "
                "Pauli type."
            ),
            "relation_to_T256": (
                "T256 complement-parity even/odd sectors correspond under V to "
                "the +/-1 eigenspaces of R, each of dimension 32; complement-odd "
                "Q6 operators map to operators anticommuting with R."
            ),
            "scope": (
                "EXACT finite GF(2)/Pauli certificate on the 64-dimensional image. "
                "Continuum Möbius transport, Kerr/Anti-Twin dynamics, fault-"
                "tolerant readout and a canonical (v,chi) choice remain OPEN."
            ),
        },
        "epistemic_status": {
            "isometry_and_pauli_intertwining": "INHERITED_EXACT_CERTIFICATE_PR_1522",
            "complement_transport_and_spectrum": "EXACT_CERTIFICATE",
            "mobius_holonomy_physical_interpretation": "ANALOGY_WITH_EXACT_FINITE_AVATAR",
            "canonical_v_chi": "OPEN",
            "fault_tolerant_or_hardware_realization": "OPEN",
        },
        "verification": {
            "source_states_checked": 64,
            "syndrome_labels_checked": 32,
            "result": "PASS" if not return_data else "DATA",
        },
    }

    if return_data:
        return data, {
            "e_all": e_all,
            "syndrome_e_all": syndrome_e_all,
            "representatives": representatives,
            "logical_x": logical_x,
            "logical_z": logical_z,
            "hx_rows": hx_rows,
            "hz_rows": hz_rows,
        }
    return data


if __name__ == "__main__":
    print(json.dumps(build_transport_data(), indent=2, sort_keys=True))

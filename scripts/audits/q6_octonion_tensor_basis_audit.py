#!/usr/bin/env python3
"""Exact 64 = 8 x 8 tensor-basis realization of the Q6 orbit partition.

This proves a vector-space/basis correspondence only. It does not equip Q6
with octonion multiplication, nor does it claim an octonion-algebra isomorphism.
"""
import json
from itertools import product


def bits3(n):
    return tuple((n >> i) & 1 for i in range(3))


def audit():
    # Identify F_2^3 with labels 0,...,7; nonzero labels index imaginary
    # octonion basis vectors e_1,...,e_7, and zero indexes the real unit e_0.
    F = list(product((0, 1), repeat=3))
    encode = {v: sum(bit << i for i, bit in enumerate(v)) for v in F}
    decode = {n: bits3(n) for n in range(8)}
    assert len(encode) == len(decode) == 8
    assert all(decode[encode[v]] == v for v in F)

    # Q6 states are ordered pairs (x,y) in F_2^3 x F_2^3.
    states = list(product(F, F))
    tensor_basis = [(encode[x], encode[y]) for x, y in states]
    assert len(states) == 64
    assert len(set(tensor_basis)) == 64
    assert set(tensor_basis) == set(product(range(8), repeat=2))

    strata = {
        "unit": [(x, y) for x, y in states if x == (0,0,0) and y == (0,0,0)],
        "left_imaginary": [(x, y) for x, y in states if x != (0,0,0) and y == (0,0,0)],
        "right_imaginary": [(x, y) for x, y in states if x == (0,0,0) and y != (0,0,0)],
        "mixed": [(x, y) for x, y in states if x != (0,0,0) and y != (0,0,0)],
    }
    sizes = {k: len(v) for k, v in strata.items()}
    assert sizes == {"unit": 1, "left_imaginary": 7,
                     "right_imaginary": 7, "mixed": 49}

    # The canonical basis bijection sends (x,y) to e_idx(x) tensor e_idx(y).
    # Its four strata are exactly (1 tensor 1), (Im O tensor 1),
    # (1 tensor Im O), and (Im O tensor Im O).
    image_strata = {
        "unit": [(encode[x], encode[y]) for x, y in strata["unit"]],
        "left_imaginary": [(encode[x], encode[y]) for x, y in strata["left_imaginary"]],
        "right_imaginary": [(encode[x], encode[y]) for x, y in strata["right_imaginary"]],
        "mixed": [(encode[x], encode[y]) for x, y in strata["mixed"]],
    }
    assert len(image_strata["unit"]) == 1
    assert all(a != 0 and b == 0 for a, b in image_strata["left_imaginary"])
    assert all(a == 0 and b != 0 for a, b in image_strata["right_imaginary"])
    assert all(a != 0 and b != 0 for a, b in image_strata["mixed"])

    return {
        "status": "PASS_Q6_OCTONION_TENSOR_BASIS",
        "field": "F_2 for indexing; vector-space basis over R for tensor statement",
        "q6_state_set": "F_2^3 x F_2^3",
        "octonion_vector_space": "O = R^8 = R*1 direct_sum Im(O)",
        "tensor_space_dimension": 64,
        "basis_bijection": "Q6 state (x,y) maps to e_idx(x) tensor e_idx(y)",
        "stratum_sizes": sizes,
        "decomposition": "O tensor O = (R*1 tensor R*1) + (ImO tensor R*1) + (R*1 tensor ImO) + (ImO tensor ImO)",
        "decomposition_dimensions": [1, 7, 7, 49],
        "claims": {
            "64_state_basis_bijection": "EXACT_CERTIFICATE",
            "1_7_7_49_tensor_decomposition": "EXACT_CERTIFICATE",
            "q6_multiplication_matches_octonion_multiplication": "NOT_CLAIMED",
            "GL3_2_action_lifts_to_octonion_algebra_automorphisms": "OPEN",
            "E7_equivariant_56_state_model": "OPEN",
            "physical_interpretation": "CONDITIONAL"
        }
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))

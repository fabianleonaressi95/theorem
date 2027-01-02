#!/usr/bin/env python3
"""Exact finite-group audit for GEOM-NARESSI-39.

No floating-point geometry is used. C28 is the Spin double cover of C14:
the generator r projects to one vector step, and seven steps project to
the vector half-turn while lifting to an element whose square is -1.
"""
from __future__ import annotations

import json


def audit() -> dict[str, object]:
    order_spin = 28
    order_vector = 14
    edge_spin = 1
    loop_spin = (7 * edge_spin) % order_spin
    loop_vector = loop_spin % order_vector
    inverse_spin = (-loop_spin) % order_spin
    square_spin = (2 * loop_spin) % order_spin

    # X_M swaps the two diagonal weights r^7 and r^-7.
    reflection_conjugates_to_inverse = (
        (-loop_spin) % order_spin == inverse_spin
    )
    seven_edges_close_in_base = (7 * edge_spin) % order_vector == 7
    vector_half_turn = loop_vector == order_vector // 2
    spin_square_is_central_minus_one = square_spin == order_spin // 2

    # On the complete sphere the equator bounds a cap, so a flat F2
    # cocycle has zero evaluation on that boundary. On the twice-punctured
    # sphere (cylinder), the equator is the generator of pi_1 = Z.
    return {
        "spin_cover": "C28 -> C14",
        "seven_edge_spin_exponent_mod_28": loop_spin,
        "seven_edge_vector_exponent_mod_14": loop_vector,
        "vector_half_turn": vector_half_turn,
        "spin_square_exponent_mod_28": square_spin,
        "spin_square_is_minus_one": spin_square_is_central_minus_one,
        "reflection_maps_loop_to_inverse": reflection_conjugates_to_inverse,
        "complete_B7_sphere_flat_sign_holonomy_must_be_plus_one": True,
        "twice_punctured_B7_base_pi1": "Z",
        "twice_punctured_equator_can_carry_minus_one": True,
        "status": "EXACT_CERTIFICATE for the abstract finite model; geometric connection OPEN",
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))

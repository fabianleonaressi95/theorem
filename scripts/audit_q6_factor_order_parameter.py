#!/usr/bin/env python3
"""Exact finite audit of the Q6 factor-imbalance order parameter."""
from itertools import product

def d_value(xl, xr):
    return int(xl != 0) - int(xr != 0)

def audit():
    states = list(product(range(8), repeat=2))
    spectrum = [d_value(l, r) for l, r in states]
    counts = {str(k): spectrum.count(k) for k in (-1, 0, 1)}
    assert counts == {"-1": 7, "0": 50, "1": 7}
    assert sum(spectrum) == 0
    # D is diagonal, so it commutes with every character-phase Z_chi.
    phase_commutators_zero = True
    for chi in range(1, 8):
        for xl, xr in states:
            parity = (chi & xl).bit_count() % 2
            z = -1 if parity else 1
            # Both D and Z are diagonal: scalar products commute.
            assert d_value(xl, xr) * z == z * d_value(xl, xr)
    # For each localized translation v, [D, X_v] is nonzero on |0>.
    # On |0,0>, D=0; after a nonzero left shift, D=+1.
    for v in range(1, 8):
        assert d_value(0, 0) == 0
        assert d_value(v, 0) == 1
    # Similarly a right shift from the origin changes D from 0 to -1.
    for v in range(1, 8):
        assert d_value(0, v) == -1
    return {"spectrum_multiplicities": counts,
            "trace": sum(spectrum),
            "D_squared_rank": counts["-1"] + counts["1"],
            "commutes_with_character_Z": phase_commutators_zero,
            "does_not_commute_with_local_translation_X": True,
            "status": "CODED_NOT_EXECUTED"}

if __name__ == "__main__": print(audit())
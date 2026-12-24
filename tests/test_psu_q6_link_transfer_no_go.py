import math

from scripts.audit_psu_q6_link_transfer_no_go import (
    N_Q6,
    SECTOR_DIMS,
    apply_evolution,
    apply_link_involution,
)


def basis_state(index: int, side: str):
    minus = [0j] * N_Q6
    plus = [0j] * N_Q6
    (minus if side == "minus" else plus)[index] = 1.0 + 0.0j
    return minus, plus


def test_q6_carrier_keeps_all_four_sectors():
    assert SECTOR_DIMS == (1, 7, 7, 49)
    assert sum(SECTOR_DIMS) == N_Q6 == 64


def test_unitary_link_block_is_an_involution():
    phase = complex(math.cos(0.73), math.sin(0.73))
    minus, plus = basis_state(23, "minus")
    once = apply_link_involution(minus, plus, phase)
    twice = apply_link_involution(*once, phase)
    assert max(abs(a - b) for a, b in zip(twice[0] + twice[1], minus + plus)) < 1e-12


def test_scalar_link_transfers_sheet_but_not_q6_label():
    phase = complex(math.cos(0.41), math.sin(0.41))
    minus, plus = basis_state(41, "minus")
    out_minus, out_plus = apply_evolution(minus, plus, phase, math.pi / 2)
    assert sum(abs(z) ** 2 for z in out_minus) < 1e-12
    assert abs(sum(abs(z) ** 2 for z in out_plus) - 1.0) < 1e-12
    support = [i for i, z in enumerate(out_plus) if abs(z) > 1e-12]
    assert support == [41]


def test_transfer_probability_is_sin_squared_for_any_angle():
    phase = complex(math.cos(0.19), math.sin(0.19))
    angle = 0.287
    minus, plus = basis_state(5, "minus")
    out_minus, out_plus = apply_evolution(minus, plus, phase, angle)
    p_plus = sum(abs(z) ** 2 for z in out_plus)
    p_minus = sum(abs(z) ** 2 for z in out_minus)
    assert abs(p_plus - math.sin(angle) ** 2) < 1e-12
    assert abs(p_minus - math.cos(angle) ** 2) < 1e-12
    assert abs(p_plus + p_minus - 1.0) < 1e-12


def test_scalar_phase_preserves_all_sector_supports():
    # Apply one common U(1) character to each basis vector and check
    # that the nonzero support remains exactly the same label.
    phase = complex(math.cos(0.9), math.sin(0.9))
    start = 0
    for width in SECTOR_DIMS:
        for label in range(start, start + width):
            state = [0j] * N_Q6
            state[label] = 1.0 + 0.0j
            transformed = [phase * z for z in state]
            support = [i for i, z in enumerate(transformed) if abs(z) > 1e-12]
            assert support == [label]
        start += width

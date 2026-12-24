"""The canonical diagonal quotient from Q6 states to Fano points.

A Q6 state is a pair (x,y) in F_2^3 x F_2^3.  The map
    delta(x,y) = x + y
is a surjective linear map onto F_2^3 with kernel the diagonal
{(x,x): x in F_2^3}.  Thus every quotient element has eight lifts.
The seven nonzero quotient elements are exactly the Fano points.

Equivariance is for the diagonal GL(3,2) action g.(x,y)=(g x,g y),
and for swapping the two factors.  This is NOT a claim of equivariance
under independent GL(3,2) x GL(3,2), nor of preserving the Hamming
adjacency of the 6-cube.
"""
from __future__ import annotations

from itertools import product

Vector = int  # 0..7, binary coordinates (a,b,c) encoded as 4a+2b+c
State = tuple[Vector, Vector]


def q6_states() -> tuple[State, ...]:
    return tuple(product(range(8), repeat=2))


def quotient_map(state: State) -> Vector:
    """The linear quotient map delta(x,y)=x XOR y."""
    x, y = state
    if x not in range(8) or y not in range(8):
        raise ValueError("Q6 coordinates must be encoded by integers 0..7")
    return x ^ y


def fano_point(state: State) -> Vector | None:
    """Return the Fano point of a state, or None on the diagonal kernel."""
    value = quotient_map(state)
    return value if value != 0 else None


def fiber(value: Vector) -> frozenset[State]:
    """All eight Q6 states mapping to a specified quotient vector."""
    if value not in range(8):
        raise ValueError("quotient vector must be encoded by an integer 0..7")
    return frozenset((x, x ^ value) for x in range(8))


def swap_state(state: State) -> State:
    x, y = state
    return y, x


def apply_matrix(rows: tuple[int, int, int], value: Vector) -> Vector:
    """Apply a 3x3 binary matrix; each row is a 3-bit mask."""
    if len(rows) != 3 or any(row not in range(8) for row in rows):
        raise ValueError("matrix must have three binary rows")
    out = 0
    for i, row in enumerate(rows):
        bit = (row & value).bit_count() & 1
        out |= bit << (2 - i)
    return out


def invertible_matrices() -> tuple[tuple[int, int, int], ...]:
    """Enumerate GL(3,2) exactly by testing the images of a basis."""
    matrices = []
    basis = (4, 2, 1)
    for rows in product(range(8), repeat=3):
        images = tuple(apply_matrix(rows, e) for e in basis)
        span = {0}
        for image in images:
            span |= {v ^ image for v in tuple(span)}
        if len(span) == 8:
            matrices.append(rows)
    return tuple(matrices)


def diagonal_action(rows: tuple[int, int, int], state: State) -> State:
    x, y = state
    return apply_matrix(rows, x), apply_matrix(rows, y)


def audit_q6_fano_quotient() -> dict[str, int | bool]:
    states = q6_states()
    matrices = invertible_matrices()
    fibers = tuple(fiber(v) for v in range(8))
    return {
        "q6_state_count": len(states),
        "quotient_dimension": 3,
        "quotient_fiber_count": len(fibers),
        "each_fiber_has_eight_states": all(len(f) == 8 for f in fibers),
        "fibers_partition_q6": set().union(*fibers) == set(states)
            and sum(len(f) for f in fibers) == len(states),
        "kernel_is_diagonal": fiber(0) == frozenset((x, x) for x in range(8)),
        "kernel_has_identity_and_seven_nonzero_diagonal_states": (
            sum(1 for x, y in fiber(0) if x == 0 and y == 0) == 1
            and sum(1 for x, y in fiber(0) if x != 0 and y != 0) == 7
        ),
        "each_nonzero_fiber_splits_as_one_left_axis_one_right_axis_six_mixed": all(
            sum(1 for x, y in fiber(v) if x != 0 and y == 0) == 1
            and sum(1 for x, y in fiber(v) if x == 0 and y != 0) == 1
            and sum(1 for x, y in fiber(v) if x != 0 and y != 0) == 6
            for v in range(1, 8)
        ),
        "fano_points_are_nonzero_quotient": sum(
            1 for v in range(8) if v != 0
        ),
        "nonkernel_states_count": sum(
            1 for state in states if fano_point(state) is not None
        ),
        "gl32_order": len(matrices),
        "diagonal_gl_equivariance": all(
            quotient_map(diagonal_action(g, state))
            == apply_matrix(g, quotient_map(state))
            for g in matrices for state in states
        ),
        "factor_swap_invariance": all(
            quotient_map(swap_state(state)) == quotient_map(state)
            for state in states
        ),
    }


if __name__ == "__main__":
    for key, value in audit_q6_fano_quotient().items():
        print(f"{key}: {value}")

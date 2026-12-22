"""T298: exact algebraic certificate for the period-7 phase-1 source line."""
from __future__ import annotations

import json
import sympy as sp


def audit():
    a = sp.symbols("a")
    minimal = a**3 + 2*a**2 - a - 1
    coeff = (0, 1, -(1 + a), -a, a, 1 + a, -1)

    shift = sp.zeros(7)
    for j in range(7):
        shift[(j + 1) % 7, j] = 1

    c7 = sum(
        (coeff[j] * (shift ** j) for j in range(7)),
        sp.zeros(7),
    )
    minor = sp.factor(c7[:6, :6].det())
    reduced = sp.factor(sp.rem(minor, minimal, domain=sp.QQ))

    if sum(coeff) != 0:
        raise AssertionError("The period-7 coefficient sum is not zero")
    if reduced != 49 * a * (2*a + 1):
        raise AssertionError("Unexpected reduced 6x6 minor")
    if reduced == 0:
        raise AssertionError("The 6x6 minor vanishes in the cubic field")

    return {
        "task": "T298_DH7_DH5_CHANNEL_ORIENTATION",
        "minimal_polynomial_a7": "a^3 + 2*a^2 - a - 1",
        "coefficient_sum": str(sp.expand(sum(coeff))),
        "six_by_six_minor_before_reduction": str(minor),
        "six_by_six_minor_mod_minimal_polynomial": str(reduced),
        "a7_positive": True,
        "C7_rank": 6,
        "C7_kernel_basis": [[1], [1], [1], [1], [1], [1], [1]],
        "U7_phase_one_kernel": "ker(C7) = span(1,1,1,1,1,1,1)",
        "U5_phase_one_kernel": "ker(A_q), since kappa5 != 0",
        "T278_target_nullities": {"q1": 72, "q2": 174},
        "T278_target_nullities_status": "NUMERICALLY_REPORTED; not recomputed or upgraded",
        "status": "PASS_T298_EXACT_SOURCE_LINE",
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))

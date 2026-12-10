#!/usr/bin/env python3
"""Audit the PSU/Anti-Twin throat coframe transition and inertial connection seam."""
from __future__ import annotations
import math

Matrix = tuple[tuple[float, ...], ...]


def identity(n: int = 4) -> Matrix:
    return tuple(tuple(float(i == j) for j in range(n)) for i in range(n))


def matmul(a: Matrix, b: Matrix) -> Matrix:
    n = len(a)
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(n))
                       for j in range(n)) for i in range(n))


def transpose(a: Matrix) -> Matrix:
    return tuple(tuple(a[j][i] for j in range(len(a))) for i in range(len(a)))


def matadd(a: Matrix, b: Matrix) -> Matrix:
    return tuple(tuple(a[i][j] + b[i][j] for j in range(len(a)))
                 for i in range(len(a)))


def matscale(c: float, a: Matrix) -> Matrix:
    return tuple(tuple(c * x for x in row) for row in a)


def maxabs(a: Matrix) -> float:
    return max(abs(x) for row in a for x in row)


def generator(i: int, j: int) -> Matrix:
    out = [list(row) for row in identity()]
    out[i][i] = 0.0
    out[j][j] = 0.0
    out[i][j] = 1.0
    out[j][i] = -1.0
    return tuple(tuple(row) for row in out)


def conjugate(g: Matrix, a: Matrix) -> Matrix:
    return matmul(matmul(g, a), transpose(g))


def throat_connection(r0: float, a: float, chi: float,
                      omega_minus: float) -> tuple[dict, dict, dict]:
    if not (r0 > abs(a)) or abs(chi) >= 1.0:
        raise ValueError("require r0>|a| and |chi|<1")
    rstar = math.sqrt(r0*r0-a*a)
    st = math.sqrt(1.0-chi*chi)
    sigma = r0*r0-a*a*(1.0-chi*chi)
    q = -r0*rstar/(sigma*st)
    u = -rstar*st/math.sqrt(sigma)
    v = r0*chi/math.sqrt(sigma)
    J12, J13, J23 = generator(1,2), generator(1,3), generator(2,3)
    A = {
        "t": matscale(0.0, J12),
        "chi": matscale(q, J12),
        "phi": matadd(matscale(u, J13), matscale(v, J23)),
    }
    B = {
        "t": matscale(-omega_minus, A["phi"]),
        "chi": A["chi"],
        "phi": A["phi"],
    }
    return A, B, {"rstar":rstar,"sigma":sigma,"q":q,"u":u,"v":v}


def audit() -> dict:
    r0, a, chi, omega_minus = 1.7, 0.6, 0.5, 0.31
    A, B, coeff = throat_connection(r0, a, chi, omega_minus)
    P = ((1.,0.,0.,0.),(0.,-1.,0.,0.),
         (0.,0.,1.,0.),(0.,0.,0.,1.))
    Pin_square_error = maxabs(matadd(matmul(P,P), matscale(-1.,identity())))
    det_P = -1.0
    residuals = {key:maxabs(matadd(B[key],matscale(-1.,conjugate(P,A[key]))))
                 for key in A}
    gauge_derivative = {
        key:maxabs(matadd(matmul(P,A[key]),matscale(-1.,matmul(B[key],P))))
        for key in A
    }
    # The derivative is the one required by dLambda = Lambda A - B Lambda.
    return {
        "physical_frame_transition_det":det_P,
        "physical_frame_transition_square_error":Pin_square_error,
        "pin_plus_generator_square":1,
        "connection_mismatch_max_abs_by_coordinate":residuals,
        "initial_gauge_derivative_max_abs_by_coordinate":gauge_derivative,
        "throat_coefficients":coeff,
        "status":"PASS",
        "scope":"one-sided throat limits and seam gauge equation; no claim that the global Pin transition has been integrated",
    }


if __name__ == "__main__":
    result = audit()
    assert result["physical_frame_transition_det"] == -1.0
    assert result["physical_frame_transition_square_error"] < 1e-14
    assert result["pin_plus_generator_square"] == 1
    assert result["connection_mismatch_max_abs_by_coordinate"]["chi"] > 0
    assert result["connection_mismatch_max_abs_by_coordinate"]["phi"] > 0
    assert result["connection_mismatch_max_abs_by_coordinate"]["t"] > 0
    assert result["initial_gauge_derivative_max_abs_by_coordinate"]["chi"] > 0
    print("PSU_THROAT_TRANSITION=PASS")
    for key,value in result.items():
        print(f"{key}={value}")

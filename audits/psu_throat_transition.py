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
    out = [[0.0 for _ in range(4)] for _ in range(4)]
    out[i][j] = 1.0
    out[j][i] = -1.0
    return tuple(tuple(row) for row in out)


def conjugate(g: Matrix, a: Matrix) -> Matrix:
    return matmul(matmul(g, a), transpose(g))


def clifford_product(a: dict[int, float], b: dict[int, float]) -> dict[int, float]:
    """Multiply Clifford monomials; signature is (-,+,+,+)."""
    metric = (-1.0, 1.0, 1.0, 1.0)
    out: dict[int, float] = {}
    for ma, ca in a.items():
        for mb, cb in b.items():
            swaps = sum(1 for i in range(4) if ma & (1 << i)
                        for j in range(4) if mb & (1 << j) and i > j)
            common = ma & mb
            factor = (-1.0) ** swaps
            for i in range(4):
                if common & (1 << i):
                    factor *= metric[i]
            mask = ma ^ mb
            out[mask] = out.get(mask, 0.0) + ca * cb * factor
    return {k:v for k,v in out.items() if abs(v) > 1e-14}


def pin_reflection_images() -> tuple[dict[int, float], dict[int, float]]:
    """Return p^2 and the twisted-adjoint images of the four gamma vectors."""
    p = {1 << 1: 1.0}  # p = gamma^1, p^{-1}=p in (-+++)
    p2 = clifford_product(p, p)
    images = {}
    for i in range(4):
        gamma_i = {1 << i: 1.0}
        image = clifford_product(clifford_product(p, gamma_i), p)
        images[i] = {k:-v for k,v in image.items()}
    return p2, images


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


def rotation_exponential(generator_matrix: Matrix, angle: float) -> Matrix:
    """exp(angle*J) when J^3=-J (a unit spatial rotation generator)."""
    square = matmul(generator_matrix, generator_matrix)
    return matadd(
        matadd(identity(), matscale(math.sin(angle), generator_matrix)),
        matscale(1.0-math.cos(angle), square),
    )


def seam_transition(r0: float, a: float, omega_minus: float,
                    t: float, chi: float, phi: float) -> Matrix:
    """Closed-form local throat transition Lambda=U_- P U_+^{-1}."""
    A, _, coeff = throat_connection(r0, a, chi, omega_minus)
    rstar = coeff["rstar"]
    alpha = math.atan(r0*chi/(rstar*math.sqrt(1.0-chi*chi)))
    J12, J13, J23 = generator(1,2), generator(1,3), generator(2,3)
    Aphi = A["phi"]
    Uchi = rotation_exponential(J12, alpha)
    Uphi = rotation_exponential(Aphi, -phi)
    U = matmul(Uphi, Uchi)
    P = ((1.,0.,0.,0.),(0.,-1.,0.,0.),
         (0.,0.,1.,0.),(0.,0.,0.,1.))
    Ut = rotation_exponential(Aphi, omega_minus*t)
    return matmul(matmul(matmul(Ut, U), P), transpose(U))


def transition_differential_residuals(r0: float, a: float,
                                      omega_minus: float, t: float,
                                      chi: float, phi: float,
                                      h: float = 1e-6) -> dict[str, float]:
    """Central-difference check of dLambda = Lambda A - B Lambda."""
    A, B, _ = throat_connection(r0, a, chi, omega_minus)
    base = [t, chi, phi]
    names = ("t", "chi", "phi")
    residuals = {}
    for axis, name in enumerate(names):
        plus, minus = base.copy(), base.copy()
        plus[axis] += h
        minus[axis] -= h
        lp = seam_transition(r0, a, omega_minus, *plus)
        lm = seam_transition(r0, a, omega_minus, *minus)
        derivative = matscale(1.0/(2.0*h), matadd(lp, matscale(-1.0, lm)))
        lam = seam_transition(r0, a, omega_minus, t, chi, phi)
        rhs = matadd(matmul(lam, A[name]), matscale(-1.0, matmul(B[name], lam)))
        residuals[name] = maxabs(matadd(derivative, matscale(-1.0, rhs)))
    return residuals


def audit() -> dict:
    r0, a, chi, omega_minus = 1.7, 0.6, 0.5, 0.31
    A, B, coeff = throat_connection(r0, a, chi, omega_minus)
    P = ((1.,0.,0.,0.),(0.,-1.,0.,0.),
         (0.,0.,1.,0.),(0.,0.,0.,1.))
    Pin_square_error = maxabs(matadd(matmul(P,P), matscale(-1.,identity())))
    det_P = P[0][0] * P[1][1] * P[2][2] * P[3][3]
    pin_square, pin_images = pin_reflection_images()
    pin_square_scalar = pin_square.get(0, 0.0)
    pin_vector_image_errors = {
        i: max(abs(pin_images[i].get(1 << j, 0.0) - ( -1.0 if i == 1 and j == i else 1.0 if i != 1 and j == i else 0.0))
               for j in range(4))
        for i in range(4)
    }
    residuals = {key:maxabs(matadd(B[key],matscale(-1.,conjugate(P,A[key]))))
                 for key in A}
    transition_residuals = transition_differential_residuals(
        r0, a, omega_minus, t=0.4, chi=chi, phi=0.7
    )
    gauge_derivative = {
        key:maxabs(matadd(matmul(P,A[key]),matscale(-1.,matmul(B[key],P))))
        for key in A
    }
    # The derivative is the one required by dLambda = Lambda A - B Lambda.
    return {
        "physical_frame_transition_det":det_P,
        "physical_frame_transition_square_error":Pin_square_error,
        "pin_plus_generator_square":pin_square_scalar,
        "pin_twisted_adjoint_vector_image_errors":pin_vector_image_errors,
        "connection_mismatch_max_abs_by_coordinate":residuals,
        "initial_gauge_derivative_max_abs_by_coordinate":gauge_derivative,
        "closed_form_transition_differential_residuals":transition_residuals,
        "throat_coefficients":coeff,
        "status":"PASS",
        "scope":"one-sided throat limits and seam gauge equation; no claim that the global Pin transition has been integrated",
    }


if __name__ == "__main__":
    result = audit()
    assert result["physical_frame_transition_det"] == -1.0
    assert result["physical_frame_transition_square_error"] < 1e-14
    assert result["pin_plus_generator_square"] == 1
    assert max(result["pin_twisted_adjoint_vector_image_errors"].values()) < 1e-14
    assert result["connection_mismatch_max_abs_by_coordinate"]["chi"] > 0
    assert result["connection_mismatch_max_abs_by_coordinate"]["phi"] > 0
    assert result["connection_mismatch_max_abs_by_coordinate"]["t"] > 0
    assert result["initial_gauge_derivative_max_abs_by_coordinate"]["chi"] > 0
    assert max(result["closed_form_transition_differential_residuals"].values()) < 1e-8
    print("PSU_THROAT_TRANSITION=PASS")
    for key,value in result.items():
        print(f"{key}={value}")

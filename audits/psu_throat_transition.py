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




def angular_chart_gauge(hemisphere: str, phi: float) -> Matrix:
    """Regularizing SO(3) gauge: h_N=exp(phi J23), h_S=exp(-phi J23)."""
    if hemisphere not in ("north", "south"):
        raise ValueError("hemisphere must be 'north' or 'south'")
    sign = 1.0 if hemisphere == "north" else -1.0
    return rotation_exponential(generator(2, 3), sign * phi)


def regularized_transport(r0: float, a: float, hemisphere: str,
                          chi: float, phi: float) -> Matrix:
    """Parallel frame regular in the selected polar chart."""
    A, _, coeff = throat_connection(r0, a, chi, 0.0)
    alpha = math.atan(r0*chi/(coeff["rstar"]*math.sqrt(1.0-chi*chi)))
    U = matmul(rotation_exponential(A["phi"], -phi),
               rotation_exponential(generator(1, 2), alpha))
    return matmul(angular_chart_gauge(hemisphere, phi), U)


def angular_overlap_transition(phi: float) -> Matrix:
    """North-to-south SO(3) transition h_N h_S^{-1}=exp(2 phi J23)."""
    return rotation_exponential(generator(2, 3), 2.0 * phi)


def spin_rotation(phi: float, sign: float = 1.0) -> dict[int, float]:
    """Spin lift exp(sign*phi*gamma23/2), with gamma23^2=-1."""
    mask23 = (1 << 2) | (1 << 3)
    return {0: math.cos(phi/2.0), mask23: sign*math.sin(phi/2.0)}


def regularized_spin_transport(r0: float, a: float, hemisphere: str,
                                chi: float, phi: float) -> dict[int, float]:
    """Spin lift of the regularized polar parallel frame."""
    A, _, coeff = throat_connection(r0, a, chi, 0.0)
    u, v = coeff["u"], coeff["v"]
    alpha = math.atan(r0*chi/(coeff["rstar"]*math.sqrt(1.0-chi*chi)))
    mask12, mask13, mask23 = 6, 10, 12
    Uphi = {
        0: math.cos(phi/2.0),
        mask13: -u*math.sin(phi/2.0),
        mask23: -v*math.sin(phi/2.0),
    }
    Uchi = {0: math.cos(alpha/2.0), mask12: math.sin(alpha/2.0)}
    U = clifford_product(Uphi, Uchi)
    h = spin_rotation(phi, +1.0 if hemisphere == "north" else -1.0)
    return clifford_product(h, U)


def pin_seam_spin_lift(r0: float, a: float, omega_minus: float,
                        t: float, chi: float, phi: float) -> dict[int, float]:
    """Clifford-algebra Pin lift of the local seam transition."""
    _, _, coeff = throat_connection(r0, a, chi, omega_minus)
    u, v = coeff["u"], coeff["v"]
    alpha = math.atan(r0*chi/(coeff["rstar"]*math.sqrt(1.0-chi*chi)))
    mask12, mask13, mask23 = 6, 10, 12
    b = {mask13: u, mask23: v}
    time = {0: math.cos(omega_minus*t/2.0),
            mask13: math.sin(omega_minus*t/2.0)*u,
            mask23: math.sin(omega_minus*t/2.0)*v}
    uphi = {0: math.cos(phi/2.0),
            mask13: -math.sin(phi/2.0)*u,
            mask23: -math.sin(phi/2.0)*v}
    uchi = {0: math.cos(alpha/2.0), mask12: math.sin(alpha/2.0)}
    uphi_inv = {0: math.cos(phi/2.0),
                mask13: math.sin(phi/2.0)*u,
                mask23: math.sin(phi/2.0)*v}
    uchi_inv = {0: math.cos(alpha/2.0), mask12: -math.sin(alpha/2.0)}
    U = clifford_product(uphi, uchi)
    U_inv = clifford_product(uchi_inv, uphi_inv)
    gamma1 = {1 << 1: 1.0}
    return clifford_product(clifford_product(clifford_product(time, U),
                                             gamma1), U_inv)


def chart_pin_seam_lift(r0: float, a: float, omega_minus: float,
                        hemisphere: str, t: float, chi: float,
                        phi: float) -> dict[int, float]:
    h = spin_rotation(phi, +1.0 if hemisphere == "north" else -1.0)
    h_inv = spin_rotation(phi, -1.0 if hemisphere == "north" else +1.0)
    lam = pin_seam_spin_lift(r0, a, omega_minus, t, chi, phi)
    return clifford_product(clifford_product(h, lam), h_inv)


def spin_overlap_transition(phi: float) -> dict[int, float]:
    """Closed Spin lift exp(phi*gamma23) of the 2phi overlap rotation."""
    mask23 = (1 << 2) | (1 << 3)
    return {0: math.cos(phi), mask23: math.sin(phi)}


def clifford_difference_norm(a: dict[int, float],
                             b: dict[int, float]) -> float:
    return max((abs(a.get(k, 0.0)-b.get(k, 0.0))
                for k in set(a) | set(b)), default=0.0)


def regularized_connection_cartesian(r0: float, a: float, hemisphere: str,
                                     rho: float, phi: float) -> tuple[Matrix, Matrix]:
    """Connection coefficients in local Cartesian polar coordinates.

    rho=theta in the north chart and rho=pi-theta in the south chart.
    The returned pair is (A_x,A_y); finite pole limits certify removal of
    the polar-frame singularity.
    """
    if rho <= 0.0 or rho >= math.pi/2:
        raise ValueError("rho must lie in (0, pi/2) inside the selected chart")
    theta = rho if hemisphere == "north" else math.pi-rho
    chi = math.cos(theta)
    A, _, coeff = throat_connection(r0, a, chi, 0.0)
    q = coeff["q"]
    A_theta = matscale(-math.sin(theta)*q, generator(1, 2))
    h = angular_chart_gauge(hemisphere, phi)
    A_theta_h = conjugate(h, A_theta)
    sign = 1.0 if hemisphere == "north" else -1.0
    A_phi_h = matadd(conjugate(h, A["phi"]),
                     matscale(-sign, generator(2, 3)))
    A_rho = A_theta_h if hemisphere == "north" else matscale(-1.0, A_theta_h)
    A_x = matadd(matscale(math.cos(phi), A_rho),
                 matscale(-math.sin(phi)/rho, A_phi_h))
    A_y = matadd(matscale(math.sin(phi), A_rho),
                 matscale(math.cos(phi)/rho, A_phi_h))
    return A_x, A_y


def global_patching_audit() -> dict:
    r0, a, omega_minus = 1.7, 0.6, 0.31
    eps = 1e-5
    phis = (0.0, 0.7, 1.9, 2.8)
    pole_connection_errors = {}
    pole_transport_errors = {}
    pole_spin_transport_errors = {}
    for hemisphere in ("north", "south"):
        connection_values = [
            regularized_connection_cartesian(r0, a, hemisphere, eps, phi)
            for phi in phis
        ]
        pole_connection_errors[hemisphere] = max(
            max(maxabs(matadd(connection_values[i][j],
                               matscale(-1.0, connection_values[0][j])))
                for j in range(2))
            for i in range(1, len(phis))
        )
        rho = eps
        chi = math.cos(rho if hemisphere == "north" else math.pi-rho)
        transports = [regularized_transport(r0, a, hemisphere, chi, phi)
                      for phi in phis]
        pole_transport_errors[hemisphere] = max(
            maxabs(matadd(transports[i], matscale(-1.0, transports[0])))
            for i in range(1, len(phis))
        )
        spin_transports = [
            regularized_spin_transport(r0, a, hemisphere, chi, phi)
            for phi in phis
        ]
        pole_spin_transport_errors[hemisphere] = max(
            clifford_difference_norm(spin_transports[i], spin_transports[0])
            for i in range(1, len(phis))
        )

    overlap_errors = {}
    pin_overlap_errors = {}
    for phi in phis:
        chi = 0.37
        lam = seam_transition(r0, a, omega_minus, 0.4, chi, phi)
        h_n = angular_chart_gauge("north", phi)
        h_s = angular_chart_gauge("south", phi)
        lam_n = conjugate(h_n, lam)
        lam_s = conjugate(h_s, lam)
        g_ns = angular_overlap_transition(phi)
        overlap_errors[str(phi)] = maxabs(matadd(
            lam_n, matscale(-1.0, conjugate(g_ns, lam_s))
        ))
        pin_n = chart_pin_seam_lift(r0, a, omega_minus, "north", 0.4, chi, phi)
        pin_s = chart_pin_seam_lift(r0, a, omega_minus, "south", 0.4, chi, phi)
        g_spin = spin_overlap_transition(phi)
        g_spin_inv = {0: g_spin[0], (1 << 2) | (1 << 3): -g_spin[(1 << 2) | (1 << 3)]}
        pin_s_in_n = clifford_product(clifford_product(g_spin, pin_s), g_spin_inv)
        pin_overlap_errors[str(phi)] = clifford_difference_norm(pin_n, pin_s_in_n)

    g0 = angular_overlap_transition(0.0)
    g2pi = angular_overlap_transition(2.0*math.pi)
    spin_n_2pi = spin_rotation(2.0*math.pi, +1.0)
    spin_s_2pi = spin_rotation(2.0*math.pi, -1.0)
    spin_g_2pi = spin_overlap_transition(2.0*math.pi)
    monodromy_phi = 0.41
    chi_mono = 0.37
    seam_pin = pin_seam_spin_lift(r0, a, omega_minus, 0.4, chi_mono, monodromy_phi)
    seam_pin_2pi = pin_seam_spin_lift(r0, a, omega_minus, 0.4, chi_mono, monodromy_phi+2.0*math.pi)
    north_spin_2pi_error = clifford_difference_norm(
        regularized_spin_transport(r0, a, "north", math.cos(eps), monodromy_phi),
        regularized_spin_transport(r0, a, "north", math.cos(eps), monodromy_phi+2.0*math.pi))
    south_spin_2pi_error = clifford_difference_norm(
        regularized_spin_transport(r0, a, "south", -math.cos(eps), monodromy_phi),
        regularized_spin_transport(r0, a, "south", -math.cos(eps), monodromy_phi+2.0*math.pi))
    identity_clifford = {0: 1.0}
    minus_identity_clifford = {0: -1.0}
    gamma1 = {1 << 1: 1.0}
    spin_g = spin_overlap_transition(0.73)
    spin_g_inverse = {0: spin_g[0], (1 << 2) | (1 << 3): -spin_g[(1 << 2) | (1 << 3)]}
    commutator = clifford_product(clifford_product(spin_g, gamma1),
                                  clifford_product(spin_g_inverse, gamma1))
    return {
        "north_pole_cartesian_connection_phi_dependence": pole_connection_errors["north"],
        "south_pole_cartesian_connection_phi_dependence": pole_connection_errors["south"],
        "north_pole_regularized_transport_phi_dependence": pole_transport_errors["north"],
        "south_pole_regularized_transport_phi_dependence": pole_transport_errors["south"],
        "north_pole_regularized_spin_transport_phi_dependence": pole_spin_transport_errors["north"],
        "south_pole_regularized_spin_transport_phi_dependence": pole_spin_transport_errors["south"],
        "seam_transition_overlap_cocycle_errors": overlap_errors,
        "Pin_seam_overlap_cocycle_errors": pin_overlap_errors,
        "Pin_seam_lift_2pi_periodicity_error": clifford_difference_norm(seam_pin, seam_pin_2pi),
        "north_regularized_Spin_2pi_periodicity_error": north_spin_2pi_error,
        "south_regularized_Spin_2pi_periodicity_error": south_spin_2pi_error,
        "SO3_overlap_identity_at_2pi_error": maxabs(matadd(g2pi, matscale(-1.0, identity()))),
        "Spin_N_chart_2pi_is_minus_identity_error": clifford_difference_norm(spin_n_2pi, minus_identity_clifford),
        "Spin_S_chart_2pi_is_minus_identity_error": clifford_difference_norm(spin_s_2pi, minus_identity_clifford),
        "Spin_overlap_2pi_is_plus_identity_error": clifford_difference_norm(spin_g_2pi, identity_clifford),
        "Pin_reflection_overlap_commutator_error": clifford_difference_norm(commutator, identity_clifford),
        "status": "PASS",
        "scope": "two regular polar charts, their overlap cocycle, and Spin/Pin monodromy; no global single-chart tetrad claim",
    }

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
        "global_angular_patching":global_patching_audit(),
        "throat_coefficients":coeff,
        "status":"PASS",
        "scope":"two-patch angular atlas and single-valued Pin overlap lift; global single tetrad through the throat and interface dynamics remain open",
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
    patching = result["global_angular_patching"]
    assert patching["north_pole_cartesian_connection_phi_dependence"] < 1e-4
    assert patching["south_pole_cartesian_connection_phi_dependence"] < 1e-4
    assert patching["north_pole_regularized_transport_phi_dependence"] < 1e-4
    assert patching["south_pole_regularized_transport_phi_dependence"] < 1e-4
    assert patching["north_pole_regularized_spin_transport_phi_dependence"] < 1e-4
    assert patching["south_pole_regularized_spin_transport_phi_dependence"] < 1e-4
    assert max(patching["seam_transition_overlap_cocycle_errors"].values()) < 1e-12
    assert max(patching["Pin_seam_overlap_cocycle_errors"].values()) < 1e-12
    assert patching["Pin_seam_lift_2pi_periodicity_error"] < 1e-12
    assert patching["north_regularized_Spin_2pi_periodicity_error"] < 1e-12
    assert patching["south_regularized_Spin_2pi_periodicity_error"] < 1e-12
    assert patching["SO3_overlap_identity_at_2pi_error"] < 1e-12
    assert patching["Spin_N_chart_2pi_is_minus_identity_error"] < 1e-12
    assert patching["Spin_S_chart_2pi_is_minus_identity_error"] < 1e-12
    assert patching["Spin_overlap_2pi_is_plus_identity_error"] < 1e-12
    assert patching["Pin_reflection_overlap_commutator_error"] < 1e-12
    print("PSU_THROAT_TRANSITION=PASS")
    for key,value in result.items():
        print(f"{key}={value}")

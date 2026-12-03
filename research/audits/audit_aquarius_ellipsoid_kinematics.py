"""Symbolic audit of the Aquarius ellipsoidal interior velocity field.

This verifies algebraic identities for the supplied bulk field only.
It does not solve the no-slip Navier–Stokes boundary-value problem.
Requires SymPy.
"""
import sympy as sp

x, y, z, U, omega, R, H, mu, rho = sp.symbols(
    "x y z U omega R H mu rho", positive=True, real=True
)

v = sp.Matrix([
    U*x*z/H**2 - U*omega*y/H,
    U*y*z/H**2 + U*omega*x/H,
    U*(1 - 2*(x**2 + y**2)/R**2 - z**2/H**2),
])
coords = sp.Matrix([x, y, z])
grad_v = v.jacobian(coords)
D = sp.simplify((grad_v + grad_v.T) / 2)
div_v = sp.simplify(sp.trace(grad_v))

D_expected = sp.Matrix([
    [U*z/H**2, 0, U*x*(1/(2*H**2) - 2/R**2)],
    [0, U*z/H**2, U*y*(1/(2*H**2) - 2/R**2)],
    [U*x*(1/(2*H**2) - 2/R**2),
     U*y*(1/(2*H**2) - 2/R**2), -2*U*z/H**2],
])

Phi = sp.factor(2*mu*sum(D[i, j]**2 for i in range(3) for j in range(3)))
Phi_expected = mu*U**2/(H**4*R**4) * (
    12*R**4*z**2 + (4*H**2 - R**2)**2*(x**2 + y**2)
)

# Ellipsoid moments, V = 4*pi*R^2*H/3.
V = 4*sp.pi*R**2*H/3
I_x2 = V*R**2/5
I_z2 = V*H**2/5
I_x2z2 = V*R**2*H**2/35
I_x2y2 = V*R**4/35
I_x4 = 3*V*R**4/35
I_z4 = 3*V*H**4/35

poly_phi = sp.Poly(Phi, x, y, z)
phi_integral = sp.factor(
    poly_phi.coeff_monomial(x**2)*I_x2
    + poly_phi.coeff_monomial(y**2)*I_x2
    + poly_phi.coeff_monomial(z**2)*I_z2
)
phi_integral_expected = (
    8*sp.pi*mu*U**2*R/(15*(H/R)**3)
    * (16*(H/R)**4 - 2*(H/R)**2 + 1)
)

# Integrate |v|^2 using exact second/fourth moments of a uniform ellipsoid.
r2 = x**2 + y**2
meridional_sq = U**2 * (
    r2*z**2/H**4 + (1 - 2*r2/R**2 - z**2/H**2)**2
)
swirl_sq = U**2*omega**2*r2/H**2

# Integral of r^2 z^2 and r^4.
I_r2z2 = 2*I_x2z2
I_r2 = 2*I_x2
I_r4 = 2*I_x4 + 2*I_x2y2
I_z4 = I_z4

# Expand the meridional square and replace each monomial by its ellipsoid moment.
mer_poly = sp.Poly(sp.expand(meridional_sq/U**2), x, y, z)
integral_mer = sp.factor(
    mer_poly.coeff_monomial(1)*V
    + mer_poly.coeff_monomial(x**2)*I_x2
    + mer_poly.coeff_monomial(y**2)*I_x2
    + mer_poly.coeff_monomial(z**2)*I_z2
    + mer_poly.coeff_monomial(x**4)*I_x4
    + mer_poly.coeff_monomial(y**4)*I_x4
    + mer_poly.coeff_monomial(x**2*y**2)*I_x2y2
    + mer_poly.coeff_monomial(x**2*z**2)*I_x2z2
    + mer_poly.coeff_monomial(y**2*z**2)*I_x2z2
    + mer_poly.coeff_monomial(z**4)*I_z4
)
integral_swirl = sp.factor(omega**2/H**2 * I_r2)
Ek_mer = sp.factor(rho*U**2*integral_mer/2)
Ek_swirl = sp.factor(rho*U**2*integral_swirl/2)

eta = H/R
Ek_mer_expected = 4*sp.pi*rho*R**3*U**2*(4*eta**2 + 1)/(105*eta)
Ek_swirl_expected = 4*sp.pi*rho*R**3*U**2*omega**2/(15*eta)

# The ellipsoid boundary is F=0. The normal velocity is proportional to F.
F = x**2/R**2 + y**2/R**2 + z**2/H**2 - 1
normal_dot_gradF = sp.factor(v.dot(sp.Matrix([sp.diff(F, q) for q in (x, y, z)])))
normal_dot_expected = sp.factor(-2*U*z/H**2 * F)

# Split the velocity into meridional and rigid azimuthal parts.
v_swirl = sp.Matrix([-U*omega*y/H, U*omega*x/H, 0])
D_swirl = sp.simplify((v_swirl.jacobian(coords) + v_swirl.jacobian(coords).T)/2)


def audit():
    checks = {
        "divergence_zero": sp.simplify(div_v) == 0,
        "strain_tensor_matches": all(sp.simplify(D[i, j] - D_expected[i, j]) == 0
                                     for i in range(3) for j in range(3)),
        "swirl_strain_zero": all(sp.simplify(D_swirl[i, j]) == 0
                                 for i in range(3) for j in range(3)),
        "local_dissipation_matches": sp.simplify(Phi - Phi_expected) == 0,
        "bulk_dissipation_integral_matches": sp.simplify(
            phi_integral - phi_integral_expected
        ) == 0,
        "meridional_kinetic_energy_matches": sp.simplify(
            Ek_mer - Ek_mer_expected
        ) == 0,
        "swirl_kinetic_energy_matches": sp.simplify(
            Ek_swirl - Ek_swirl_expected
        ) == 0,
        "no_penetration_on_ellipsoid": sp.simplify(
            normal_dot_gradF - normal_dot_expected
        ) == 0,
    }
    if not all(checks.values()):
        raise AssertionError(checks)
    return {
        **checks,
        "divergence": div_v,
        "strain_tensor": D,
        "local_dissipation": Phi,
        "bulk_dissipation": sp.factor(phi_integral),
        "kinetic_energy_meridional": Ek_mer,
        "kinetic_energy_swirl": Ek_swirl,
        "normal_velocity_factor": normal_dot_gradF,
        "scope": "exact symbolic audit of the interior field; no no-slip solution or spin-down simulation",
    }


if __name__ == "__main__":
    for key, value in audit().items():
        print(f"{key}: {value}")

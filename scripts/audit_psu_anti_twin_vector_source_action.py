"""Exact inverse reconstruction of the ultrastatic T2 source from matter fields.

The action contains a canonical radial scalar and two wrong-sign U(1) fields.
It is an exact effective source model, not a claim about microscopic PSU matter.
"""
import sympy as sp


def audit():
    l, r0, R, kappa, c1, c2 = sp.symbols(
        "l r0 R kappa c1 c2", real=True, positive=True
    )
    r = sp.sqrt(r0**2 + l**2)
    H1, H2 = c1*r, c2*(R+r)
    a, b = l/r**2, l/(r*(R+r))

    # Canonical scalar profile, expressed through the geometric radius r.
    phi = 2*sp.sqrt(2/kappa)*sp.asinh(sp.sqrt(r/R))
    phi_prime = sp.sqrt(2/kappa)*l/(r**sp.Rational(3, 2)*sp.sqrt(R+r))
    X = sp.simplify(phi_prime**2)
    V = -(R*r0**2 + 2*r**3)/(2*kappa*r**4*(R+r))

    # Positive gauge kinetic functions; the action uses +f F^2/4,
    # i.e. the opposite sign to healthy Maxwell theory in (-,+,+,+).
    f_x = kappa*r**4/(c2**2*(R+r)*(R*r0**2+r**3))
    f_y = kappa*(R+r)/(c1**2*r)
    F_lx = c1*c2*(R*r0**2+r**3)/(kappa*r**3)
    F_ly = c1*c2/kappa
    F2_x = sp.simplify(2*F_lx**2/H1**2)
    F2_y = sp.simplify(2*F_ly**2/H2**2)
    q_x = sp.simplify(f_x*F_lx**2/(2*H1**2))
    q_y = sp.simplify(f_y*F_ly**2/(2*H2**2))

    # Maxwell first integrals: f_x H2/H1 F_lx = 1 and
    # f_y H1/H2 F_ly = 1.
    maxwell_x = sp.simplify(f_x*H2/H1*F_lx - 1)
    maxwell_y = sp.simplify(f_y*H1/H2*F_ly - 1)

    # Orthonormal stress components: scalar plus two phantom magnetic
    # fluxes F_lx and F_ly, whose magnetic axes are the other torus axes.
    rho = X/2 + V - q_x - q_y
    p_l = X/2 - V - q_x - q_y
    p_x = -X/2 - V - q_x + q_y
    p_y = -X/2 - V + q_x - q_y

    target = (
        -(r0**2/r**4 + 1/(r*(R+r)))/kappa,
        l**2/(kappa*r**3*(R+r)),
        r0**2/(kappa*r**3*(R+r)),
        r0**2/(kappa*r**4),
    )
    stress_residuals = tuple(
        sp.simplify(g-t) for g, t in zip((rho,p_l,p_x,p_y), target)
    )

    # Scalar Euler-Lagrange equation. Use r as the independent variable
    # for d/dphi, and l for the covariant radial d'Alembertian.
    rr = sp.symbols("r", positive=True)
    V_r = -(R*r0**2+2*rr**3)/(2*kappa*rr**4*(R+rr))
    fx_r = kappa*rr**4/(c2**2*(R+rr)*(R*r0**2+rr**3))
    fy_r = kappa*(R+rr)/(c1**2*rr)
    dphi_dr = sp.sqrt(2/kappa)/sp.sqrt(rr*(R+rr))
    V_phi = sp.diff(V_r,rr)/dphi_dr
    fx_phi = sp.diff(fx_r,rr)/dphi_dr
    fy_phi = sp.diff(fy_r,rr)/dphi_dr
    box_phi = sp.diff(phi_prime,l) + (a+b)*phi_prime
    scalar_eom = sp.simplify(
        box_phi - V_phi.subs(rr,r)
        + (fx_phi.subs(rr,r)*F2_x+fy_phi.subs(rr,r)*F2_y)/4
    )

    # The radial conservation law is also checked independently.
    conservation = sp.simplify(
        sp.diff(p_l,l)+a*(p_l-p_x)+b*(p_l-p_y)
    )

    assert maxwell_x == 0 and maxwell_y == 0
    assert stress_residuals == (0,0,0,0)
    assert scalar_eom == 0
    assert conservation == 0
    assert sp.simplify(q_x) > 0 and sp.simplify(q_y) > 0
    assert sp.simplify(f_x) > 0 and sp.simplify(f_y) > 0

    return {
        "dimension": "3+1",
        "matter_action": "int e[-(1/2)(dphi)^2 - V(phi) + (1/4)f_x(phi)F_x^2 + (1/4)f_y(phi)F_y^2]",
        "vector_kinetic_sign": "both are phantom/wrong-sign Maxwell sectors",
        "scalar_profile": "phi=2*sqrt(2/kappa)*asinh(sqrt(r/R))",
        "potential": "V=-(R*r0**2+2*r**3)/(2*kappa*r**4*(R+r))",
        "gauge_couplings": {
            "f_x": "kappa*r**4/(c2**2*(R+r)*(R*r0**2+r**3))",
            "f_y": "kappa*(R+r)/(c1**2*r)",
        },
        "field_strengths": {
            "F_lx": "c1*c2*(R*r0**2+r**3)/(kappa*r**3)",
            "F_ly": "c1*c2/kappa",
        },
        "maxwell_first_integrals_exact": True,
        "scalar_euler_lagrange_exact": True,
        "four_stress_components_exact": True,
        "radial_conservation_exact": True,
        "stress_residuals": [str(x) for x in stress_residuals],
        "status": "EXACT_EFFECTIVE_ACTION_RECONSTRUCTION; PHYSICAL_PSU_IDENTIFICATION_OPEN",
    }


if __name__ == "__main__":
    print(audit())

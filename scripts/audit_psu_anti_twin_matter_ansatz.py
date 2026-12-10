"""No-go audit for a radial exchange-symmetric PSU/Anti-Twin scalar doublet.

The model is deliberately conditional: two scalar fields depend only on l,
have a constant symmetric field-space kinetic matrix, and are minimally
coupled to the metric. It is not asserted to be the microscopic PSU action.
"""
import sympy as sp


def audit():
    l = sp.symbols("l", real=True)
    g, kappa = sp.symbols("g kappa", positive=True)
    kd, ko = sp.symbols("k_d k_o", real=True)
    phi_p = sp.Function("phi_plus")(l)
    phi_m = sp.Function("phi_minus")(l)
    V = sp.Function("V")(phi_p, phi_m)

    Phi = sp.Matrix([phi_p, phi_m])
    dPhi = Phi.diff(l)
    K = sp.Matrix([[kd, ko], [ko, kd]])
    J = sp.Matrix([[0, -1], [1, 0]])
    S = sp.Matrix([[0, 1], [1, 0]])

    # S_m = -int e [1/2 K_AB g^munu D_mu Phi^A D_nu Phi^B + V].
    # Radial gauge A_l=0 and no toroidal scalar/gauge gradients in this
    # restricted radial-doublet ansatz.
    X = sp.simplify((dPhi.T * K * dPhi)[0])
    rho = sp.simplify(X / 2 + V)
    p_l = sp.simplify(X / 2 - V)
    p_x = sp.simplify(-X / 2 - V)
    p_y = p_x

    assert sp.simplify(rho + p_l - X) == 0
    assert sp.simplify(rho + p_x + 2 * V) == 0
    assert sp.simplify(p_x - p_y) == 0

    # Internal current from variation with respect to A_mu.
    j_l = sp.simplify(-g * (dPhi.T * K * J * Phi)[0])

    # Exchange swaps the fields and reverses the internal gauge potential.
    exchange_kinetic = sp.simplify((S * dPhi).T * K * (S * dPhi))[0]
    assert sp.simplify(exchange_kinetic - X) == 0
    assert S * J * S == -J

    eigenvalues = (kd + ko, kd - ko)
    throat_r0, throat_R = sp.symbols("r0 R", positive=True)
    r = sp.symbols("r", positive=True)
    required_px_minus_py = -throat_R * throat_r0**2 / (
        kappa * r**4 * (throat_R + r)
    )
    assert required_px_minus_py < 0
    scalar_px_minus_py = sp.simplify(p_x - p_y)
    assert scalar_px_minus_py == 0

    rho_throat = -(throat_R + 2 * throat_r0) / (
        kappa * throat_r0**2 * (throat_R + throat_r0)
    )
    assert rho_throat < 0

    return {
        "matter_model_status": "CONDITIONAL_RADIAL_DOUBLEt_NOT_PHYSICAL_PSU_ACTION",
        "action": "S_m=-int e*[1/2 K_AB g^munu D_mu Phi^A D_nu Phi^B + V]",
        "exchange_symmetry": "Phi -> S Phi; A_mu -> -A_mu; K=[[k_d,k_o],[k_o,k_d]]; V symmetric",
        "internal_current_radial": str(j_l),
        "stress_components": {
            "rho": str(rho), "p_l": str(p_l),
            "p_x": str(p_x), "p_y": str(p_y),
        },
        "radial_null_contraction": str(X),
        "field_space_eigenvalues": [str(v) for v in eigenvalues],
        "healthy_kinetic_condition": "k_d+k_o>=0 and k_d-k_o>=0",
        "healthy_scalar_nec": "rho+p_l=K_AB*phi_prime^A*phi_prime^B>=0",
        "required_geometry_anisotropy": "-R*r0**2/(kappa*r**4*(R+r)) < 0",
        "radial_doublet_anisotropy": "p_x-p_y=0",
        "anisotropy_no_go": "radial scalar doublet cannot source the required T2 stress for any K, including indefinite K, when R>0",
        "healthy_doublet_no_go": "positive-semidefinite K also forbids the required negative radial null projection",
        "conclusion": "NO_GO for this restricted radial minimally coupled scalar doublet; anisotropic vector/flux or nonminimal/exotic structure is required",
        "physical_psu_action": "OPEN",
        "unique_lapse_and_frolov_matching": "OPEN",
    }


if __name__ == "__main__":
    print(audit())

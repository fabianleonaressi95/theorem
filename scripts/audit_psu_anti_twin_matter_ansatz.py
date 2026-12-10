"""Symbolic audit of a minimal exchange-symmetric PSU/Anti-Twin matter proxy.

This is a conditional two-scalar effective ansatz, not an asserted physical
PSU matter action.  It tests whether a healthy minimally coupled doublet can
source the exact throat NEC requirement of the fixed T2 geometry.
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

    # S_m = -int e [1/2 K_AB g^{mu nu} D_mu Phi^A D_nu Phi^B + V]
    # with D_mu Phi = partial_mu Phi + g A_mu J Phi.
    # The radial gauge A_l is set to zero only for this local source audit.
    X = sp.simplify((dPhi.T * K * dPhi)[0])
    rho = sp.simplify(X / 2 + V)
    p_l = sp.simplify(X / 2 - V)
    p_x = sp.simplify(-X / 2 - V)
    p_y = p_x

    assert sp.simplify(rho + p_l - X) == 0
    assert sp.simplify(rho + p_x + 2 * V) == 0
    assert sp.simplify(p_x - p_y) == 0

    # Internal current from variation with respect to A_mu:
    # j^mu = -g K_AB D^mu Phi^A (J Phi)^B.
    j_l = sp.simplify(-g * (dPhi.T * K * J * Phi)[0])

    # The exchange S swaps the two fields.  K and V are invariant provided
    # V(phi_plus,phi_minus)=V(phi_minus,phi_plus); J changes sign, so A_mu
    # must also change sign for D_mu Phi to transform covariantly.
    exchange_kinetic = sp.simplify((S * dPhi).T * K * (S * dPhi))[0]
    assert sp.simplify(exchange_kinetic - X) == 0
    assert S * J * S == -J

    # K has eigenvalues k_d +/- k_o.  For a positive-semidefinite field-space
    # metric, the scalar null contraction is nonnegative.
    eigenvalues = (kd + ko, kd - ko)
    throat_r0, throat_R = sp.symbols("r0 R", positive=True)
    rho_throat = -(throat_R + 2 * throat_r0) / (
        kappa * throat_r0**2 * (throat_R + throat_r0)
    )
    assert rho_throat < 0

    return {
        "matter_model_status": "CONDITIONAL_EFFECTIVE_ANSATZ_NOT_PHYSICAL_PSU_ACTION",
        "action": "S_m=-int e*[1/2 K_AB g^munu D_mu Phi^A D_nu Phi^B + V]",
        "exchange_symmetry": "Phi -> S Phi; A_mu -> -A_mu; K=[[k_d,k_o],[k_o,k_d]]; V symmetric",
        "tetrad_coupling": "through e=det(e^a_mu) and g^munu=eta^ab e_a^mu e_b^nu",
        "internal_current_radial": str(j_l),
        "stress_components": {
            "rho": str(rho),
            "p_l": str(p_l),
            "p_x": str(p_x),
            "p_y": str(p_y),
        },
        "radial_null_contraction": str(X),
        "field_space_eigenvalues": [str(v) for v in eigenvalues],
        "healthy_kinetic_condition": "k_d+k_o>=0 and k_d-k_o>=0",
        "healthy_scalar_nec": "rho+p_l=K_AB*phi_prime^A*phi_prime^B>=0",
        "throat_geometry_requires": "rho(0)+p_l(0)=-(R+2*r0)/(kappa*r0^2*(R+r0))<0",
        "conclusion": "NO_GO for a healthy minimally coupled two-scalar doublet; an exotic/nonminimal sector is required and changes the field equations",
        "physical_psu_action": "OPEN",
        "unique_lapse_and_frolov_matching": "OPEN",
    }


if __name__ == "__main__":
    print(audit())

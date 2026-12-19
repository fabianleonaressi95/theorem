"""Exact audit of the ultrastatic PSU T2 effective source reconstruction."""
import sympy as sp


def ultrastatic_source():
    l, r0, R, kappa = sp.symbols("l r0 R kappa", real=True, positive=True)
    r = sp.sqrt(r0**2 + l**2)
    a = l / r**2
    b = l / (r * (R + r))

    # Mixed/orthonormal source components for N(l)=N0 constant.
    k_rho = -(r0**2 / r**4 + 1 / (r * (R + r)))
    k_pl = l**2 / (r**3 * (R + r))
    k_px = r0**2 / (r**3 * (R + r))
    k_py = r0**2 / r**4

    # Bianchi identity: p_l' + a(p_l-p_x) + b(p_l-p_y) = 0.
    conservation = sp.factor(
        sp.diff(k_pl, l) + a * (k_pl - k_px) + b * (k_pl - k_py)
    )
    nec = sp.factor(k_rho + k_pl)
    expected_nec = -r0**2 * (R + 2*r) / (r**4 * (R + r))

    assert conservation == 0
    assert sp.simplify(nec - expected_nec) == 0
    assert sp.simplify(k_rho.subs(l, 0)
                       + k_pl.subs(l, 0)
                       + (r0**2 / r**4 + 1 / (r * (R + r))).subs(l, 0)) == 0
    assert sp.simplify(k_pl.subs(l, 0)) == 0
    assert sp.simplify(k_px.subs(l, 0) - 1/(r0*(R+r0))) == 0
    assert sp.simplify(k_py.subs(l, 0) - 1/r0**2) == 0

    return {
        "lapse": "N(l)=N0>0 (ultrastatic; choose N0=1 at both ends)",
        "kappa_rho": "-r0**2/r**4 - 1/(r*(R+r))",
        "kappa_p_l": "l**2/(r**3*(R+r))",
        "kappa_p_x": "r0**2/(r**3*(R+r))",
        "kappa_p_y": "r0**2/r**4",
        "covariant_conservation": "exactly zero",
        "kappa_rho_plus_p_l": "-r0**2*(R+2*r)/(r**4*(R+r))",
        "radial_nec": "strictly violated for every finite l",
        "throat": {
            "kappa_rho": "-1/r0**2 - 1/(r0*(R+r0))",
            "kappa_p_l": "0",
            "kappa_p_x": "1/(r0*(R+r0))",
            "kappa_p_y": "1/r0**2",
        },
        "status": "EXACT_CERTIFICATE_FOR_EFFECTIVE_SOURCE; MICROPHYSICAL_PSU_ACTION_OPEN",
    }


if __name__ == "__main__":
    print(ultrastatic_source())

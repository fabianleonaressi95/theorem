"""Exact Einstein/TEGR field-equation audit for the 3+1D PSU T2 ansatz.

The TEGR convention is chosen to be dynamically equivalent to
G_{mu nu}=8*pi*G_N*T_{mu nu}. No matter equation of state is assumed.
"""
import sympy as sp


def build_einstein_tensor():
    t, l, x, y = sp.symbols("t l x y", real=True)
    r0, R, c1, c2 = sp.symbols("r0 R c1 c2", positive=True)
    G_N = sp.symbols("G_N", positive=True)
    r = sp.sqrt(r0**2 + l**2)
    N = sp.Function("N")(l)
    H1, H2 = c1 * r, c2 * (R + r)
    coords = (t, l, x, y)
    metric = sp.diag(-N**2, 1, H1**2, H2**2)
    inverse = sp.diag(-1 / N**2, 1, 1 / H1**2, 1 / H2**2)
    dim = 4

    gamma = {}
    for a in range(dim):
        for b in range(dim):
            for c in range(dim):
                value = sp.simplify(sum(
                    inverse[a, d] * (
                        sp.diff(metric[d, c], coords[b])
                        + sp.diff(metric[d, b], coords[c])
                        - sp.diff(metric[b, c], coords[d])
                    ) / 2
                    for d in range(dim)
                ))
                if value != 0:
                    gamma[a, b, c] = value

    ricci = {}
    for a in range(dim):
        for b in range(dim):
            value = sum(
                sp.diff(gamma.get((c, a, b), 0), coords[c])
                - sp.diff(gamma.get((c, a, c), 0), coords[b])
                for c in range(dim)
            )
            value += sum(
                gamma.get((c, a, b), 0) * gamma.get((d, c, d), 0)
                - gamma.get((d, a, c), 0) * gamma.get((c, b, d), 0)
                for c in range(dim) for d in range(dim)
            )
            ricci[a, b] = sp.factor(value)

    scalar = sp.factor(sum(
        inverse[a, b] * ricci[a, b]
        for a in range(dim) for b in range(dim)
    ))
    einstein = {
        (a, b): sp.factor(ricci[a, b] - metric[a, b] * scalar / 2)
        for a in range(dim) for b in range(dim)
    }
    return l, r0, R, G_N, N, H1, H2, gamma, scalar, einstein


def audit():
    l, r0, R, G_N, N, H1, H2, gamma, scalar, einstein = build_einstein_tensor()
    u = sp.diff(N, l) / N
    a = sp.diff(H1, l) / H1
    b = sp.diff(H2, l) / H2

    # Orthonormal-frame Einstein components for diag(-rho, p_l, p_x, p_y).
    expected = {
        (0, 0): -(sp.diff(a, l) + sp.diff(b, l) + a**2 + b**2 + a*b) * N**2,
        (1, 1): u*(a+b) + a*b,
        (2, 2): (sp.diff(u, l) + u**2 + sp.diff(b, l) + b**2 + u*b) * H1**2,
        (3, 3): (sp.diff(u, l) + u**2 + sp.diff(a, l) + a**2 + u*a) * H2**2,
    }
    assert set(k for k, v in einstein.items() if v != 0) == set(expected)
    assert all(sp.simplify(einstein[k] - v) == 0 for k, v in expected.items())

    # The field equations are G_hat = 8*pi*G_N*T_hat.
    rho = -(sp.diff(a, l) + sp.diff(b, l) + a**2 + b**2 + a*b) / (8*sp.pi*G_N)
    p_l = (u*(a+b) + a*b) / (8*sp.pi*G_N)

    # Exact throat values for r=sqrt(r0^2+l^2), N smooth and positive.
    rho_throat = sp.simplify(sp.limit(rho, l, 0))
    p_l_throat = sp.simplify(sp.limit(p_l, l, 0))
    expected_rho_throat = -(1/r0**2 + 1/(r0*(R+r0))) / (8*sp.pi*G_N)
    assert sp.simplify(rho_throat - expected_rho_throat) == 0
    assert sp.simplify(p_l_throat) == 0
    assert sp.simplify(rho_throat + p_l_throat) < 0

    # Lapse equation from radial pressure is algebraic away from a+b=0;
    # at the symmetric throat a+b=0, so regularity alone does not fix N.
    lapse_from_radial_pressure = sp.solve(
        sp.Eq(8*sp.pi*G_N*sp.Symbol("p_l"), u*(a+b)+a*b), u
    )[0]
    assert sp.simplify(lapse_from_radial_pressure
                       - (8*sp.pi*G_N*sp.Symbol("p_l")-a*b)/(a+b)) == 0

    return {
        "einstein_components_verified": 4,
        "field_equation_convention": "TEGR equivalent to G_munu=8*pi*G_N*T_munu",
        "orthonormal_equations": {
            "8piG*rho": "-(a'+b'+a^2+b^2+a*b)",
            "8piG*p_l": "u*(a+b)+a*b",
            "8piG*p_x": "u'+u^2+b'+b^2+u*b",
            "8piG*p_y": "u'+u^2+a'+a^2+u*a",
        },
        "definitions": "u=N'/N; a=H1'/H1=a1; b=H2'/H2=a2",
        "throat_rho": str(rho_throat),
        "throat_radial_pressure": "0",
        "radial_NEC": "strictly violated at throat for G_N>0, r0>0, R>0",
        "lapse_status": "not uniquely determined without a specified matter action/EOS",
    }


if __name__ == "__main__":
    print(audit())

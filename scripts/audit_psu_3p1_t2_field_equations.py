"""Exact SymPy audit of Einstein-equivalent TEGR equations for PSU T2."""
import sympy as sp


def build_einstein_tensor():
    t, l, x, y = sp.symbols("t l x y", real=True)
    N, H1, H2 = (sp.Function(name)(l) for name in ("N", "H1", "H2"))
    coords = (t, l, x, y)
    metric = sp.diag(-N**2, 1, H1**2, H2**2)
    inverse = sp.diag(-1/N**2, 1, 1/H1**2, 1/H2**2)
    dim = 4
    gamma = {}
    for rho in range(dim):
        for mu in range(dim):
            for nu in range(dim):
                value = sp.simplify(sum(
                    inverse[rho, sigma] * (
                        sp.diff(metric[sigma, nu], coords[mu])
                        + sp.diff(metric[sigma, mu], coords[nu])
                        - sp.diff(metric[mu, nu], coords[sigma])
                    ) / 2 for sigma in range(dim)
                ))
                if value != 0:
                    gamma[rho, mu, nu] = value
    ricci = {}
    for mu in range(dim):
        for nu in range(dim):
            value = sum(
                sp.diff(gamma.get((rho, mu, nu), 0), coords[rho])
                - sp.diff(gamma.get((rho, mu, rho), 0), coords[nu])
                for rho in range(dim)
            )
            value += sum(
                gamma.get((rho, mu, nu), 0)*gamma.get((sigma, rho, sigma), 0)
                - gamma.get((rho, mu, sigma), 0)*gamma.get((sigma, nu, rho), 0)
                for rho in range(dim) for sigma in range(dim)
            )
            ricci[mu, nu] = sp.simplify(value)
    scalar = sp.simplify(sum(
        inverse[mu, nu]*ricci[mu, nu]
        for mu in range(dim) for nu in range(dim)
    ))
    einstein = {
        (mu, nu): sp.simplify(ricci[mu, nu]-metric[mu, nu]*scalar/2)
        for mu in range(dim) for nu in range(dim)
    }
    orthonormal = (
        sp.simplify(einstein[0, 0]/N**2),
        einstein[1, 1],
        sp.simplify(einstein[2, 2]/H1**2),
        sp.simplify(einstein[3, 3]/H2**2),
    )
    return l, N, H1, H2, orthonormal


def field_equations():
    l = sp.symbols("l", real=True)
    A, a, b = (sp.Function(name)(l) for name in ("A", "a", "b"))
    X, Y, Z = sp.diff(A,l)+A**2, sp.diff(a,l)+a**2, sp.diff(b,l)+b**2
    components = (-(Y+Z+a*b), A*(a+b)+a*b, A*b+X+Z, A*a+X+Y)
    kappa = sp.symbols("kappa", positive=True)
    rho, p_l, p_x, p_y = sp.symbols("rho p_l p_x p_y")
    equations = tuple(sp.Eq(g,kappa*t) for g,t in zip(components,(rho,p_l,p_x,p_y)))
    radial_lapse_rate = sp.factor((kappa*p_l-a*b)/(a+b))

    r0, R, Npp_over_N = sp.symbols("r0 R Npp_over_N", positive=True)
    throat = {A:0,a:0,b:0,sp.diff(A,l):Npp_over_N,
              sp.diff(a,l):1/r0**2,sp.diff(b,l):1/(r0*(R+r0))}
    throat_components = tuple(sp.simplify(g.subs(throat)) for g in components)
    rho_throat = -(R+2*r0)/(kappa*r0**2*(R+r0))
    assert sp.simplify(throat_components[0]-kappa*rho_throat)==0
    assert throat_components[1]==0
    assert sp.simplify(throat_components[2]-(Npp_over_N+1/(r0*(R+r0))))==0
    assert sp.simplify(throat_components[3]-(Npp_over_N+1/r0**2))==0
    return {
        "components":components, "equations":equations,
        "radial_lapse_rate":radial_lapse_rate,
        "throat_components":throat_components,
        "throat_energy_density":rho_throat,
    }


def audit_geometry_identities():
    l, r0, R = sp.symbols("l r0 R", real=True, positive=True)
    # l is subsequently allowed to have either sign; r is even.
    l = sp.symbols("l", real=True)
    r = sp.sqrt(r0**2+l**2)
    a = l/r**2
    b = l/(r*(R+r))
    a_plus_b = sp.factor(a+b)
    radial_spatial = sp.simplify(sp.diff(a,l)+a**2+sp.diff(b,l)+b**2)
    density_geometry = sp.simplify(radial_spatial+a*b)
    expected_density_geometry = r0**2/r**4+1/(r*(R+r))
    expected_radial_spatial = r0**2*(R+2*r)/(r**4*(R+r))
    assert sp.simplify(density_geometry-expected_density_geometry)==0
    assert sp.simplify(radial_spatial-expected_radial_spatial)==0
    threshold = sp.simplify(radial_spatial/a_plus_b)
    expected_threshold = r0**2/(l*r**2)
    assert sp.simplify(threshold-expected_threshold)==0

    # rho is independent of the lapse; the radial NEC is a lapse-gradient test.
    A = sp.symbols("A", real=True)
    nec_numerator = sp.simplify(A*a_plus_b-radial_spatial)
    expected_nec = sp.simplify(a_plus_b*(A-expected_threshold))
    assert sp.simplify(nec_numerator-expected_nec)==0
    return {
        "kappa_rho": "-r0**2/r(l)**4 - 1/(r(l)*(R+r(l)))",
        "kappa_rho_strictly_negative": True,
        "kappa_rho_lapse_independent": True,
        "kappa_rho_plus_p_l": "(a+b)*(N'/N-r0**2/(l*r(l)**2)) for l != 0",
        "radial_nec_threshold": "N'/N >= r0**2/(l*(r0**2+l**2)) for l>0; reverse inequality for l<0",
        "smooth_even_lapse": "radial NEC is violated on a punctured neighborhood of the throat",
        "density_identity_exact": True,
        "nec_factorization_exact": True,
    }


def audit():
    l,N,H1,H2,direct=build_einstein_tensor()
    field_equations()
    geometry = audit_geometry_identities()
    A,a,b=sp.diff(N,l)/N,sp.diff(H1,l)/H1,sp.diff(H2,l)/H2
    X,Y,Z=sp.diff(A,l)+A**2,sp.diff(a,l)+a**2,sp.diff(b,l)+b**2
    compact=(-(Y+Z+a*b),A*(a+b)+a*b,A*b+X+Z,A*a+X+Y)
    assert all(sp.simplify(q-r)==0 for q,r in zip(direct,compact))
    return {
        "einstein_components_verified":4,
        "field_equation_convention":"TEGR equivalent to G_munu=kappa*T_munu, kappa=8*pi*G_N",
        "orthonormal_equations":{
            "kappa*rho":"-(a'+b'+a^2+b^2+a*b)",
            "kappa*p_l":"A*(a+b)+a*b",
            "kappa*p_x":"A'+A^2+b'+b^2+A*b",
            "kappa*p_y":"A'+A^2+a'+a^2+A*a",
        },
        "global_geometry_identities":geometry,
        "throat_rho":"-(R+2*r0)/(kappa*r0^2*(R+r0))",
        "throat_radial_pressure":"0",
        "radial_NEC":"strictly violated at throat for kappa>0, r0>0, R>0",
        "lapse_status":"not uniquely determined without a specified matter action/EOS",
        "status":"EXACT_GEOMETRIC_FIELD_EQUATIONS; SOURCE_CLOSURE_OPEN",
    }


if __name__ == "__main__":
    print(audit())
